#!/usr/bin/env python3
"""SAC+MinHash near-duplicate detector with multi-baseline validation on CC-News pairs."""

import gc
import json
import math
import resource
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from loguru import logger
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import StandardScaler

import xxhash

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
Path("logs").mkdir(exist_ok=True)
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")

# --- Resource limits ---
RAM_LIMIT = 20 * 1024**3  # 20 GB
resource.setrlimit(resource.RLIMIT_AS, (RAM_LIMIT, RAM_LIMIT))

DATA_PATH = Path("/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/full_data_out.json")
MINI_PATH = Path("/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/mini_data_out.json")
OUT_PATH = Path("/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/method_out.json")

N_PERM = 128
SHINGLE_K = 5
N_FOLDS = 5
RANDOM_SEED = 42
MAX_EXAMPLES = None  # set to int for debugging


# ── helpers ──────────────────────────────────────────────────────────────────

def char_shingles(text: str, k: int = SHINGLE_K) -> list[str]:
    return [text[i:i+k] for i in range(len(text) - k + 1)]


def word_shingles(words: list[str], k: int = SHINGLE_K) -> list[str]:
    return [" ".join(words[i:i+k]) for i in range(len(words) - k + 1)]


def minhash_sig(shingles: list[str], n_perm: int = N_PERM) -> np.ndarray:
    """Compute MinHash signature using xxhash with seed-based permutations."""
    if not shingles:
        return np.full(n_perm, np.inf)
    sig = np.full(n_perm, np.iinfo(np.uint64).max, dtype=np.uint64)
    for sh in shingles:
        enc = sh.encode()
        for i in range(n_perm):
            h = xxhash.xxh64(enc, seed=i).intdigest()
            if h < sig[i]:
                sig[i] = h
    return sig


def jaccard_from_sigs(sig_a: np.ndarray, sig_b: np.ndarray) -> float:
    if np.any(np.isinf(sig_a)) or np.any(np.isinf(sig_b)):
        return 0.0
    return float(np.mean(sig_a == sig_b))


def fit_heaps_beta(text: str) -> float | None:
    """Fit Heaps' law exponent β via log-linear regression on character 5-shingles."""
    sh = char_shingles(text)
    if len(sh) < 10:
        return None
    seen: set = set()
    distinct = []
    for s in sh:
        seen.add(s)
        distinct.append(len(seen))
    n_vals = np.arange(1, len(sh) + 1, dtype=float)
    v_vals = np.array(distinct, dtype=float)
    valid = (v_vals > 0) & (n_vals > 0)
    if valid.sum() < 3:
        return None
    ln = np.log(n_vals[valid])
    lv = np.log(v_vals[valid])
    coeffs = np.polyfit(ln, lv, 1)
    return float(coeffs[0])


def ttr(words: list[str]) -> float:
    if not words:
        return 0.0
    return len(set(words)) / len(words)


def shannon_entropy(words: list[str]) -> float:
    if not words:
        return 0.0
    freq = Counter(words)
    total = len(words)
    return -sum((c / total) * math.log(c / total) for c in freq.values())


def best_threshold_f1(scores: np.ndarray, labels: np.ndarray, thresholds: list[float],
                      higher_is_positive: bool = True) -> tuple[float, float, float, float]:
    """Sweep thresholds, return (best_thr, prec, rec, f1)."""
    best = (thresholds[0], 0.0, 0.0, 0.0)
    for thr in thresholds:
        preds = (scores >= thr).astype(int) if higher_is_positive else (scores <= thr).astype(int)
        f1 = f1_score(labels, preds, zero_division=0)
        if f1 > best[3]:
            best = (thr, precision_score(labels, preds, zero_division=0),
                    recall_score(labels, preds, zero_division=0), f1)
    return best


def safe_auc(scores: np.ndarray, labels: np.ndarray) -> float:
    try:
        return float(roc_auc_score(labels, scores))
    except Exception:
        return float("nan")


# ── feature extraction ────────────────────────────────────────────────────────

def extract_features_pair(doc_a: str, doc_b: str,
                          idf: dict[str, float] | None = None,
                          idf_k: int = 500) -> dict:
    words_a = doc_a.split()
    words_b = doc_b.split()

    # Character MinHash
    csh_a = char_shingles(doc_a)
    csh_b = char_shingles(doc_b)
    csig_a = minhash_sig(csh_a)
    csig_b = minhash_sig(csh_b)
    jaccard_char = jaccard_from_sigs(csig_a, csig_b)

    # Word MinHash
    wsh_a = word_shingles(words_a)
    wsh_b = word_shingles(words_b)
    wsig_a = minhash_sig(wsh_a)
    wsig_b = minhash_sig(wsh_b)
    jaccard_word = jaccard_from_sigs(wsig_a, wsig_b)

    # SAC beta distance
    beta_a = fit_heaps_beta(doc_a)
    beta_b = fit_heaps_beta(doc_b)
    beta_distance = abs(beta_a - beta_b) if (beta_a is not None and beta_b is not None) else None

    # TTR distance
    ttr_distance = abs(ttr(words_a) - ttr(words_b))

    # Entropy distance
    ent_distance = abs(shannon_entropy(words_a) - shannon_entropy(words_b))

    # I-Match: filter word shingles by top-K IDF, then MinHash
    if idf is not None:
        top_a = sorted(set(wsh_a), key=lambda s: idf.get(s, 0.0), reverse=True)[:idf_k]
        top_b = sorted(set(wsh_b), key=lambda s: idf.get(s, 0.0), reverse=True)[:idf_k]
        isig_a = minhash_sig(top_a)
        isig_b = minhash_sig(top_b)
        jaccard_imatch = jaccard_from_sigs(isig_a, isig_b)
    else:
        jaccard_imatch = float("nan")

    return {
        "jaccard_word": jaccard_word,
        "jaccard_char": jaccard_char,
        "jaccard_imatch": jaccard_imatch,
        "beta_a": beta_a,
        "beta_b": beta_b,
        "beta_distance": beta_distance,
        "ttr_distance": ttr_distance,
        "entropy_distance": ent_distance,
    }


def build_idf(docs: list[str]) -> dict[str, float]:
    """Compute IDF over word 5-shingles from a list of documents."""
    num_docs = len(docs)
    df: Counter = Counter()
    for doc in docs:
        words = doc.split()
        shingles = set(word_shingles(words))
        df.update(shingles)
    return {s: math.log(num_docs / (1 + c)) for s, c in df.items()}


# ── main pipeline ─────────────────────────────────────────────────────────────

@logger.catch(reraise=True)
def main():
    logger.info("Loading data")
    raw = json.loads(DATA_PATH.read_text())
    examples = raw["datasets"][0]["examples"]
    if MAX_EXAMPLES:
        examples = examples[:MAX_EXAMPLES]
    logger.info(f"Loaded {len(examples)} examples")

    # Parse pairs
    pairs = []
    for ex in examples:
        inp = json.loads(ex["input"])
        label = 1 if ex["output"] == "near_duplicate" else 0
        pairs.append({
            "doc_a": inp["doc_a"],
            "doc_b": inp["doc_b"],
            "label": label,
            "pair_id": ex.get("metadata_pair_id", ""),
            "edit_type": ex.get("metadata_edit_type", ""),
            "edit_rate": ex.get("metadata_edit_rate", ""),
            "domain": ex.get("metadata_domain", ""),
        })

    labels_all = np.array([p["label"] for p in pairs])
    logger.info(f"Near-dup: {labels_all.sum()} | Random: {(1-labels_all).sum()}")

    n_folds = min(N_FOLDS, len(pairs))
    skf = StratifiedKFold(n_splits=n_folds, shuffle=True, random_state=RANDOM_SEED)
    fold_assignments = np.zeros(len(pairs), dtype=int)
    for fold_id, (_, test_idx) in enumerate(skf.split(np.zeros(len(pairs)), labels_all)):
        fold_assignments[test_idx] = fold_id

    # Pre-extract features for ALL pairs (no IDF yet)
    logger.info("Extracting base features for all pairs (no IDF)...")
    base_feats = []
    for i, p in enumerate(pairs):
        if i % 100 == 0:
            logger.info(f"  {i}/{len(pairs)}")
        base_feats.append(extract_features_pair(p["doc_a"], p["doc_b"], idf=None))

    logger.info("Base feature extraction complete.")

    fold_results = []
    per_pair_predictions = [None] * len(pairs)

    delta_thresholds = [0.001, 0.005, 0.01, 0.02, 0.05, 0.10, 0.20]
    jaccard_thresholds = np.linspace(0.1, 0.95, 30).tolist()
    dist_thresholds = np.linspace(0.0, 2.0, 30).tolist()

    for fold_id, (train_idx, test_idx) in enumerate(skf.split(np.zeros(len(pairs)), labels_all)):
        logger.info(f"=== Fold {fold_id} | train={len(train_idx)} test={len(test_idx)} ===")

        # Build IDF on training docs
        train_docs = []
        for i in train_idx:
            train_docs.append(pairs[i]["doc_a"])
            train_docs.append(pairs[i]["doc_b"])
        idf = build_idf(train_docs)
        del train_docs
        gc.collect()

        # Extract IDF-weighted features for test fold only
        logger.info(f"  Computing I-Match features for {len(test_idx)} test pairs")
        imatch_test = []
        for i in test_idx:
            p = pairs[i]
            words_a = p["doc_a"].split()
            words_b = p["doc_b"].split()
            wsh_a = word_shingles(words_a)
            wsh_b = word_shingles(words_b)
            top_a = sorted(set(wsh_a), key=lambda s: idf.get(s, 0.0), reverse=True)[:500]
            top_b = sorted(set(wsh_b), key=lambda s: idf.get(s, 0.0), reverse=True)[:500]
            isig_a = minhash_sig(top_a)
            isig_b = minhash_sig(top_b)
            imatch_test.append(jaccard_from_sigs(isig_a, isig_b))

        # Also I-Match for training fold (for logistic)
        logger.info(f"  Computing I-Match features for {len(train_idx)} train pairs")
        imatch_train = []
        for i in train_idx:
            p = pairs[i]
            words_a = p["doc_a"].split()
            words_b = p["doc_b"].split()
            wsh_a = word_shingles(words_a)
            wsh_b = word_shingles(words_b)
            top_a = sorted(set(wsh_a), key=lambda s: idf.get(s, 0.0), reverse=True)[:500]
            top_b = sorted(set(wsh_b), key=lambda s: idf.get(s, 0.0), reverse=True)[:500]
            isig_a = minhash_sig(top_a)
            isig_b = minhash_sig(top_b)
            imatch_train.append(jaccard_from_sigs(isig_a, isig_b))

        del idf
        gc.collect()

        # Gather labels and features
        y_train = labels_all[train_idx]
        y_test = labels_all[test_idx]

        def get_feat(feat_list, indices, key, fallback=0.0):
            vals = []
            for i in indices:
                v = feat_list[i][key]
                vals.append(v if v is not None else fallback)
            return np.array(vals)

        # Test features
        jw_test = get_feat(base_feats, test_idx, "jaccard_word")
        jc_test = get_feat(base_feats, test_idx, "jaccard_char")
        bd_test = get_feat(base_feats, test_idx, "beta_distance")
        ttr_test = get_feat(base_feats, test_idx, "ttr_distance")
        ent_test = get_feat(base_feats, test_idx, "entropy_distance")
        im_test = np.array(imatch_test)

        # Train features
        jw_train = get_feat(base_feats, train_idx, "jaccard_word")
        jc_train = get_feat(base_feats, train_idx, "jaccard_char")
        bd_train = get_feat(base_feats, train_idx, "beta_distance")
        im_train = np.array(imatch_train)

        # Impute beta_distance NaN with median
        bd_median = float(np.median(bd_train[np.isfinite(bd_train)])) if np.any(np.isfinite(bd_train)) else 0.0
        bd_test_imp = np.where(np.isfinite(bd_test), bd_test, bd_median)
        bd_train_imp = np.where(np.isfinite(bd_train), bd_train, bd_median)

        # ── Individual detectors (threshold sweep on test fold) ──
        def eval_higher(scores, labels, thresholds):
            thr, prec, rec, f1 = best_threshold_f1(scores, labels, thresholds, higher_is_positive=True)
            auc = safe_auc(scores, labels)
            return {"best_threshold": thr, "precision": prec, "recall": rec, "f1": f1, "auc": auc}

        def eval_lower(scores, labels, thresholds):
            # lower score → near-dup
            thr, prec, rec, f1 = best_threshold_f1(scores, labels, thresholds, higher_is_positive=False)
            auc = safe_auc(-scores, labels)
            return {"best_threshold": thr, "precision": prec, "recall": rec, "f1": f1, "auc": auc}

        minhash_word_res = eval_higher(jw_test, y_test, jaccard_thresholds)
        minhash_char_res = eval_higher(jc_test, y_test, jaccard_thresholds)
        imatch_res = eval_higher(im_test, y_test, jaccard_thresholds)
        ttr_res = eval_lower(ttr_test, y_test, dist_thresholds)
        entropy_res = eval_lower(ent_test, y_test, dist_thresholds)
        sac_res = eval_lower(bd_test_imp, y_test, delta_thresholds)

        # Best threshold predictions
        def predict_higher(scores, thr):
            return (scores >= thr).astype(int)
        def predict_lower(scores, thr):
            return (scores <= thr).astype(int)

        pred_mw = predict_higher(jw_test, minhash_word_res["best_threshold"])
        pred_mc = predict_higher(jc_test, minhash_char_res["best_threshold"])
        pred_im = predict_higher(im_test, imatch_res["best_threshold"])
        pred_ttr = predict_lower(ttr_test, ttr_res["best_threshold"])
        pred_ent = predict_lower(ent_test, entropy_res["best_threshold"])
        pred_sac = predict_lower(bd_test_imp, sac_res["best_threshold"])

        # ── Logistic combiner ──
        X_train = np.column_stack([jw_train, jc_train, bd_train_imp, im_train])
        X_test = np.column_stack([jw_test, jc_test, bd_test_imp, im_test])

        scaler = StandardScaler()
        X_train_s = scaler.fit_transform(X_train)
        X_test_s = scaler.transform(X_test)

        if len(np.unique(y_train)) < 2:
            prob_test = np.zeros(len(y_test))
            pred_lr = np.zeros(len(y_test), dtype=int)
            lr_res = {"precision": 0.0, "recall": 0.0, "f1": 0.0, "auc": float("nan"),
                      "coefficients": {"jaccard_word": 0.0, "jaccard_char": 0.0, "beta_distance": 0.0, "jaccard_imatch": 0.0}}
        else:
            lr = LogisticRegression(max_iter=1000, random_state=RANDOM_SEED)
            lr.fit(X_train_s, y_train)
            prob_test = lr.predict_proba(X_test_s)[:, 1]
            pred_lr = lr.predict(X_test_s)
            lr_res = {
                "precision": float(precision_score(y_test, pred_lr, zero_division=0)),
                "recall": float(recall_score(y_test, pred_lr, zero_division=0)),
                "f1": float(f1_score(y_test, pred_lr, zero_division=0)),
                "auc": safe_auc(prob_test, y_test),
                "coefficients": {
                    "jaccard_word": float(lr.coef_[0][0]),
                    "jaccard_char": float(lr.coef_[0][1]),
                    "beta_distance": float(lr.coef_[0][2]),
                    "jaccard_imatch": float(lr.coef_[0][3]),
                }
            }

        fold_results.append({
            "fold_id": fold_id,
            "detectors": {
                "minhash_word": minhash_word_res,
                "minhash_char": minhash_char_res,
                "imatch": imatch_res,
                "ttr": ttr_res,
                "entropy": entropy_res,
                "sac_prefilter": sac_res,
                "logistic_combiner": lr_res,
            }
        })

        # Store per-pair predictions
        for k, global_i in enumerate(test_idx):
            bf = base_feats[global_i]
            per_pair_predictions[global_i] = {
                "pair_id": pairs[global_i]["pair_id"],
                "true_label": pairs[global_i]["label"],
                "edit_type": pairs[global_i]["edit_type"],
                "edit_rate": pairs[global_i]["edit_rate"],
                "domain": pairs[global_i]["domain"],
                "fold_assignment": fold_id,
                "jaccard_word": float(jw_test[k]),
                "jaccard_char": float(jc_test[k]),
                "jaccard_imatch": float(im_test[k]),
                "beta_distance": float(bd_test[k]) if np.isfinite(bd_test[k]) else None,
                "ttr_distance": float(ttr_test[k]),
                "entropy_distance": float(ent_test[k]),
                "pred_minhash_word": int(pred_mw[k]),
                "pred_minhash_char": int(pred_mc[k]),
                "pred_imatch": int(pred_im[k]),
                "pred_ttr": int(pred_ttr[k]),
                "pred_entropy": int(pred_ent[k]),
                "pred_sac_prefilter": int(pred_sac[k]),
                "pred_logistic": int(pred_lr[k]),
                "confidence_logistic": float(prob_test[k]),
            }

        logger.info(f"  Fold {fold_id} done | LR F1={lr_res['f1']:.3f} | MW F1={minhash_word_res['f1']:.3f} | SAC F1={sac_res['f1']:.3f}")

    # ── Aggregate results ──
    def aggregate(key):
        f1s = [fr["detectors"][key]["f1"] for fr in fold_results]
        aucs = [fr["detectors"][key]["auc"] for fr in fold_results]
        return {
            "mean_f1": float(np.mean(f1s)),
            "std_f1": float(np.std(f1s)),
            "mean_auc": float(np.nanmean(aucs)),
            "std_auc": float(np.nanstd(aucs)),
        }

    detector_keys = ["minhash_word", "minhash_char", "imatch", "ttr", "entropy", "sac_prefilter", "logistic_combiner"]
    aggregate_results = {k: aggregate(k) for k in detector_keys}

    # Key findings
    lr_mean_f1 = aggregate_results["logistic_combiner"]["mean_f1"]
    mw_mean_f1 = aggregate_results["minhash_word"]["mean_f1"]
    sac_mean_f1 = aggregate_results["sac_prefilter"]["mean_f1"]

    # Beta distances for near-dup vs random
    bd_neardup = [base_feats[i]["beta_distance"] for i in range(len(pairs)) if pairs[i]["label"] == 1 and base_feats[i]["beta_distance"] is not None]
    bd_random = [base_feats[i]["beta_distance"] for i in range(len(pairs)) if pairs[i]["label"] == 0 and base_feats[i]["beta_distance"] is not None]
    bd_nd_med = float(np.median(bd_neardup)) if bd_neardup else float("nan")
    bd_rand_med = float(np.median(bd_random)) if bd_random else float("nan")

    key_findings = [
        f"SAC β-distance median ≈{bd_nd_med:.4f} for near-dup pairs vs ≈{bd_rand_med:.4f} for random pairs",
        f"Logistic combiner mean F1={lr_mean_f1:.3f} vs MinHash-word-only mean F1={mw_mean_f1:.3f} (ΔF1={lr_mean_f1-mw_mean_f1:+.3f})",
        f"SAC pre-filter mean F1={sac_mean_f1:.3f} vs Logistic mean F1={lr_mean_f1:.3f}",
        f"I-Match mean F1={aggregate_results['imatch']['mean_f1']:.3f} vs MinHash-word F1={mw_mean_f1:.3f}",
        f"TTR mean F1={aggregate_results['ttr']['mean_f1']:.3f}, Entropy mean F1={aggregate_results['entropy']['mean_f1']:.3f} (weak baselines)",
    ]

    output = {
        "metadata": {
            "dataset": "cc_news",
            "n_pairs": len(pairs),
            "n_near_dup": int(labels_all.sum()),
            "n_random": int((1 - labels_all).sum()),
            "n_folds": N_FOLDS,
            "random_seed": RANDOM_SEED,
            "shingle_k": SHINGLE_K,
            "n_minhash_perm": N_PERM,
        },
        "fold_results": fold_results,
        "aggregate_results": aggregate_results,
        "per_pair_predictions": per_pair_predictions,
        "summary": {
            "hypothesis_confirmed": lr_mean_f1 > mw_mean_f1,
            "key_findings": key_findings,
        }
    }

    OUT_PATH.write_text(json.dumps(output, indent=2))
    logger.info(f"Written {OUT_PATH}")

    # Now reformat into exp_gen_sol_out format
    sol_examples = []
    for i, p in enumerate(pairs):
        pp = per_pair_predictions[i]
        if pp is None:
            continue
        sol_examples.append({
            "input": examples[i]["input"],
            "output": examples[i]["output"],
            "metadata_pair_id": p["pair_id"],
            "metadata_edit_type": p["edit_type"],
            "metadata_edit_rate": p["edit_rate"],
            "metadata_domain": p["domain"],
            "metadata_fold": str(pp["fold_assignment"]),
            "metadata_beta_distance": str(pp["beta_distance"]) if pp["beta_distance"] is not None else "nan",
            "metadata_jaccard_word": str(round(pp["jaccard_word"], 4)),
            "metadata_jaccard_char": str(round(pp["jaccard_char"], 4)),
            "metadata_jaccard_imatch": str(round(pp["jaccard_imatch"], 4)),
            "metadata_ttr_distance": str(round(pp["ttr_distance"], 4)),
            "metadata_entropy_distance": str(round(pp["entropy_distance"], 4)),
            "predict_minhash_word": "near_duplicate" if pp["pred_minhash_word"] == 1 else "random",
            "predict_minhash_char": "near_duplicate" if pp["pred_minhash_char"] == 1 else "random",
            "predict_imatch": "near_duplicate" if pp["pred_imatch"] == 1 else "random",
            "predict_ttr": "near_duplicate" if pp["pred_ttr"] == 1 else "random",
            "predict_entropy": "near_duplicate" if pp["pred_entropy"] == 1 else "random",
            "predict_sac_prefilter": "near_duplicate" if pp["pred_sac_prefilter"] == 1 else "random",
            "predict_logistic": "near_duplicate" if pp["pred_logistic"] == 1 else "random",
            "metadata_confidence_logistic": str(round(pp["confidence_logistic"], 4)),
        })

    sol_out_path = Path("/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/full_method_out.json")
    sol_out = {
        "metadata": output["metadata"] | {"aggregate_results": aggregate_results, "summary": output["summary"]},
        "datasets": [{"dataset": "cc_news", "examples": sol_examples}]
    }
    sol_out_path.write_text(json.dumps(sol_out, indent=2))
    logger.info(f"Written schema-compliant output to {sol_out_path}")
    logger.info("=== DONE ===")
    for k, v in aggregate_results.items():
        logger.info(f"  {k}: F1={v['mean_f1']:.3f}±{v['std_f1']:.3f} AUC={v['mean_auc']:.3f}")


if __name__ == "__main__":
    import sys
    if "--max" in sys.argv:
        idx = sys.argv.index("--max")
        MAX_EXAMPLES = int(sys.argv[idx + 1])
    main()
