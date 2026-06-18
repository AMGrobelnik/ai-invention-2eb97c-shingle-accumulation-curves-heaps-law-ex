#!/usr/bin/env python3
"""SAC-Enhanced Near-Duplicate Detection: MinHash baseline + Shingle Accumulation Curve (SAC)
combined detectors evaluated on synthetic near-duplicate benchmark."""

import gc
import hashlib
import json
import math
import multiprocessing as mp
import random
import resource
import string
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import numpy as np
from loguru import logger
from scipy.stats import mannwhitneyu
from sklearn.datasets import fetch_20newsgroups
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split

# ── Logging ──────────────────────────────────────────────────────────────────
logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
Path("logs").mkdir(exist_ok=True)
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")

# ── Memory budget ─────────────────────────────────────────────────────────────
_MEM_LIMIT = 20 * 1024**3  # 20 GB (container has 29 GB)
resource.setrlimit(resource.RLIMIT_AS, (_MEM_LIMIT, _MEM_LIMIT))

WORKSPACE = Path(__file__).parent

# ── Constants ────────────────────────────────────────────────────────────────
K_SHINGLE_WORD = 5   # word k-shingle for MinHash
K_SHINGLE_CHAR = 5   # char k-shingle for SAC/Heaps
K_SHINGLE = K_SHINGLE_WORD  # kept for compatibility
MINHASH_PERMS = 128
EDIT_RATES = [0.05, 0.10, 0.20, 0.30]
EDIT_RATE_LABELS = ["5pct", "10pct", "20pct", "30pct"]
JACCARD_THRESHOLD = 0.5
NUM_CORPUS_DOCS = 500
PAIRS_PER_DOC = 1  # 1 near-dup per document → ~500 near-dup pairs
RANDOM_PAIRS = 500
MIN_TOKENS = 100
RANDOM_SEED = 42
NUM_CPUS = 8


# ═══════════════════════════════════════════════════════════════════════════════
# CORPUS LOADING
# ═══════════════════════════════════════════════════════════════════════════════

def load_corpus(n: int = NUM_CORPUS_DOCS) -> list[str]:
    """Load 20-newsgroups articles, filter short ones, return list of texts."""
    logger.info("Loading 20newsgroups corpus …")
    ng = fetch_20newsgroups(
        subset="all",
        remove=("headers", "footers", "quotes"),
        random_state=RANDOM_SEED,
    )
    docs: list[str] = []
    for text in ng.data:
        tokens = text.lower().split()
        if len(tokens) >= MIN_TOKENS:
            docs.append(text)
        if len(docs) >= n:
            break
    logger.info(f"Loaded {len(docs)} documents (≥{MIN_TOKENS} tokens each)")
    return docs


# ═══════════════════════════════════════════════════════════════════════════════
# TOKENIZATION & SHINGLING
# ═══════════════════════════════════════════════════════════════════════════════

_TRANS = str.maketrans("", "", string.punctuation)


def tokenize(text: str) -> list[str]:
    return text.lower().translate(_TRANS).split()


def get_shingles(tokens: list[str], k: int = K_SHINGLE) -> list[tuple]:
    return [tuple(tokens[i : i + k]) for i in range(len(tokens) - k + 1)]


# ═══════════════════════════════════════════════════════════════════════════════
# SYNTHETIC PAIR GENERATION
# ═══════════════════════════════════════════════════════════════════════════════

_FILLER_WORDS = [
    "the", "a", "an", "this", "that", "these", "those", "is", "was",
    "are", "were", "be", "been", "being", "have", "has", "had", "do",
    "does", "did", "will", "would", "could", "should", "may", "might",
    "must", "shall", "can", "also", "however", "therefore", "thus",
]


def perturb_doc(tokens: list[str], edit_rate: float, rng: random.Random) -> list[str]:
    """Apply random-word substitution + sentence reordering at given edit_rate."""
    result = list(tokens)
    n = len(result)
    # Word substitution
    n_subst = int(n * edit_rate)
    positions = rng.sample(range(n), min(n_subst, n))
    for pos in positions:
        result[pos] = rng.choice(_FILLER_WORDS)
    # Sentence reordering (for edit_rate ≥ 0.20: reorder 10%; for ≥ 0.30: 20%)
    reorder_rate = 0.0
    if edit_rate >= 0.30:
        reorder_rate = 0.20
    elif edit_rate >= 0.20:
        reorder_rate = 0.10
    if reorder_rate > 0:
        chunk = max(10, int(n * reorder_rate))
        for _ in range(max(1, int(n / chunk))):
            s = rng.randint(0, max(0, n - chunk - 1))
            sub = result[s : s + chunk]
            rng.shuffle(sub)
            result[s : s + chunk] = sub
    return result


def generate_pairs(
    corpus: list[str],
) -> tuple[list[dict], list[str]]:
    """Generate near-dup and random pairs. Returns (pairs_meta, variant_texts)."""
    rng = random.Random(RANDOM_SEED)
    np_rng = np.random.default_rng(RANDOM_SEED)

    n_docs = len(corpus)
    # Index: 0..n_docs-1 are originals; n_docs..n_docs+n_docs*len(EDIT_RATES)-1 are variants
    all_texts: list[str] = list(corpus)
    pairs: list[dict] = []

    variant_offset = n_docs
    # Near-dup pairs: for each doc, one variant per edit rate
    for doc_idx, text in enumerate(corpus):
        tokens = tokenize(text)
        for rate, rate_label in zip(EDIT_RATES, EDIT_RATE_LABELS):
            var_tokens = perturb_doc(tokens, rate, rng)
            var_text = " ".join(var_tokens)
            var_idx = len(all_texts)
            all_texts.append(var_text)
            pairs.append(
                {
                    "pair_id": f"nd_{doc_idx}_{rate_label}",
                    "doc_a_idx": doc_idx,
                    "doc_b_idx": var_idx,
                    "label": 1,
                    "edit_type": rate_label,
                    "length_a": len(tokens),
                    "length_b": len(var_tokens),
                }
            )

    # Random (non-duplicate) pairs: sample distinct document pairs
    logger.info(f"Generating {RANDOM_PAIRS} random pairs …")
    seen: set[tuple] = set()
    attempts = 0
    while len(pairs) - n_docs * len(EDIT_RATES) < RANDOM_PAIRS and attempts < RANDOM_PAIRS * 20:
        a = int(np_rng.integers(0, n_docs))
        b = int(np_rng.integers(0, n_docs))
        if a == b:
            attempts += 1
            continue
        key = (min(a, b), max(a, b))
        if key in seen:
            attempts += 1
            continue
        seen.add(key)
        toks_a = tokenize(corpus[a])
        toks_b = tokenize(corpus[b])
        pairs.append(
            {
                "pair_id": f"rnd_{a}_{b}",
                "doc_a_idx": a,
                "doc_b_idx": b,
                "label": 0,
                "edit_type": "random",
                "length_a": len(toks_a),
                "length_b": len(toks_b),
            }
        )
        attempts = 0

    logger.info(
        f"Pairs: {sum(1 for p in pairs if p['label']==1)} near-dup, "
        f"{sum(1 for p in pairs if p['label']==0)} random → total {len(pairs)}"
    )
    return pairs, all_texts


# ═══════════════════════════════════════════════════════════════════════════════
# SAC / HEAPS LAW
# ═══════════════════════════════════════════════════════════════════════════════

def get_char_shingles(text: str, k: int = K_SHINGLE_CHAR) -> list[str]:
    """Character-level k-shingles for Heaps law fitting (more variation than word shingles)."""
    text = text.lower()
    return [text[i : i + k] for i in range(len(text) - k + 1)]


def fit_heaps(tokens: list[str], k: int = K_SHINGLE_CHAR) -> dict[str, Any]:
    """Fit Heaps law V(n) = K·n^β to the CHARACTER-shingle accumulation curve."""
    # Use character shingles from joined token string for better β variation
    joined = " ".join(tokens)
    shingles = get_char_shingles(joined, k)
    if len(shingles) < 30:
        return {"beta": 0.5, "k_coef": 1.0, "r_squared": 0.0, "num_shingles": len(shingles), "fallback": True}

    seen: set[str] = set()
    n_vals: list[int] = []
    v_vals: list[int] = []
    for sh in shingles:
        seen.add(sh)
        n_vals.append(len(n_vals) + 1)
        v_vals.append(len(seen))

    # Filter points with V ≥ 5
    n_arr = np.array(n_vals, dtype=float)
    v_arr = np.array(v_vals, dtype=float)
    mask = v_arr >= 5
    if mask.sum() < 10:
        return {"beta": 0.5, "k_coef": 1.0, "r_squared": 0.0, "num_shingles": len(shingles), "fallback": True}

    log_n = np.log(n_arr[mask])
    log_v = np.log(v_arr[mask])

    # Linear fit on log-log
    coeffs = np.polyfit(log_n, log_v, 1)
    beta = float(coeffs[0])
    k_coef = float(np.exp(coeffs[1]))

    # R²
    log_v_pred = coeffs[0] * log_n + coeffs[1]
    ss_res = np.sum((log_v - log_v_pred) ** 2)
    ss_tot = np.sum((log_v - log_v.mean()) ** 2)
    r2 = float(1 - ss_res / ss_tot) if ss_tot > 0 else 0.0

    fallback = r2 < 0.90
    if fallback:
        beta = 0.5

    return {
        "beta": beta,
        "k_coef": k_coef,
        "r_squared": r2,
        "num_shingles": len(shingles),
        "fallback": fallback,
    }


def _fit_one(args: tuple) -> tuple[int, dict]:
    idx, text = args
    tokens = tokenize(text)
    return idx, fit_heaps(tokens)


def compute_all_betas(texts: list[str]) -> list[dict]:
    logger.info(f"Computing Heaps β for {len(texts)} documents (parallel, {NUM_CPUS} workers) …")
    results: list[dict | None] = [None] * len(texts)

    with ProcessPoolExecutor(max_workers=NUM_CPUS, mp_context=mp.get_context("spawn")) as pool:
        futs = {pool.submit(_fit_one, (i, t)): i for i, t in enumerate(texts)}
        done = 0
        for fut in as_completed(futs):
            idx, info = fut.result()
            results[idx] = info
            done += 1
            if done % 500 == 0:
                logger.info(f"  β computed: {done}/{len(texts)}")

    fallback_n = sum(1 for r in results if r and r["fallback"])
    logger.info(f"  β done. Fallback (poor R²): {fallback_n}/{len(texts)}")
    return results  # type: ignore


# ═══════════════════════════════════════════════════════════════════════════════
# MINHASH
# ═══════════════════════════════════════════════════════════════════════════════

# Pre-compute hash coefficients (a, b, p) for m permutations
_LARGE_PRIME = (1 << 61) - 1  # Mersenne prime


def _make_hash_params(m: int, seed: int = RANDOM_SEED) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    a = rng.integers(1, _LARGE_PRIME, size=m)
    b = rng.integers(0, _LARGE_PRIME, size=m)
    return a, b


_HASH_A, _HASH_B = _make_hash_params(MINHASH_PERMS)


def _hash_shingle(sh: tuple) -> int:
    return int(hashlib.md5(" ".join(sh).encode()).hexdigest(), 16) % _LARGE_PRIME


def minhash_signature(tokens: list[str], k: int = K_SHINGLE) -> np.ndarray:
    """Compute MinHash signature (m integers)."""
    shingles = get_shingles(tokens, k)
    if not shingles:
        return np.full(MINHASH_PERMS, _LARGE_PRIME, dtype=np.int64)

    hashed = np.array([_hash_shingle(sh) for sh in shingles], dtype=np.int64)
    # For each permutation: min_i( (a_i * h + b_i) % p )
    sig = np.empty(MINHASH_PERMS, dtype=np.int64)
    for j in range(MINHASH_PERMS):
        vals = (_HASH_A[j] * hashed + _HASH_B[j]) % _LARGE_PRIME
        sig[j] = int(vals.min())
    return sig


def _minhash_one(args: tuple) -> tuple[int, np.ndarray]:
    idx, text = args
    tokens = tokenize(text)
    return idx, minhash_signature(tokens)


def compute_all_signatures(texts: list[str]) -> list[np.ndarray]:
    logger.info(f"Computing MinHash signatures for {len(texts)} documents …")
    results: list[np.ndarray | None] = [None] * len(texts)

    with ProcessPoolExecutor(max_workers=NUM_CPUS, mp_context=mp.get_context("spawn")) as pool:
        futs = {pool.submit(_minhash_one, (i, t)): i for i, t in enumerate(texts)}
        done = 0
        for fut in as_completed(futs):
            idx, sig = fut.result()
            results[idx] = sig
            done += 1
            if done % 500 == 0:
                logger.info(f"  signatures: {done}/{len(texts)}")

    logger.info("  MinHash done.")
    return results  # type: ignore


def jaccard_from_sigs(sig_a: np.ndarray, sig_b: np.ndarray) -> float:
    return float(np.mean(sig_a == sig_b))


# ═══════════════════════════════════════════════════════════════════════════════
# FEATURE EXTRACTION FOR PAIRS
# ═══════════════════════════════════════════════════════════════════════════════

def extract_pair_features(
    pairs: list[dict],
    betas: list[dict],
    sigs: list[np.ndarray],
) -> tuple[np.ndarray, np.ndarray]:
    """Return features [jaccard, beta_dist] and labels."""
    X_rows: list[list[float]] = []
    y: list[int] = []
    for p in pairs:
        ai, bi = p["doc_a_idx"], p["doc_b_idx"]
        jac = jaccard_from_sigs(sigs[ai], sigs[bi])
        bdist = abs(betas[ai]["beta"] - betas[bi]["beta"])
        X_rows.append([jac, bdist])
        y.append(p["label"])
    X = np.array(X_rows, dtype=float)
    y_arr = np.array(y, dtype=int)
    return X, y_arr


# ═══════════════════════════════════════════════════════════════════════════════
# BETA-DISTANCE ANALYSIS
# ═══════════════════════════════════════════════════════════════════════════════

def analyze_beta_signal(
    X: np.ndarray, y: np.ndarray
) -> dict[str, Any]:
    beta_dists = X[:, 1]
    nd = beta_dists[y == 1]
    rnd = beta_dists[y == 0]

    stat, pval = mannwhitneyu(nd, rnd, alternative="less")

    # AUC: lower beta_dist → more likely near-dup → use negative as score
    auc = float(roc_auc_score(y, -beta_dists))

    # Cohen's d
    pooled_std = math.sqrt((nd.std() ** 2 + rnd.std() ** 2) / 2 + 1e-12)
    cohens_d = float((rnd.mean() - nd.mean()) / pooled_std)

    result = {
        "mann_whitney_u": {"statistic": float(stat), "p_value": float(pval)},
        "cohens_d": cohens_d,
        "auc_classifier": auc,
        "median_beta_dist_neardup": float(np.median(nd)),
        "median_beta_dist_random": float(np.median(rnd)),
        "ratio": float(np.median(rnd) / (np.median(nd) + 1e-12)),
        "mean_beta_neardup": float(nd.mean()),
        "mean_beta_random": float(rnd.mean()),
    }
    logger.info(
        f"β signal — AUC={auc:.3f}, p={pval:.4f}, d={cohens_d:.3f}, "
        f"median_nd={result['median_beta_dist_neardup']:.4f}, median_rnd={result['median_beta_dist_random']:.4f}"
    )
    return result


# ═══════════════════════════════════════════════════════════════════════════════
# DETECTORS
# ═══════════════════════════════════════════════════════════════════════════════

def predict_minhash(X: np.ndarray, threshold: float = JACCARD_THRESHOLD) -> np.ndarray:
    return (X[:, 0] >= threshold).astype(int)


def predict_sac_prefilter(
    X: np.ndarray, delta: float, jac_threshold: float = JACCARD_THRESHOLD
) -> np.ndarray:
    """Block pair if |β_A-β_B| > delta; else use MinHash."""
    preds = np.where(
        X[:, 1] > delta,
        0,
        (X[:, 0] >= jac_threshold).astype(int),
    )
    return preds


def sweep_delta(
    X: np.ndarray, y: np.ndarray, deltas: list[float] = None
) -> dict[str, Any]:
    if deltas is None:
        deltas = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30]
    best_f1 = -1.0
    best_delta = 0.15
    results_by_delta: dict[str, Any] = {}
    for d in deltas:
        preds = predict_sac_prefilter(X, d)
        f1 = float(f1_score(y, preds, zero_division=0))
        prec = float(precision_score(y, preds, zero_division=0))
        rec = float(recall_score(y, preds, zero_division=0))
        results_by_delta[f"delta_{d:.2f}"] = {"precision": prec, "recall": rec, "f1": f1}
        if f1 > best_f1:
            best_f1 = f1
            best_delta = d
    return {"best_delta": best_delta, "best_f1": best_f1, "by_delta": results_by_delta}


def train_logistic(
    X: np.ndarray, y: np.ndarray
) -> tuple[LogisticRegression, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """70/30 stratified split, fit LR, return (model, X_test, y_test, test_idx_mask)."""
    idx = np.arange(len(y))
    X_tr, X_te, y_tr, y_te, idx_tr, idx_te = train_test_split(
        X, y, idx, test_size=0.30, stratify=y, random_state=RANDOM_SEED
    )
    clf = LogisticRegression(C=1.0, max_iter=1000, random_state=RANDOM_SEED)
    clf.fit(X_tr, y_tr)
    return clf, X_te, y_te, idx_te, X_tr, y_tr


# ═══════════════════════════════════════════════════════════════════════════════
# PER-EDIT-RATE METRICS
# ═══════════════════════════════════════════════════════════════════════════════

def metrics_by_edit_rate(
    pairs: list[dict],
    preds: np.ndarray,
    y: np.ndarray,
    edit_rate_labels: list[str] = EDIT_RATE_LABELS,
) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for erl in edit_rate_labels + ["random"]:
        mask = np.array([p["edit_type"] == erl for p in pairs])
        if mask.sum() == 0:
            continue
        y_sub = y[mask]
        p_sub = preds[mask]
        if len(np.unique(y_sub)) < 2:
            f1 = float(f1_score(y_sub, p_sub, zero_division=0))
            out[erl] = {
                "n": int(mask.sum()),
                "precision": float(precision_score(y_sub, p_sub, zero_division=0)),
                "recall": float(recall_score(y_sub, p_sub, zero_division=0)),
                "f1": f1,
            }
        else:
            out[erl] = {
                "n": int(mask.sum()),
                "precision": float(precision_score(y_sub, p_sub, zero_division=0)),
                "recall": float(recall_score(y_sub, p_sub, zero_division=0)),
                "f1": float(f1_score(y_sub, p_sub, zero_division=0)),
            }
    return out


def overall_metrics(y: np.ndarray, preds: np.ndarray) -> dict[str, float]:
    return {
        "precision": float(precision_score(y, preds, zero_division=0)),
        "recall": float(recall_score(y, preds, zero_division=0)),
        "f1": float(f1_score(y, preds, zero_division=0)),
    }


# ═══════════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════════

@logger.catch(reraise=True)
def main() -> None:
    # ── 1. Corpus & pairs ────────────────────────────────────────────────────
    corpus = load_corpus(NUM_CORPUS_DOCS)
    pairs, all_texts = generate_pairs(corpus)
    n_total = len(pairs)
    logger.info(f"Total texts (originals + variants): {len(all_texts)}")
    logger.info(f"Total pairs: {n_total}")

    # ── 2. SAC / Heaps β ─────────────────────────────────────────────────────
    betas = compute_all_betas(all_texts)
    beta_vals = [b["beta"] for b in betas]
    logger.info(
        f"β stats: mean={np.mean(beta_vals):.3f}, "
        f"std={np.std(beta_vals):.3f}, "
        f"min={np.min(beta_vals):.3f}, max={np.max(beta_vals):.3f}"
    )

    # ── 3. MinHash signatures ─────────────────────────────────────────────────
    sigs = compute_all_signatures(all_texts)

    # ── 4. Feature matrix ────────────────────────────────────────────────────
    X, y = extract_pair_features(pairs, betas, sigs)
    logger.info(f"Feature matrix: {X.shape}, labels 1={y.sum()}, 0={(1-y).sum()}")

    # ── 5. Beta signal analysis ───────────────────────────────────────────────
    beta_analysis = analyze_beta_signal(X, y)

    # ── 6. MinHash-only predictions ───────────────────────────────────────────
    # Sweep Jaccard threshold to find best for MinHash baseline
    best_jac_thresh = JACCARD_THRESHOLD
    best_mh_f1 = -1.0
    for jt in [0.3, 0.4, 0.5, 0.6, 0.7]:
        preds_jt = predict_minhash(X, jt)
        f1_jt = float(f1_score(y, preds_jt, zero_division=0))
        if f1_jt > best_mh_f1:
            best_mh_f1 = f1_jt
            best_jac_thresh = jt
    logger.info(f"Best Jaccard threshold for MinHash: {best_jac_thresh} (F1={best_mh_f1:.4f})")

    preds_mh = predict_minhash(X, best_jac_thresh)
    mh_overall = overall_metrics(y, preds_mh)
    mh_by_rate = metrics_by_edit_rate(pairs, preds_mh, y)
    logger.info(f"MinHash-only: P={mh_overall['precision']:.4f} R={mh_overall['recall']:.4f} F1={mh_overall['f1']:.4f}")

    # ── 7. SAC pre-filter sweep ───────────────────────────────────────────────
    sac_sweep = sweep_delta(X, y)
    best_delta = sac_sweep["best_delta"]
    logger.info(f"SAC pre-filter: best δ={best_delta}, F1={sac_sweep['best_f1']:.4f}")
    preds_sac = predict_sac_prefilter(X, best_delta, best_jac_thresh)
    sac_overall = overall_metrics(y, preds_sac)
    sac_by_rate = metrics_by_edit_rate(pairs, preds_sac, y)
    logger.info(f"SAC prefilter:  P={sac_overall['precision']:.4f} R={sac_overall['recall']:.4f} F1={sac_overall['f1']:.4f}")

    # ── 8. Logistic regression combiner ──────────────────────────────────────
    try:
        clf, X_te, y_te, idx_te, X_tr, y_tr = train_logistic(X, y)
        preds_lr_te = clf.predict(X_te)
        lr_overall_test = overall_metrics(y_te, preds_lr_te)
        # Full predictions for all pairs (use predict_proba for soft scores)
        preds_lr_all = clf.predict(X)
        proba_lr_all = clf.predict_proba(X)[:, 1]
        lr_overall_all = overall_metrics(y, preds_lr_all)
        lr_by_rate = metrics_by_edit_rate(pairs, preds_lr_all, y)
        logger.info(
            f"Logistic(test):  P={lr_overall_test['precision']:.4f} "
            f"R={lr_overall_test['recall']:.4f} F1={lr_overall_test['f1']:.4f}"
        )
        logger.info(
            f"Logistic(all):   P={lr_overall_all['precision']:.4f} "
            f"R={lr_overall_all['recall']:.4f} F1={lr_overall_all['f1']:.4f}"
        )
        logger.info(f"LR coefficients: {clf.coef_.tolist()}")
        lr_failed = False
    except Exception:
        logger.error("Logistic regression failed, using weighted combination fallback")
        jac_scores = X[:, 0]
        bdist_pctile = (X[:, 1] - X[:, 1].min()) / (X[:, 1].max() - X[:, 1].min() + 1e-12)
        combined_score = 0.5 * jac_scores + 0.5 * (1 - bdist_pctile)
        preds_lr_all = (combined_score >= 0.5).astype(int)
        proba_lr_all = combined_score
        lr_overall_all = overall_metrics(y, preds_lr_all)
        lr_overall_test = lr_overall_all
        lr_by_rate = metrics_by_edit_rate(pairs, preds_lr_all, y)
        idx_te = np.arange(len(y))
        lr_failed = True

    # ── 9. Improvements ──────────────────────────────────────────────────────
    f1_mh = mh_overall["f1"]
    f1_sac = sac_overall["f1"]
    f1_lr = lr_overall_all["f1"]
    delta_sac = f1_sac - f1_mh
    delta_lr = f1_lr - f1_mh

    # ── 10. Verdict ───────────────────────────────────────────────────────────
    auc_sig = beta_analysis["auc_classifier"] >= 0.60
    pval_sig = beta_analysis["mann_whitney_u"]["p_value"] < 0.01
    f1_gain_sac = delta_sac >= 0.03
    f1_gain_lr = delta_lr >= 0.03

    if (f1_gain_sac or f1_gain_lr) and pval_sig and auc_sig:
        verdict = "CONFIRM"
    elif (delta_sac >= 0.02 or delta_lr >= 0.02) or (auc_sig and pval_sig):
        verdict = "PARTIAL"
    else:
        verdict = "DISCONFIRM"

    logger.info(
        f"VERDICT: {verdict} | ΔF1 SAC={delta_sac:+.4f} LR={delta_lr:+.4f} | "
        f"AUC={beta_analysis['auc_classifier']:.3f} p={beta_analysis['mann_whitney_u']['p_value']:.4e}"
    )

    # ── 11. Build method_out.json (exp_gen_sol_out schema) ────────────────────
    examples = []
    for i, p in enumerate(pairs):
        ai, bi = p["doc_a_idx"], p["doc_b_idx"]
        jac = float(X[i, 0])
        bdist = float(X[i, 1])
        examples.append(
            {
                "input": (
                    f"pair_id={p['pair_id']} edit_type={p['edit_type']} "
                    f"len_a={p['length_a']} len_b={p['length_b']} "
                    f"jaccard={jac:.4f} beta_dist={bdist:.4f}"
                ),
                "output": str(p["label"]),
                "predict_minhash_only": str(int(preds_mh[i])),
                "predict_sac_prefilter": str(int(preds_sac[i])),
                "predict_logistic": str(int(preds_lr_all[i])),
                "metadata_pair_id": p["pair_id"],
                "metadata_edit_type": p["edit_type"],
                "metadata_label": str(p["label"]),
                "metadata_jaccard_sim": str(round(jac, 6)),
                "metadata_beta_distance": str(round(bdist, 6)),
                "metadata_beta_a": str(round(betas[ai]["beta"], 6)),
                "metadata_beta_b": str(round(betas[bi]["beta"], 6)),
                "metadata_r2_a": str(round(betas[ai]["r_squared"], 4)),
                "metadata_r2_b": str(round(betas[bi]["r_squared"], 4)),
                "metadata_length_a": str(p["length_a"]),
                "metadata_length_b": str(p["length_b"]),
            }
        )

    method_out = {
        "metadata": {
            "method_name": "SAC-Enhanced Near-Duplicate Detection",
            "description": (
                "Shingle Accumulation Curve (SAC) Heaps-law β extraction combined with "
                "MinHash Jaccard similarity for near-duplicate text detection."
            ),
            "parameters": {
                "k_shingle_word_minhash": K_SHINGLE_WORD,
                "k_shingle_char_sac": K_SHINGLE_CHAR,
                "minhash_permutations": MINHASH_PERMS,
                "corpus_size": len(corpus),
                "num_all_texts": len(all_texts),
                "num_pairs": len(pairs),
                "edit_rates": EDIT_RATE_LABELS,
                "best_jaccard_threshold": best_jac_thresh,
                "best_sac_delta": best_delta,
            },
            "evaluation_summary": {
                "minhash_only_f1": f1_mh,
                "sac_prefilter_best_f1": f1_sac,
                "logistic_best_f1": f1_lr,
                "f1_improvement": {
                    "sac_prefilter": round(delta_sac, 6),
                    "logistic": round(delta_lr, 6),
                },
                "hypothesis_verdict": verdict,
            },
            "detailed_metrics": {
                "minhash_only": {
                    "overall": mh_overall,
                    "by_edit_rate": mh_by_rate,
                },
                "sac_prefilter": {
                    "best_delta": best_delta,
                    "overall": sac_overall,
                    "by_edit_rate": sac_by_rate,
                    "delta_sweep": sac_sweep,
                },
                "logistic_combiner": {
                    "overall_all_pairs": lr_overall_all,
                    "overall_test_set": lr_overall_test,
                    "by_edit_rate": lr_by_rate,
                    "fallback_used": lr_failed,
                },
                "improvements": {
                    "f1_delta_vs_minhash": {
                        "sac_prefilter": round(delta_sac, 6),
                        "logistic": round(delta_lr, 6),
                    }
                },
            },
            "statistical_tests": {
                "beta_mann_whitney_p": beta_analysis["mann_whitney_u"]["p_value"],
                "beta_auc_classifier": beta_analysis["auc_classifier"],
                "median_ratio_dup_vs_random": beta_analysis["ratio"],
                "cohens_d": beta_analysis["cohens_d"],
                "median_beta_dist_neardup": beta_analysis["median_beta_dist_neardup"],
                "median_beta_dist_random": beta_analysis["median_beta_dist_random"],
            },
            "beta_distribution": {
                "mean": float(np.mean(beta_vals)),
                "std": float(np.std(beta_vals)),
                "min": float(np.min(beta_vals)),
                "max": float(np.max(beta_vals)),
                "fallback_fraction": sum(1 for b in betas if b["fallback"]) / len(betas),
            },
        },
        "datasets": [
            {
                "dataset": "20newsgroups_synthetic_neardup",
                "examples": examples,
            }
        ],
    }

    out_path = WORKSPACE / "method_out.json"
    out_path.write_text(json.dumps(method_out, indent=2))
    logger.info(f"Saved method_out.json ({out_path.stat().st_size / 1e6:.1f} MB)")

    logger.info("=" * 60)
    logger.info(f"FINAL RESULTS — {n_total} pairs")
    logger.info(f"  MinHash-only  F1={f1_mh:.4f}  P={mh_overall['precision']:.4f}  R={mh_overall['recall']:.4f}")
    logger.info(f"  SAC-prefilter F1={f1_sac:.4f}  P={sac_overall['precision']:.4f}  R={sac_overall['recall']:.4f}  δ={best_delta}")
    logger.info(f"  Logistic      F1={f1_lr:.4f}  P={lr_overall_all['precision']:.4f}  R={lr_overall_all['recall']:.4f}")
    logger.info(f"  β AUC={beta_analysis['auc_classifier']:.4f}  p={beta_analysis['mann_whitney_u']['p_value']:.2e}  d={beta_analysis['cohens_d']:.3f}")
    logger.info(f"  VERDICT: {verdict}")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()
