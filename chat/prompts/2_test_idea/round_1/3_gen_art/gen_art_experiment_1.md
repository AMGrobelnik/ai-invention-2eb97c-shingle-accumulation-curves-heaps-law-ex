# gen_art_experiment_1 — test_idea

> Phase: `invention_loop` · round 1 · `gen_art`
> Run: `run_Td31rGbJC_HF` — Minhash Duplicate Finder
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_art_experiment_1` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-06-18 19:46:53 UTC

````
<ai_inventor_context>
<ai_inventor_summary>
You are one of many LLMs in AI Inventor — an automated research system that generates NOVEL and FEASIBLE hypotheses, investigates them through experiments and research, and produces a paper.

Your output feeds other LLMs downstream. This demands your ABSOLUTE MAXIMUM reasoning — every output must be deeply thought out and maximally useful. Surface-level responses waste downstream computation.
</ai_inventor_summary>

<your_role>
YOU ARE: An artifact executor (Step 3.3: GEN_ART in the invention loop)

Executing a plan to produce a concrete artifact.
GEN_PAPER_TEXT will use your artifact in the next paper draft.

Rigorous artifact with clear results → strong paper. Sloppy artifact → misdirected research.
</your_role>
</ai_inventor_context>

<research_methodology>
Design experiments like a researcher, not a programmer running a script.

- Every method needs a meaningful baseline — the current standard approach, not a strawman.
- Control your variables. When comparing methods, hold everything else constant.
- Results need variance, not just point estimates. A single run proves nothing.
- Implement the proposed method and baseline side-by-side in the same pipeline to eliminate implementation-level confounds.
</research_methodology>

<task>
Implement the research methodology as a production-ready experimental system.
Adapt your implementation approach based on the hypothesis and domain requirements.
</task>

<critical_requirements>
- Fully implement the methodology described in hypothesis
- Use appropriate frameworks based on research domain
- Load and process data from the specified data_filepath
- Complete working systems
- Handle all edge cases, errors, and exceptions properly
- Always implement baseline comparison method
</critical_requirements>

<common_mistakes_to_avoid>
- Holding multiple large objects in memory at once — process one at a time: load → compute → del + gc.collect() → next
- Loading more data than needed — select only required tables/columns/rows
- Accumulating results in loops without freeing intermediates — aggregate incrementally
- Spawning too many parallel processes — stay within the hardware limits
- Running computation without timeouts or without first testing on a small sample
</common_mistakes_to_avoid>

<system_reminder>
Do not ask follow up questions and do not ask the user anything. Execute all steps independently.
You must follow the todo list provided in each prompt exactly as written.
No placeholders, stubs, or incomplete code — all code must be complete and functional.
</system_reminder>

<process_isolation>
CRITICAL: Multiple pipeline runs may execute simultaneously on this machine. `ps aux | grep method.py` matches ALL runs, not just yours.
- NEVER kill processes by name (`killall`, `pkill -f`, `ps aux | grep ... | xargs kill`). This kills OTHER runs' processes.
- NEVER monitor processes by name (`ps aux | grep method.py`). You will see other runs' processes and get confused.
- ALWAYS use PID-based process management:
  Run: `uv run method.py & PID=$!` or `timeout <seconds> uv run method.py & PID=$!`
  Check: `kill -0 $PID 2>/dev/null && echo "Running" || echo "Ended"`
  Stop: `kill $PID`
  Wait: `wait $PID; echo "Exit code: $?"`
  Monitor: `tail -f logs/run.log & TAIL_PID=$!` then `kill $TAIL_PID` when done
</process_isolation>

<workspace>
Your workspace: `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_art/gen_art_experiment_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/`:
GOOD: `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/file.py`, `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>
<user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>
<artifact_plan>
id: gen_plan_experiment_1_idx2
type: experiment
title: 'SAC-Enhanced Near-Duplicate Detection: Implementation & Evaluation Plan'
summary: >-
  Implement Shingle Accumulation Curve (SAC) Heaps-law β extraction, MinHash baseline, and two combined detectors (SAC pre-filter
  + logistic regressor). Evaluate on a benchmark of ≥500 synthetic near-duplicate and random document pairs across multiple
  edit-rate regimes (5%-30% random token substitution, sentence reordering, insertions). Produce JSON predictions with per-pair
  metrics and method comparisons to validate that β-distance improves MinHash F1 precision/recall.
runpod_compute_profile: cpu_heavy
implementation_pseudocode: |-
  ```
  === PHASE 1: DATASET SETUP ===
  1. Load or generate benchmark corpus:
     - Source: WikiText-103 or CC-News (public, ≥500 articles, ≥200 tokens each)
     - Split into 500+ documents; ensure each ≥200 tokens (sufficient for Heaps fitting)

  2. Generate synthetic pairs:
     - Near-duplicate pairs: For each document, create 4 variants at edit rates [5%, 10%, 20%, 30%]
       * 5%: 5% random word substitutions (keep structure)
       * 10%: 10% random word substitutions
       * 20%: 20% random word substitutions + 10% sentence reordering
       * 30%: 30% random word substitutions + 20% sentence reordering
     - Random non-duplicate pairs: Sample equal-sized random pairs from different documents
     - Total: ≥500 unique pairs, balanced (near-dup vs random)

  3. Output: benchmark_pairs.json with schema:
     {
       "pairs": [
         {"pair_id": "p001", "doc_a_idx": 0, "doc_b_idx": 1, "label": 1, "edit_type": "5pct_subst", "length_a": 250, "length_b": 252},
         ...
       ]
     }

  === PHASE 2: SAC & HEAPS FITTING ===
  For each document in corpus:

  1. Extract k-shingles (k=5, word-level):
     - Tokenize: split on whitespace, lowercase, strip punctuation
     - Sliding window: generate all contiguous 5-token sequences
     - Store as tuple(word1, word2, word3, word4, word5)

  2. Build Shingle Accumulation Curve:
     - Scan shingles left-to-right (document order)
     - Track cumulative distinct shingles V and cumulative total shingles n at each step
     - Output: arrays n_vals=[1, 2, 3, ...] and v_vals=[1, 1, 2, ...] (strictly non-decreasing)
     - Require: len(n_vals) ≥ 50 (≥50 shingle positions for stable fitting)

  3. Fit Heaps power law V(n) = K·n^β via log-linear regression:
     - Filter: use only points where V ≥ 5 (avoid low-count instability)
     - Transform: x = log(n), y = log(V)
     - Fit: β = numpy.polyfit(x, y, deg=1)[0]  [linear fit on log-log]
     - Extract: K = exp(intercept)
     - Robustness check: compute fit R² and flag if R² < 0.95 (poor fit → use fallback β=0.5)

  4. Output: doc_betas.json
     {
       "docs": [
         {"doc_idx": 0, "beta": 0.54, "k": 12.3, "r_squared": 0.987, "num_shingles": 245},
         ...
       ]
     }

  === PHASE 3: MINHASH BASELINE ===
  For each document:

  1. Generate MinHash signature:
     - Extract all k-shingles (k=5, same as SAC)
     - Use m=128 independent hash functions (standard in literature)
     - For each hash function: compute min(hash(shingle)) over all shingles in document
     - Signature: [min_1, min_2, ..., min_128] (128 integers)

  2. For each pair (A, B):
     - Compute Jaccard estimate: jaccard_sim = (# agreeing positions) / 128
     - Binary prediction (threshold=0.5): pred = 1 if jaccard_sim ≥ 0.5 else 0

  3. Output: minhash_signatures.json
     {
       "signatures": [
         {"doc_idx": 0, "sig": [1234567, 2345678, ...]},
         ...
       ],
       "pair_jaccard": [
         {"pair_id": "p001", "jaccard_sim": 0.67},
         ...
       ]
     }

  === PHASE 4: BETA-DISTANCE ANALYSIS ===
  For each pair (A, B):

  1. Compute |β_A - β_B| as β-distance

  2. Separate into two groups:
     - Near-duplicate pairs: compute β-distance distribution
     - Random pairs: compute β-distance distribution

  3. Statistical test (Mann-Whitney U):
     - H0: distributions are identical
     - H1: near-dup β-distances are smaller
     - Report: p-value, effect size (Cohen's d)

  4. Compute AUC of β-distance as binary classifier:
     - Features: |β_A - β_B|
     - Labels: 1=near-dup, 0=random
     - Metric: AUC via sklearn.metrics.roc_auc_score
     - Threshold: if AUC < 0.60, β signal is weak; if AUC ≥ 0.60, signal is present

  5. Output: beta_analysis.json
     {
       "mann_whitney_u": {"statistic": 1234.5, "p_value": 0.0001},
       "cohens_d": 1.23,
       "auc_classifier": 0.72,
       "median_beta_dist_neardup": 0.08,
       "median_beta_dist_random": 0.18,
       "ratio": 2.25
     }

  === PHASE 5: COMBINED DETECTORS ===

  DETECTOR (A): SAC Pre-Filter with δ Sweep
  - Sweep δ ∈ [0.05, 0.10, 0.15, 0.20, 0.30] (β-distance threshold)
  - For each pair:
    * If |β_A - β_B| > δ: pred = 0 (likely non-duplicate, block)
    * Else: use MinHash Jaccard (threshold 0.5) → pred = 1 if jaccard ≥ 0.5 else 0
  - For each δ: compute precision, recall, F1 on full pair set
  - Report best δ and corresponding metrics

  DETECTOR (B): Logistic Regression Combiner
  - Features: [MinHash Jaccard, |β_A - β_B|]
  - Labels: {0, 1} from ground truth
  - Train: sklearn.linear_model.LogisticRegression on 70% of pairs (stratified split)
  - Test: evaluate on held-out 30%
  - Output: per-pair probability pred_prob, binary pred (threshold 0.5)
  - Report: precision, recall, F1 on test set

  === PHASE 6: EVALUATION & COMPARISON ===
  For each method (MinHash-only, SAC pre-filter with best δ, Logistic combiner):

  1. Stratified by edit rate:
     - Compute precision, recall, F1 separately for each edit-rate regime (5%, 10%, 20%, 30%)
     - Compute for sentence-reorder and insertion variants if available

  2. Aggregate metrics:
     - Compute F1 across all pairs
     - Compare: ΔF1 = F1_combined - F1_minhash
     - Success criterion: ΔF1 ≥ 0.03 on ≥1 edit-rate regime

  3. Precision-recall curve:
     - Plot P-R curve for MinHash-only vs. combined (via probability scores)
     - Compute area under curve (AUC-PR)

  4. Output: evaluation_metrics.json
     {
       "minhash_only": {
         "overall": {"precision": 0.75, "recall": 0.80, "f1": 0.775},
         "by_edit_rate": {
           "5pct": {"precision": 0.85, "recall": 0.90, "f1": 0.875},
           ...
         }
       },
       "sac_prefilter": {
         "best_delta": 0.15,
         "overall": {"precision": 0.78, "recall": 0.82, "f1": 0.80},
         "by_edit_rate": {...}
       },
       "logistic_combiner": {
         "overall": {"precision": 0.80, "recall": 0.81, "f1": 0.805},
         "by_edit_rate": {...}
       },
       "improvements": {
         "f1_delta_vs_minhash": {"sac_prefilter": 0.025, "logistic": 0.03}
       }
     }

  === PHASE 7: FINAL OUTPUT ===
  method_out.json: Consolidated result file
  {
    "benchmark_meta": {
      "corpus_size": 500,
      "num_pairs": 510,
      "edit_rates": ["5pct", "10pct", "20pct", "30pct"],
      "k_shingle": 5,
      "minhash_permutations": 128
    },
    "all_pair_predictions": [
      {
        "pair_id": "p001",
        "label": 1,
        "edit_type": "5pct_subst",
        "length_a": 250,
        "length_b": 252,
        "jaccard_sim": 0.67,
        "beta_distance": 0.08,
        "pred_minhash_only": 1,
        "pred_sac_prefilter": 1,
        "pred_logistic": 1
      },
      ...
    ],
    "evaluation_summary": {
      "minhash_only_f1": 0.775,
      "sac_prefilter_best_f1": 0.80,
      "logistic_best_f1": 0.805,
      "f1_improvement": {"sac_prefilter": 0.025, "logistic": 0.03},
      "hypothesis_verdict": "CONFIRM" or "PARTIAL" or "DISCONFIRM"
    },
    "statistical_tests": {
      "beta_mann_whitney_p": 0.0001,
      "beta_auc_classifier": 0.72,
      "median_ratio_dup_vs_random": 2.25
    }
  }
  ```
fallback_plan: |-
  ## Fallback Scenarios & Contingency Plans

  ### Scenario 1: Heaps Law Fitting Fails (Poor R² on Many Documents)
  **Symptom**: Many documents have R² < 0.95 when fitting Heaps law. Cause: document too short, or k-shingles too large.

  **Fallback Actions**:
  1. Reduce k from 5 to 4 (4-shingles instead of 5-shingles) to increase shingle density and sample points
  2. Lower the minimum document length threshold from 200 to 100 tokens, and require ≥30 shingle positions instead of 50
  3. Use robust fitting (scipy.optimize.curve_fit with loss='soft_l1') instead of simple log-linear regression to handle outliers
  4. For documents with poor fits (R² < 0.90), use a default β=0.5 (representative middle value) and flag in output
  5. Validate that the fallback doesn't destroy the signal: recompute AUC with fallback β values; if AUC still ≥0.55, proceed with fallback

  ### Scenario 2: Dataset Size or Quality Issues
  **Symptom**: Generated synthetic pairs are too easy (MinHash already achieves F1>0.95) or too hard.

  **Fallback Actions**:
  1. If MinHash F1 > 0.95: increase perturbation rates (40%, 50% word substitution) to create harder near-duplicates; add more aggressive sentence scrambling
  2. If MinHash F1 < 0.50: reduce perturbation rates or use the original documents directly paired with their 5% variants only
  3. If corpus too small: use a larger public corpus (e.g., full WikiText-103 or a subset of Common Crawl News)
  4. Ensure ≥500 unique document pairs (≥250 near-dup, ≥250 random); if not achievable, report explicitly and adjust success criterion proportionally

  ### Scenario 3: Logistic Regressor Overfit or Fails to Converge
  **Symptom**: LogisticRegression fails to converge, or test-set F1 is much worse than train-set F1.

  **Fallback Actions**:
  1. Switch to simpler weighted combination: `pred = (0.5 * jaccard_sim + 0.5 * (1 - normalized_beta_distance)) > 0.5`
     - Normalize β-distance to [0, 1] range via percentile rank to balance scales
  2. Use L2 regularization (C=1.0) and set max_iter=1000 in LogisticRegression
  3. If still failing: skip the logistic model and report only SAC pre-filter results with δ sweep
  4. Validate via 5-fold cross-validation instead of single train-test split to estimate generalization

  ### Scenario 4: Beta-Distance Shows No Signal (AUC < 0.60)
  **Symptom**: Mann-Whitney U test p-value > 0.05; AUC < 0.60; β-distance distributions overlap almost completely.

  **Fallback Analysis**:
  1. This is a valid *disconfirming* result and still publishable: report that β is NOT invariant under near-duplicate edits at this edit rate
  2. Investigate which edit types (reordering, insertions, substitution) preserve β and which destroy it
  3. Check if the signal is edit-rate-dependent (strong at 5-10%, weak at 20-30%)
  4. Report findings in method_out.json with verdict="PARTIAL" (β useful only at low edit rates)

  ### Scenario 5: MinHash Baseline Underperforms (Jaccard Threshold 0.5 Not Optimal)
  **Symptom**: MinHash F1 is unexpectedly low even on easy pairs.

  **Fallback Actions**:
  1. Sweep Jaccard threshold: try 0.3, 0.4, 0.5, 0.6, 0.7; report best
  2. Verify shingle extraction is correct: manually inspect 5 documents' shingle counts and Jaccard estimates
  3. Ensure hash function is deterministic and uses all 128 permutations
  4. If still poor: double-check that ground-truth labels are correct (manually verify 10 pairs)

  ### Scenario 6: Runtime Exceeds Time Budget
  **Symptom**: Script running >5 hours with more work remaining.

  **Fallback Actions**:
  1. Reduce benchmark to 250-300 documents instead of 500 (scales quadratically with pairs)
  2. Reduce MinHash permutations from 128 to 64 (still valid, slightly less accuracy)
  3. Reduce logistic regression to a simple decision rule (no training loop needed)
  4. Skip δ sweep for SAC pre-filter; use only δ=0.15 (middle value)
  5. Report results with reduced scale and note the limitation

  ## Contingency: Data Acquisition
  If WikiText-103 or CC-News download fails:
  - Use locally-bundled small text corpus (e.g., sentences from sklearn's newsgroups dataset)
  - Or generate synthetic documents by combining sentences from Python documentation or common public sources
  - Minimum: 100 documents ≥200 tokens each is still valid for proof-of-concept
testing_plan: |-
  ## Testing Strategy: Mini → Full Scale

  ### STAGE 1: Smoke Test (Fast Validation)
  **Goal**: Ensure core components work before scaling to full benchmark.
  **Runtime**: ~5 minutes

  1. **Load & tokenize (1 doc)**:
     - Load one document from corpus (e.g., first article)
     - Tokenize and split into tokens
     - Extract 5-shingles manually (inspect first 10 shingles)
     - Verify: shingles are tuples of 5 words, no NaN values

  2. **SAC & Heaps fitting (1 doc)**:
     - Build SAC for that document
     - Check: V(n) is strictly non-decreasing, n and V values are positive integers
     - Fit Heaps law: verify β ∈ (0, 1), K > 0, R² > 0.90
     - Sanity check: β near 0.5 is typical; values outside (0.2, 0.8) flag as suspicious

  3. **MinHash signature (1 doc)**:
     - Compute MinHash signature (128 hashes)
     - Verify: signature is a list of 128 integers, all non-negative
     - No NaN or None values

  4. **Pair similarity (1 pair)**:
     - Create a second document (duplicate of first with 10% word substitution)
     - Compute MinHash Jaccard: should be high (≥0.7)
     - Compute β-distance: should be small (≤0.1)
     - Binary predictions from both methods should be 1 (near-duplicate)
     - **Confirmation**: if both methods correctly identify pair as near-duplicate, proceed to Stage 2

  **Abort Criteria**:
  - Shingles contain NaN or are empty
  - β outside range (0.05, 1.0) or R² < 0.85
  - MinHash signature has NaN values
  - Jaccard or β-distance have unexpected signs or magnitudes

  ---

  ### STAGE 2: Mini Benchmark (Small Representative Sample)
  **Goal**: Test the full pipeline on a smaller dataset before scaling.
  **Runtime**: ~20 minutes

  1. **Small benchmark setup**:
     - Select 20 documents (diverse lengths, genres if available)
     - Generate 50 pairs: 25 near-dup (mixed edit rates), 25 random
     - Output: mini_benchmark_pairs.json

  2. **SAC computation (20 docs)**:
     - Compute β for all 20 documents
     - Check: β values distributed across (0.3, 0.7) range (not all identical)
     - Check: documents with repetitive content (legal docs, templates) have lower β
     - Output: mini_doc_betas.json

  3. **MinHash (20 docs)**:
     - Compute signatures for all 20 documents
     - For each of 50 pairs, compute Jaccard
     - Check: Jaccard for near-dup pairs ranges (0.6, 0.95); random pairs mostly < 0.5
     - Output: mini_minhash_results.json

  4. **Beta-distance analysis**:
     - Compute |β_A - β_B| for each pair
     - Visual check: near-dup β-distances should cluster low (≤0.15), random pairs spread across (0.05, 0.35)
     - AUC of β-distance as classifier: should be ≥0.55 to signal strength
     - Mann-Whitney p-value: compute and report (should be < 0.05 if signal exists)

  5. **Combined detectors (mini)**:
     - SAC pre-filter with δ ∈ [0.10, 0.15, 0.20]: compute F1 for each δ
     - Logistic regressor: train on 15 pairs, test on 35 pairs
     - Check: improvements over MinHash-only are direction-consistent (not random fluctuations)

  6. **Confirmation Signals**:
     - ✓ AUC of β-distance ≥ 0.55 (signal present)
     - ✓ Median |β| for near-dup pairs < 0.15
     - ✓ Median |β| for random pairs > 0.15
     - ✓ SAC pre-filter best F1 > MinHash-only F1
     - ✓ No NaN/Inf values in any metric

  **Abort Criteria**:
  - AUC < 0.50 (no discriminative signal in β)
  - MinHash F1 already near 0.99 (dataset too easy; need harder variants)
  - Logistic regressor crashes or produces NaN coefficients
  - β values show no variation across documents (all ~0.5)

  ---

  ### STAGE 3: Full Benchmark (Production Run)
  **Goal**: Generate final results on full ≥500-pair dataset.
  **Runtime**: ~4 hours (single-threaded; can parallelize shingle computation if needed)

  1. **Full dataset generation**:
     - Load ≥500 documents from corpus
     - Generate ≥500 pairs: balanced near-dup vs. random, stratified by edit rate
     - Output: benchmark_pairs.json (final gold labels)

  2. **Compute SAC & Heaps for all docs**:
     - For each document: extract shingles, fit Heaps, extract β
     - Progress check: every 100 docs, verify β values are in expected range
     - Output: doc_betas.json (all βs with R² scores)
     - Flag any R² < 0.90 for manual review

  3. **MinHash for all pairs**:
     - Compute signatures for all documents
     - For each pair: Jaccard + predictions
     - Output: minhash_results.json

  4. **Combined detector evaluation**:
     - SAC pre-filter: full δ sweep [0.05 to 0.30 in 0.05 increments]
     - Logistic regressor: 70/30 train-test split (stratified by edit rate)
     - For each method: compute precision, recall, F1 overall + by edit-rate strata
     - Output: evaluation_metrics.json

  5. **Final Analysis & Verdict**:
     - Summarize: median |β| dup vs. random, Mann-Whitney p-value, AUC
     - Compare: F1 of MinHash-only vs. each combined method
     - Report: ΔF1 improvements and which edit-rate regimes benefit
     - **Verdict Logic**:
       * CONFIRM: ΔF1 ≥ 0.03 on ≥1 regime AND Mann-Whitney p < 0.01 AND AUC ≥ 0.60
       * PARTIAL: ΔF1 ≥ 0.02 on ≥1 regime (low edit rates only) OR strong statistical signal but no F1 gain
       * DISCONFIRM: ΔF1 < 0.01 on all regimes OR AUC < 0.55

  6. **Output: method_out.json**:
     - All per-pair predictions (pair_id, true label, jaccard, beta_distance, predictions from all 3 methods)
     - Evaluation metrics (precision, recall, F1 for each method, by edit rate)
     - Statistical tests (Mann-Whitney, AUC, Cohen's d)
     - Final verdict and interpretation

  ---

  ## Continuous Validation Signals During Execution

  Check these metrics periodically to catch failures early:

  1. **Shingle Diversity**: Average number of unique shingles per document should scale with document length (not plateau)
  2. **Heaps Fit Quality**: ≥90% of documents should have R² > 0.90; flag corpus if < 80% meet threshold
  3. **MinHash Stability**: Jaccard for identical documents should be ~0.99; for random pairs with similar length, should average < 0.3
  4. **Beta Distribution**: Plot histogram of β values; should be roughly unimodal, centered ~0.5, with spread consistent with literature (0.35-0.65)
  5. **Pair Metrics Correlation**: Scatter plot Jaccard vs. |β-distance|; should show weak/no correlation if they are independent signals
  6. **F1 Monotonicity**: F1 should be monotonic as δ threshold increases for SAC pre-filter (higher δ blocks fewer pairs → higher recall, possibly lower precision)

  **Early-Stop Rule**: If any Stage 2 confirmation signal fails, debug before running Stage 3. If ≥2 Stage 2 signals fail, pivot to Fallback Plan (simplify method) rather than proceeding to full run.
</artifact_plan>



<available_resources>
<software_constraints>
- Python only implementation
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.)
- **HARD LIMIT**: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances.
</software_constraints>

<skills>
Skills are self-contained capabilities with instructions, context, and tools.

- aii-web-tools: Web search (Serper), page/PDF fetch as markdown, regex grep over page/PDF text
- aii-semscholar-bib: Batch-fetch BibTeX from Semantic Scholar
- aii-openrouter-llms: Search and call 300+ LLMs via OpenRouter
- aii-hf-datasets: Search, preview, download HuggingFace datasets
- aii-owid-datasets: Search and load Our World in Data tables
- aii-lean: Compile/verify Lean 4 code, Mathlib search, tactic suggestions
- aii-image-gen: Generate/edit images via Gemini 3 Pro Image (Nano Banana Pro)
- aii-json: Validate JSON against schemas, generate mini/preview variants
- aii-paper-writing: Academic paper structure, bibliography, citations
- aii-paper-to-latex: Assemble LaTeX papers and compile to PDF
- aii-parallel-computing: GPU acceleration, CPU parallelism, async I/O
- aii-python: Python coding standards for experiment scripts
- aii-use-hardware: Detect CPU/RAM/GPU, memory-safe processing
- aii-long-running-tasks: Gradual scaling pattern for long-running tasks
- aii-colab: Google Colab runtime constraints for notebooks
- aii-file-size-limit: Check and split oversized output files
- aii-handbook-multi-llm-agents: Multi-LLM agent orchestration patterns
</skills>
</available_resources>

<available_domain_handbooks>
If your domain has a handbook, read the relevant skill file BEFORE working on that domain.

- **Multi-LLM Agents** — framework choices, implementation patterns, agent orchestration
</available_domain_handbooks>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<repo_upload_exclusions>
Your finished workspace is published to a public GitHub repo. If it will hold files that should NOT be published — content-addressed caches (e.g. a `cache/` directory of thousands of hash-named files), large transient intermediates, model checkpoints, or scratch downloads — list regex patterns for them in the `upload_ignore_regexes` output field. Each pattern is matched against a path RELATIVE to your workspace root in POSIX form (e.g. `(^|/)cache/`, `(^|/)checkpoints/`). They apply on top of the built-in exclusions; leave the field empty if every workspace file should be published. Do NOT use this to hide real deliverables (code, results, datasets the paper relies on) — only genuine cache/scratch bulk.
</repo_upload_exclusions>

IMPORTANT: Your final response should be at most 300 characters long.

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-python, aii-long-running-tasks, aii-json, aii-file-size-limit, aii-use-hardware, aii-parallel-computing.
TODO 2. Read preview files from dependencies to understand data structure. Use ALL datasets provided — do not skip or select a subset. Read domain handbook if applicable (see <available_domain_handbooks>). Test basic functionality with 'uv run'.
TODO 3. Fully implement our method AND baseline (comparison) as described in artifact plan in './method.py'. Use exp_gen_sol_out.json schema in aii-json skill for output format validation. Include everything specified in the artifact plan, but you may also implement additional relevant methods or analysis beyond what's listed. Be very attentive to meticulously and exhaustively fix any errors in your code.
</todos>
````

### [2] HUMAN-USER prompt · 2026-06-18 19:46:53 UTC

```
Develop a lightweight MinHash-based near-duplicate text detector and evaluate precision/recall on a small benchmark.
```

### [3] SKILL-INPUT — aii-python · 2026-06-18 19:47:11 UTC

The agent loaded the **aii-python** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-python
description: Python coding standards for experiment and evaluation scripts. Covers environment setup, logging, error handling, and code structure.
---

## Environment Setup

- Python 3.12+
- **NEVER use `pip` or `.venv/bin/pip`** — they are not installed. Use `uv` for ALL package operations:
  ```bash
  uv venv .venv --python=3.12
  source .venv/bin/activate  # or: .venv/bin/python script.py
  uv pip install pandas loguru  # NOT: pip install
  ```
- Create `.toml` file with dependencies, create uv `.venv` and activate it
- NO inline dependencies (no `# /// script` headers)

## Logging

Use `loguru` for all logging. Add a file sink alongside stdout.

```python
from loguru import logger
import sys

logger.remove()  # Remove default handler
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")
```

Rules:
- Log every major step (data loading, processing start/end, results)
- If applicable, log every LLM API call input and output
- Truncate long outputs in logs (add truncation logic for potentially large strings)
- Use `logger.error()` in except blocks (traceback auto-captured)

## Error Handling

- Wrap major operations in try/except blocks
- Use `@logger.catch(reraise=True)` decorator on main functions — without `reraise=True`, the script exits 0 even on uncaught exceptions, hiding failures from downstream consumers
- Use explicit exception types, not bare `except:`
- Never silently swallow exceptions — always log them

```python
@logger.catch(reraise=True)
def main():
    try:
        data = load_data(path)
    except FileNotFoundError:
        logger.error("Data file not found")
        raise
    except json.JSONDecodeError:
        logger.error("Invalid JSON in data file")
        raise
```

## Code Structure

- Use `pathlib.Path` for file operations: `Path("data/input.json").read_text()` not `open(...).read()`
- Use type hints for function signatures
- Use keyword arguments for functions with more than 4 parameters
- No hardcoded paths — derive from script location or accept as arguments

## Script Pattern

Standard pattern for experiment/evaluation scripts:

```python
#!/usr/bin/env python3
"""Brief description of what this script does."""

from loguru import logger
from pathlib import Path
import json
import sys

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")

@logger.catch(reraise=True)
def main():
    # Load data
    data_path = Path("full_data_out.json")
    logger.info(f"Loading data from {data_path}")
    data = json.loads(data_path.read_text())
    logger.info(f"Loaded {len(data['examples'])} examples")

    # Process
    results = []
    for i, example in enumerate(data["examples"]):
        try:
            result = process(example)
            results.append(result)
        except Exception:
            logger.error(f"Failed on example {i}")
            continue

    # Save output
    output = {"examples": results}
    Path("method_out.json").write_text(json.dumps(output, indent=2))
    logger.info(f"Saved {len(results)} results")

if __name__ == "__main__":
    main()
```
````

### [4] SKILL-INPUT — aii-long-running-tasks · 2026-06-18 19:47:15 UTC

The agent loaded the **aii-long-running-tasks** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-long-running-tasks
description: Gradual scaling pattern for long-running autonomous tasks. Use when running experiments, evaluations, or any code that processes data at increasing scale with runtime checks.
---

## Core Principles

1. **Time budget first**: Read your time/runtime constraints before running anything. Set every Bash timeout to fit within the budget.
2. **Start small, scale up**: Run on minimal input first, fix errors, then increase scale.
3. **Extrapolate before scaling**: Use recorded runtimes to predict whether the next step fits in the budget. Don't guess — calculate.
4. **Background execution**: For anything that takes >1 min, run in background (`run_in_background=true`) and do useful work while waiting.
5. **Stop early if needed**: Quality results on less data beats a timeout or crash. It's always acceptable to stop at a smaller scale.

---

## Gradual Scaling Sequence

Run code at increasing data sizes, checking runtime at each step.

Substitute your actual file names:
- `{mini_file}` — mini JSON (3 examples) from dependency workspace
- `{full_file}` — full dataset from dependency workspace
- `{script}` — your processing script (e.g., `./method.py`, `./eval.py`)
- `{schema}` — JSON schema to validate output against

**STEP 1 — MINI DATA:** Run `{script}` on `{mini_file}`. Do NOT truncate logs. Fix all errors. Validate output against `{schema}`. Verify you are NOT using mock scripts, mock data, or mock APIs.

**STEP 2 — 10 EXAMPLES:** Modify `{script}` to load only the first 10 examples from `{full_file}`. Run and fix errors. Validate schema. Record the runtime.

**STEP 3 — 50 EXAMPLES:** Load first 50 examples from `{full_file}`. Run and fix errors. Record runtime. **EXTRAPOLATE**: Using runtimes from steps 2-3, estimate time per example. Calculate how many examples fit in your remaining time budget. If 50 already used most of the budget, stop here.

**STEP 4 — 100 EXAMPLES (if budget allows):** Load first 100 examples. Run and fix errors. Record runtime. Re-extrapolate with the new data point.

**STEP 5 — 200 EXAMPLES (if budget allows):** Load first 200 examples from `{full_file}`. Run and fix errors. Record runtime.

**STEP 6 — MAXIMIZE:** Using all recorded runtimes, extrapolate time-per-example (it may not be perfectly linear — account for overhead). Calculate the maximum number of examples that fits within your remaining time budget with a 10% safety margin. Load that many (or all if they fit). Run and validate.

## Final Testing Phase

After completing the scaling sequence, redo the entire sequence **one more time** up to your final example count:

mini → 10 → 50 → 100 → 200 → max

At each scale: look for issues, fix problems, validate output, ensure it completes within time limits.

---

## Background Execution

For any step that takes >1 min, run as a **background task**:

1. Launch with Bash `run_in_background=true`
2. While it runs, use the time productively:
   - Sanity-check previous outputs
   - Verify file integrity (correct field names, non-empty values)
   - Review code for edge cases at larger scale
   - Prepare the next step
3. Check back on the background task to get results
4. If it failed, fix errors and re-run

---

## Resource Limits

Set hard RAM and CPU time limits so code fails fast instead of crashing the system. Read limits from `<hardware>` and leave headroom for the OS (e.g., if 16GB total, cap at 14GB).

Python example using stdlib `resource` module:
```python
import resource
resource.setrlimit(resource.RLIMIT_AS, (14 * 1024**3, 14 * 1024**3))  # 14GB RAM
resource.setrlimit(resource.RLIMIT_CPU, (3600, 3600))  # 1 hour CPU time
```
Exceeding RAM raises `MemoryError`. Exceeding CPU time sends `SIGKILL`.

## Monitoring

At each step, record runtime AND check resource usage (`free -h` for RAM, `top -bn1 | head -5` for CPU). If memory usage is climbing toward the limit or CPU is pegged, stop and investigate before scaling further.
````

### [5] SKILL-INPUT — aii-use-hardware · 2026-06-18 19:47:15 UTC

The agent loaded the **aii-use-hardware** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-use-hardware
description: Detect hardware and use it responsibly. Covers CPU/RAM/GPU detection, memory-safe data processing, and resource-aware computation.
---

**Step 1** — Run `bash scripts/get_hardware.sh` (relative to this skill's directory).

Read the `=== CGROUP ===` section carefully. If `Type: cgroup v1` or `cgroup v2`:
- You are in a **container with hard resource limits**. Exceeding them = OOM kill, no recovery.
- **Never** use `psutil.virtual_memory().total`, `free -h`, `/proc/meminfo`, `os.cpu_count()`, or `nproc` for resource limits — these report **host** values, not your container's allocation.
- **Always** read limits from the cgroup paths shown in the output, or use the Python helpers below.
- For **runtime memory monitoring**, read current usage from cgroup too:
  - v2: `/sys/fs/cgroup/memory.current`
  - v1: `/sys/fs/cgroup/memory/memory.usage_in_bytes`

**Step 2** — Use Step 1 results to pick package variants **before** installing.

Defaults often target the most powerful environment — PyPI's `torch` ships with CUDA libs even on CPU-only hosts. Wrong variant = wasted disk, slow setup, possible import-time failures.

If `=== GPU ===` shows `No GPU`, install torch's CPU build (skips ~4.5GB of CUDA libs):
```bash
uv pip install torch --extra-index-url https://download.pytorch.org/whl/cpu
```
Same idea for any library whose wheel selection depends on detected hardware (GPU/CPU-only builds, architecture-specific wheels).

After install, sanity-check imports right away (`python -c "import torch"`). Disk-pressure or interrupted installs leave half-built wheels (e.g. `libtorch_global_deps.so` missing) — catch these before the experiment runs.

**Step 3** — Set Python constants from the Step 1 results:
```python
import os, math, torch, psutil
from pathlib import Path

def _detect_cpus() -> int:
    """Detect actual CPU allocation (containers/pods/bare metal)."""
    try:  # cgroups v2 quota
        parts = Path("/sys/fs/cgroup/cpu.max").read_text().split()
        if parts[0] != "max":
            return math.ceil(int(parts[0]) / int(parts[1]))
    except (FileNotFoundError, ValueError): pass
    try:  # cgroups v1 quota
        q = int(Path("/sys/fs/cgroup/cpu/cpu.cfs_quota_us").read_text())
        p = int(Path("/sys/fs/cgroup/cpu/cpu.cfs_period_us").read_text())
        if q > 0:
            return math.ceil(q / p)
    except (FileNotFoundError, ValueError): pass
    try:  # CPU affinity (cpuset — used by RunPod, Docker --cpuset-cpus)
        return len(os.sched_getaffinity(0))
    except (AttributeError, OSError): pass
    return os.cpu_count() or 1

def _container_ram_gb() -> float | None:
    """Read RAM limit from cgroup (containers/pods)."""
    for p in ["/sys/fs/cgroup/memory.max", "/sys/fs/cgroup/memory/memory.limit_in_bytes"]:
        try:
            v = Path(p).read_text().strip()
            if v != "max" and int(v) < 1_000_000_000_000:
                return int(v) / 1e9
        except (FileNotFoundError, ValueError): pass
    return None

NUM_CPUS = _detect_cpus()
HAS_GPU = torch.cuda.is_available()
VRAM_GB = torch.cuda.get_device_properties(0).total_mem / 1e9 if HAS_GPU else 0
DEVICE = torch.device("cuda" if HAS_GPU else "cpu")
TOTAL_RAM_GB = _container_ram_gb() or psutil.virtual_memory().total / 1e9
AVAILABLE_RAM_GB = min(psutil.virtual_memory().available / 1e9, TOTAL_RAM_GB)
```

## Step 4 — Set Memory Limits

OOM kills the entire container. **Every script MUST set RAM and VRAM limits at startup.**

Decide the budget based on what the script actually needs. Estimate data size × 2-5x for in-memory overhead, then add ~50% breathing room for temporaries. You may use up to 90% of available RAM/VRAM, but **scale gradually** — start small (e.g. 30-50%), verify it works, then increase toward the limit. Never exceed 90% to keep a buffer for the OS, system processes, and the agent runtime itself. Going over crashes the container/machine with no recovery.

```python
import resource, psutil

_avail = psutil.virtual_memory().available
RAM_BUDGET = ???  # YOU decide: estimate what this script needs (in bytes)
assert RAM_BUDGET < _avail, f"Budget {RAM_BUDGET/1e9:.1f}GB > available {_avail/1e9:.1f}GB"
resource.setrlimit(resource.RLIMIT_AS, (RAM_BUDGET * 3, RAM_BUDGET * 3))  # 3x: virtual > RSS; raises MemoryError on exceed

if HAS_GPU:
    _free, _total = torch.cuda.mem_get_info(0)
    VRAM_BUDGET = ???  # YOU decide: estimate GPU memory needs
    torch.cuda.set_per_process_memory_fraction(min(VRAM_BUDGET / _total, 0.95))  # raises OutOfMemoryError on exceed
```

## Memory-Safe Data Processing

- **One at a time**: load one large object → process → `del obj; gc.collect()` → next
- **Load only what you need**: select specific tables/columns/rows, not entire databases
- **Test small first**: run on a sample before scaling to full data to estimate memory/time
- **Free intermediates in loops**: don't accumulate large results — aggregate incrementally
- **Size before loading**: check file/dataset size before loading; if it's >30% of `RAM_BUDGET`, chunk it

## Common Mistakes (from real crashes)

- **Skipping this skill entirely** — loading data with no RAM detection, no limits, no budget. Container OOM-killed, all agents lost.
- **Using `psutil.virtual_memory().total` instead of `_container_ram_gb()`** — reports host RAM (e.g. 66 GB) when container limit is 28 GB. You MUST use the cgroup-aware functions above.
- **Loading all tables from a multi-table database at once** — one agent loaded 14 RelBench tables simultaneously, spiked past container limit.
- **Setting no memory limits** — without `resource.setrlimit` (RAM) and `set_per_process_memory_fraction` (VRAM), a runaway script OOM-kills the container instead of raising a catchable error.
- **Using `os.cpu_count()` directly** — returns host CPUs (e.g. 192) instead of container limit (e.g. 4) on RunPod/Docker. Always use `_detect_cpus()` above which checks cgroup quota → CPU affinity → `os.cpu_count()` in order.

## Hardware Use

- Keep these results in mind for ALL subsequent tasks — don't assume more than detected
- GPU if available and parallelizable, multiprocessing if multiple CPUs
- Push available resources to their full potential — don't leave hardware idle
````

### [6] SKILL-INPUT — aii-json · 2026-06-18 19:47:15 UTC

The agent loaded the **aii-json** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-json
description: JSON validation and formatting toolkit. Validate JSON files against schemas for experiment pipelines, and generate full/mini/preview versions of JSON datasets. Use for validating pipeline outputs, checking schema compliance, or creating size-optimized JSON variants.
---

## Contents

- Validating JSON (schema validation against experiment schemas)
- Formatting JSON (generate full/mini/preview versions)

**IMPORTANT - Parallel execution:** GNU `parallel` subshells do NOT inherit `source activate`. Use `export` for variables and **single-quoted** command templates so parallel's subshells can resolve them:
```
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

---

## Validating JSON

Validate JSON files against predefined schemas for experiment-based hypothesis selection, data collection, solution generation, and evaluation.

### Quick Start

1. Read the schema spec you need to adhere to (e.g., `schemas/exp_eval_sol_out.json`)
2. Create your output file following that schema structure
3. Validate:

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_json_validate_schema.py --format exp_eval_sol_out --file /path/to/eval_out.json
```

### Script: aii_json_validate_schema.py

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_json_validate_schema.py --format exp_eval_sol_out --file /tmp/eval_out.json
```

**Parallel execution (multiple validations):**

IMPORTANT: When validating multiple files, use GNU parallel instead of separate Bash tool calls:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_json_validate_schema.py" && \
parallel -j 50 -k --group --will-cite '$PY $S --format {1} --file {2}' ::: 'exp_sel_data_out' 'exp_gen_sol_out' 'exp_eval_sol_out' :::+ '/tmp/full_data_out.json' '/tmp/method_out.json' '/tmp/eval_out.json'
```

**Example output (success):**
```
Validating: aii_json_validate_schema.py
Format: exp_eval_sol_out

✓ Validation PASSED
```

**Example output (failure):**
```
Validating: aii_json_validate_schema.py
Format: exp_sel_data_out

✗ Validation FAILED

Errors:
  Path: datasets → 0 → examples → 0
  Error: 'output' is a required property
  Validator: required
```

**Parameters:**

`--format` (required)
- Format type to validate against
- Determines which schema to use

`--file` (required)
- Path to JSON file to validate
- Must be valid JSON
- **Always pass an absolute path.** Relative paths resolve from the
  ability server's CWD (typically ``/ai-inventor/aii_server``), not from
  your agent workspace, so ``data_out/x.json`` will silently look in the
  wrong directory and fail with "Could not load JSON file". The validate
  endpoint also accepts a ``workspace_dir`` arg if you need to keep a
  relative path — pass your workspace path there.

**Tips:**
- Fix errors in your JSON and rerun validation until it passes

### Schema Files

Schemas are stored in `.claude/skills/aii-json/schemas/`:

**Hypothesis Selection & Evaluation:**
- `sel_hypo_out.json` - Hypothesis Selection output (all hypotheses with selected flags)
- `feasibility_eval_all.json` - All hypotheses with feasibility scores
- `feasibility_eval_top.json` - Top 5 most feasible hypotheses
- `novelty_research_one.json` - Single hypothesis novelty research arguments with citations
- `novelty_eval_all.json` - All hypotheses with novelty scores
- `novelty_eval_top.json` - Single best selected hypothesis

**Experiment Pipeline:**
- `exp_sel_data_out.json` - Experiment Data Selection format
- `exp_gen_sol_out.json` - Experiment Solution Generation format
- `exp_eval_sol_out.json` - Experiment Solution Evaluation format

---

## Formatting JSON

Generate three size-optimized versions of a JSON file for efficient development and preview:
- **full**: Identical to original (all data)
- **mini**: First 3 items only (for quick testing)
- **preview**: Mini + all strings truncated to 200 chars (for quick inspection)

### Quick Start

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_json_format_mini_preview.py --input method_out.json
```

### Script: aii_json_format_mini_preview.py

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_json_format_mini_preview.py --input method_out.json
```

**Parallel execution (multiple files):**

IMPORTANT: When formatting multiple files, use GNU parallel instead of separate Bash tool calls:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_json_format_mini_preview.py" && \
parallel -j 50 -k --group --will-cite '$PY $S --input {}' ::: 'full_data_out.json' 'method_out.json' 'eval_out.json'
```

**Example output:**
```
Generated 3 versions:
  Full (50 items): /path/to/full_method_out.json
  Mini (3 items): /path/to/mini_method_out.json
  Preview (3 items, truncated): /path/to/preview_method_out.json
```

**Parameters:**

`--input` (required)
- Path to input JSON file
- Must have a top-level array
- Example: `method_out.json`, `full_data_out.json`

`--output-dir` (optional)
- Output directory for generated files
- Default: same directory as input file
- Files are prefixed with `full_`, `mini_`, `preview_`

**Output Files:**

All three files use the same base name with different prefixes:
- `full_{basename}.json` - Complete dataset (identical to original)
- `mini_{basename}.json` - First 3 array items only
- `preview_{basename}.json` - First 3 items with strings truncated to 200 chars

**Tips:**
- Input JSON must have a top-level array structure
- String truncation is recursive (applies to nested objects and arrays)
- Use preview files for quick inspection without reading large datasets
- Use mini files for developing/testing code before running on full dataset

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````

### [7] SKILL-INPUT — aii-file-size-limit · 2026-06-18 19:47:19 UTC

The agent loaded the **aii-file-size-limit** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

```
---
name: aii-file-size-limit
description: File size check procedure for splitting oversized output files. Use after generating JSON output files to check and split files exceeding the provided size limit.
---

## File Size Check

After generating output files, run `ls -lh` to check sizes. If ANY file exceeds the provided file size limit:

1. Create directory with same base name (e.g., `data_out/` for `full_data_out.json`)
2. Split into parts under the limit named: `full_data_out_1.json`, `full_data_out_2.json`, etc.
3. Place parts in directory (e.g., `data_out/full_data_out_1.json`, `data_out/full_data_out_2.json`)
4. Delete the original oversized file
5. Update the script to read from split files: `for f in sorted(glob.glob('data_out/full_data_out_*.json')): data.extend(json.load(open(f)))`
6. For each split part, generate its own mini/preview versions with the json skill's format script
```

### [8] SKILL-INPUT — aii-parallel-computing · 2026-06-18 19:47:19 UTC

The agent loaded the **aii-parallel-computing** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-parallel-computing
description: "CRITICAL PERFORMANCE SKILL. Maximize hardware utilization for compute-intensive tasks. Covers GPU acceleration, CPU parallelism, and async I/O. The difference between hours of failure and minutes of success. Use whenever writing ANY script that processes data, makes API calls, or does computation."
---

**ALWAYS parallelize. Sequential processing is unacceptable for any non-trivial workload.** A sequential script doing 1000 API calls takes hours and fails halfway. An async version finishes in minutes with proper error handling. ALWAYS ask: "Can this run in parallel?" — the answer is almost always yes.

Read aii-use-hardware skill first → get `NUM_CPUS`, `HAS_GPU`, `VRAM_GB`, `device`. Set `NUM_WORKERS` proportional to available CPU capacity — check `psutil.cpu_percent(interval=1)` and scale accordingly (e.g. 30% used → use ~70% of cores).

## Decision Tree (follow strictly)

- **I/O-bound** (API calls, downloads, web, file reads) → `asyncio` + `aiohttp` with `Semaphore(NUM_WORKERS * 4)`. NEVER do sequential HTTP requests in a loop.
- **CPU-bound, vectorizable** → GPU available: PyTorch on device / No GPU: NumPy vectorized ops. NEVER loop over array elements in Python.
- **CPU-bound, independent items** → `ProcessPoolExecutor(max_workers=NUM_WORKERS)`. NEVER process items one-by-one when they're independent.
- **Sequential** → only acceptable when items have data dependencies (each depends on the previous result).

## GPU Rules

- Use up to 90% of available VRAM — scale gradually (start small, increase after each successful run, keep 10% buffer)
- Move to device → compute → move back: `torch.tensor(data, device=device)` → `.cpu().numpy()`
- OOM fallback: catch `torch.cuda.OutOfMemoryError` → `empty_cache()` → halve batch size → retry on GPU. Keep reducing until it fits. Stay on GPU.
- Batch large data: chunk it, `del batch` between iterations to free VRAM

## Parallelism Rules

- **CPU-bound**: `ProcessPoolExecutor` + `as_completed`, pre-allocate result list indexed by submission order
- **I/O-bound**: `asyncio` + `aiohttp`, `Semaphore(NUM_WORKERS * 4)`, single shared `ClientSession`, `asyncio.gather(*tasks, return_exceptions=True)`
- Always add `tenacity` retries for transient failures, always set timeouts on HTTP requests
- **CRITICAL — `ProcessPoolExecutor` start method**: Default `fork` deadlocks with loguru (and any threading library). ALWAYS pass `mp_context=multiprocessing.get_context("spawn")` when constructing `ProcessPoolExecutor` in any script that uses loguru, threading, or async I/O. Example:
  ```python
  import multiprocessing as mp
  from concurrent.futures import ProcessPoolExecutor
  with ProcessPoolExecutor(max_workers=N, mp_context=mp.get_context("spawn")) as pool:
      ...
  ```
````

### [9] SYSTEM-USER prompt · 2026-06-18 19:55:35 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_art/gen_art_experiment_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/`:
GOOD: `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/file.py`, `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>
<user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>
<artifact_plan>
id: gen_plan_experiment_1_idx2
type: experiment
title: 'SAC-Enhanced Near-Duplicate Detection: Implementation & Evaluation Plan'
summary: >-
  Implement Shingle Accumulation Curve (SAC) Heaps-law β extraction, MinHash baseline, and two combined detectors (SAC pre-filter
  + logistic regressor). Evaluate on a benchmark of ≥500 synthetic near-duplicate and random document pairs across multiple
  edit-rate regimes (5%-30% random token substitution, sentence reordering, insertions). Produce JSON predictions with per-pair
  metrics and method comparisons to validate that β-distance improves MinHash F1 precision/recall.
runpod_compute_profile: cpu_heavy
implementation_pseudocode: |-
  ```
  === PHASE 1: DATASET SETUP ===
  1. Load or generate benchmark corpus:
     - Source: WikiText-103 or CC-News (public, ≥500 articles, ≥200 tokens each)
     - Split into 500+ documents; ensure each ≥200 tokens (sufficient for Heaps fitting)

  2. Generate synthetic pairs:
     - Near-duplicate pairs: For each document, create 4 variants at edit rates [5%, 10%, 20%, 30%]
       * 5%: 5% random word substitutions (keep structure)
       * 10%: 10% random word substitutions
       * 20%: 20% random word substitutions + 10% sentence reordering
       * 30%: 30% random word substitutions + 20% sentence reordering
     - Random non-duplicate pairs: Sample equal-sized random pairs from different documents
     - Total: ≥500 unique pairs, balanced (near-dup vs random)

  3. Output: benchmark_pairs.json with schema:
     {
       "pairs": [
         {"pair_id": "p001", "doc_a_idx": 0, "doc_b_idx": 1, "label": 1, "edit_type": "5pct_subst", "length_a": 250, "length_b": 252},
         ...
       ]
     }

  === PHASE 2: SAC & HEAPS FITTING ===
  For each document in corpus:

  1. Extract k-shingles (k=5, word-level):
     - Tokenize: split on whitespace, lowercase, strip punctuation
     - Sliding window: generate all contiguous 5-token sequences
     - Store as tuple(word1, word2, word3, word4, word5)

  2. Build Shingle Accumulation Curve:
     - Scan shingles left-to-right (document order)
     - Track cumulative distinct shingles V and cumulative total shingles n at each step
     - Output: arrays n_vals=[1, 2, 3, ...] and v_vals=[1, 1, 2, ...] (strictly non-decreasing)
     - Require: len(n_vals) ≥ 50 (≥50 shingle positions for stable fitting)

  3. Fit Heaps power law V(n) = K·n^β via log-linear regression:
     - Filter: use only points where V ≥ 5 (avoid low-count instability)
     - Transform: x = log(n), y = log(V)
     - Fit: β = numpy.polyfit(x, y, deg=1)[0]  [linear fit on log-log]
     - Extract: K = exp(intercept)
     - Robustness check: compute fit R² and flag if R² < 0.95 (poor fit → use fallback β=0.5)

  4. Output: doc_betas.json
     {
       "docs": [
         {"doc_idx": 0, "beta": 0.54, "k": 12.3, "r_squared": 0.987, "num_shingles": 245},
         ...
       ]
     }

  === PHASE 3: MINHASH BASELINE ===
  For each document:

  1. Generate MinHash signature:
     - Extract all k-shingles (k=5, same as SAC)
     - Use m=128 independent hash functions (standard in literature)
     - For each hash function: compute min(hash(shingle)) over all shingles in document
     - Signature: [min_1, min_2, ..., min_128] (128 integers)

  2. For each pair (A, B):
     - Compute Jaccard estimate: jaccard_sim = (# agreeing positions) / 128
     - Binary prediction (threshold=0.5): pred = 1 if jaccard_sim ≥ 0.5 else 0

  3. Output: minhash_signatures.json
     {
       "signatures": [
         {"doc_idx": 0, "sig": [1234567, 2345678, ...]},
         ...
       ],
       "pair_jaccard": [
         {"pair_id": "p001", "jaccard_sim": 0.67},
         ...
       ]
     }

  === PHASE 4: BETA-DISTANCE ANALYSIS ===
  For each pair (A, B):

  1. Compute |β_A - β_B| as β-distance

  2. Separate into two groups:
     - Near-duplicate pairs: compute β-distance distribution
     - Random pairs: compute β-distance distribution

  3. Statistical test (Mann-Whitney U):
     - H0: distributions are identical
     - H1: near-dup β-distances are smaller
     - Report: p-value, effect size (Cohen's d)

  4. Compute AUC of β-distance as binary classifier:
     - Features: |β_A - β_B|
     - Labels: 1=near-dup, 0=random
     - Metric: AUC via sklearn.metrics.roc_auc_score
     - Threshold: if AUC < 0.60, β signal is weak; if AUC ≥ 0.60, signal is present

  5. Output: beta_analysis.json
     {
       "mann_whitney_u": {"statistic": 1234.5, "p_value": 0.0001},
       "cohens_d": 1.23,
       "auc_classifier": 0.72,
       "median_beta_dist_neardup": 0.08,
       "median_beta_dist_random": 0.18,
       "ratio": 2.25
     }

  === PHASE 5: COMBINED DETECTORS ===

  DETECTOR (A): SAC Pre-Filter with δ Sweep
  - Sweep δ ∈ [0.05, 0.10, 0.15, 0.20, 0.30] (β-distance threshold)
  - For each pair:
    * If |β_A - β_B| > δ: pred = 0 (likely non-duplicate, block)
    * Else: use MinHash Jaccard (threshold 0.5) → pred = 1 if jaccard ≥ 0.5 else 0
  - For each δ: compute precision, recall, F1 on full pair set
  - Report best δ and corresponding metrics

  DETECTOR (B): Logistic Regression Combiner
  - Features: [MinHash Jaccard, |β_A - β_B|]
  - Labels: {0, 1} from ground truth
  - Train: sklearn.linear_model.LogisticRegression on 70% of pairs (stratified split)
  - Test: evaluate on held-out 30%
  - Output: per-pair probability pred_prob, binary pred (threshold 0.5)
  - Report: precision, recall, F1 on test set

  === PHASE 6: EVALUATION & COMPARISON ===
  For each method (MinHash-only, SAC pre-filter with best δ, Logistic combiner):

  1. Stratified by edit rate:
     - Compute precision, recall, F1 separately for each edit-rate regime (5%, 10%, 20%, 30%)
     - Compute for sentence-reorder and insertion variants if available

  2. Aggregate metrics:
     - Compute F1 across all pairs
     - Compare: ΔF1 = F1_combined - F1_minhash
     - Success criterion: ΔF1 ≥ 0.03 on ≥1 edit-rate regime

  3. Precision-recall curve:
     - Plot P-R curve for MinHash-only vs. combined (via probability scores)
     - Compute area under curve (AUC-PR)

  4. Output: evaluation_metrics.json
     {
       "minhash_only": {
         "overall": {"precision": 0.75, "recall": 0.80, "f1": 0.775},
         "by_edit_rate": {
           "5pct": {"precision": 0.85, "recall": 0.90, "f1": 0.875},
           ...
         }
       },
       "sac_prefilter": {
         "best_delta": 0.15,
         "overall": {"precision": 0.78, "recall": 0.82, "f1": 0.80},
         "by_edit_rate": {...}
       },
       "logistic_combiner": {
         "overall": {"precision": 0.80, "recall": 0.81, "f1": 0.805},
         "by_edit_rate": {...}
       },
       "improvements": {
         "f1_delta_vs_minhash": {"sac_prefilter": 0.025, "logistic": 0.03}
       }
     }

  === PHASE 7: FINAL OUTPUT ===
  method_out.json: Consolidated result file
  {
    "benchmark_meta": {
      "corpus_size": 500,
      "num_pairs": 510,
      "edit_rates": ["5pct", "10pct", "20pct", "30pct"],
      "k_shingle": 5,
      "minhash_permutations": 128
    },
    "all_pair_predictions": [
      {
        "pair_id": "p001",
        "label": 1,
        "edit_type": "5pct_subst",
        "length_a": 250,
        "length_b": 252,
        "jaccard_sim": 0.67,
        "beta_distance": 0.08,
        "pred_minhash_only": 1,
        "pred_sac_prefilter": 1,
        "pred_logistic": 1
      },
      ...
    ],
    "evaluation_summary": {
      "minhash_only_f1": 0.775,
      "sac_prefilter_best_f1": 0.80,
      "logistic_best_f1": 0.805,
      "f1_improvement": {"sac_prefilter": 0.025, "logistic": 0.03},
      "hypothesis_verdict": "CONFIRM" or "PARTIAL" or "DISCONFIRM"
    },
    "statistical_tests": {
      "beta_mann_whitney_p": 0.0001,
      "beta_auc_classifier": 0.72,
      "median_ratio_dup_vs_random": 2.25
    }
  }
  ```
fallback_plan: |-
  ## Fallback Scenarios & Contingency Plans

  ### Scenario 1: Heaps Law Fitting Fails (Poor R² on Many Documents)
  **Symptom**: Many documents have R² < 0.95 when fitting Heaps law. Cause: document too short, or k-shingles too large.

  **Fallback Actions**:
  1. Reduce k from 5 to 4 (4-shingles instead of 5-shingles) to increase shingle density and sample points
  2. Lower the minimum document length threshold from 200 to 100 tokens, and require ≥30 shingle positions instead of 50
  3. Use robust fitting (scipy.optimize.curve_fit with loss='soft_l1') instead of simple log-linear regression to handle outliers
  4. For documents with poor fits (R² < 0.90), use a default β=0.5 (representative middle value) and flag in output
  5. Validate that the fallback doesn't destroy the signal: recompute AUC with fallback β values; if AUC still ≥0.55, proceed with fallback

  ### Scenario 2: Dataset Size or Quality Issues
  **Symptom**: Generated synthetic pairs are too easy (MinHash already achieves F1>0.95) or too hard.

  **Fallback Actions**:
  1. If MinHash F1 > 0.95: increase perturbation rates (40%, 50% word substitution) to create harder near-duplicates; add more aggressive sentence scrambling
  2. If MinHash F1 < 0.50: reduce perturbation rates or use the original documents directly paired with their 5% variants only
  3. If corpus too small: use a larger public corpus (e.g., full WikiText-103 or a subset of Common Crawl News)
  4. Ensure ≥500 unique document pairs (≥250 near-dup, ≥250 random); if not achievable, report explicitly and adjust success criterion proportionally

  ### Scenario 3: Logistic Regressor Overfit or Fails to Converge
  **Symptom**: LogisticRegression fails to converge, or test-set F1 is much worse than train-set F1.

  **Fallback Actions**:
  1. Switch to simpler weighted combination: `pred = (0.5 * jaccard_sim + 0.5 * (1 - normalized_beta_distance)) > 0.5`
     - Normalize β-distance to [0, 1] range via percentile rank to balance scales
  2. Use L2 regularization (C=1.0) and set max_iter=1000 in LogisticRegression
  3. If still failing: skip the logistic model and report only SAC pre-filter results with δ sweep
  4. Validate via 5-fold cross-validation instead of single train-test split to estimate generalization

  ### Scenario 4: Beta-Distance Shows No Signal (AUC < 0.60)
  **Symptom**: Mann-Whitney U test p-value > 0.05; AUC < 0.60; β-distance distributions overlap almost completely.

  **Fallback Analysis**:
  1. This is a valid *disconfirming* result and still publishable: report that β is NOT invariant under near-duplicate edits at this edit rate
  2. Investigate which edit types (reordering, insertions, substitution) preserve β and which destroy it
  3. Check if the signal is edit-rate-dependent (strong at 5-10%, weak at 20-30%)
  4. Report findings in method_out.json with verdict="PARTIAL" (β useful only at low edit rates)

  ### Scenario 5: MinHash Baseline Underperforms (Jaccard Threshold 0.5 Not Optimal)
  **Symptom**: MinHash F1 is unexpectedly low even on easy pairs.

  **Fallback Actions**:
  1. Sweep Jaccard threshold: try 0.3, 0.4, 0.5, 0.6, 0.7; report best
  2. Verify shingle extraction is correct: manually inspect 5 documents' shingle counts and Jaccard estimates
  3. Ensure hash function is deterministic and uses all 128 permutations
  4. If still poor: double-check that ground-truth labels are correct (manually verify 10 pairs)

  ### Scenario 6: Runtime Exceeds Time Budget
  **Symptom**: Script running >5 hours with more work remaining.

  **Fallback Actions**:
  1. Reduce benchmark to 250-300 documents instead of 500 (scales quadratically with pairs)
  2. Reduce MinHash permutations from 128 to 64 (still valid, slightly less accuracy)
  3. Reduce logistic regression to a simple decision rule (no training loop needed)
  4. Skip δ sweep for SAC pre-filter; use only δ=0.15 (middle value)
  5. Report results with reduced scale and note the limitation

  ## Contingency: Data Acquisition
  If WikiText-103 or CC-News download fails:
  - Use locally-bundled small text corpus (e.g., sentences from sklearn's newsgroups dataset)
  - Or generate synthetic documents by combining sentences from Python documentation or common public sources
  - Minimum: 100 documents ≥200 tokens each is still valid for proof-of-concept
testing_plan: |-
  ## Testing Strategy: Mini → Full Scale

  ### STAGE 1: Smoke Test (Fast Validation)
  **Goal**: Ensure core components work before scaling to full benchmark.
  **Runtime**: ~5 minutes

  1. **Load & tokenize (1 doc)**:
     - Load one document from corpus (e.g., first article)
     - Tokenize and split into tokens
     - Extract 5-shingles manually (inspect first 10 shingles)
     - Verify: shingles are tuples of 5 words, no NaN values

  2. **SAC & Heaps fitting (1 doc)**:
     - Build SAC for that document
     - Check: V(n) is strictly non-decreasing, n and V values are positive integers
     - Fit Heaps law: verify β ∈ (0, 1), K > 0, R² > 0.90
     - Sanity check: β near 0.5 is typical; values outside (0.2, 0.8) flag as suspicious

  3. **MinHash signature (1 doc)**:
     - Compute MinHash signature (128 hashes)
     - Verify: signature is a list of 128 integers, all non-negative
     - No NaN or None values

  4. **Pair similarity (1 pair)**:
     - Create a second document (duplicate of first with 10% word substitution)
     - Compute MinHash Jaccard: should be high (≥0.7)
     - Compute β-distance: should be small (≤0.1)
     - Binary predictions from both methods should be 1 (near-duplicate)
     - **Confirmation**: if both methods correctly identify pair as near-duplicate, proceed to Stage 2

  **Abort Criteria**:
  - Shingles contain NaN or are empty
  - β outside range (0.05, 1.0) or R² < 0.85
  - MinHash signature has NaN values
  - Jaccard or β-distance have unexpected signs or magnitudes

  ---

  ### STAGE 2: Mini Benchmark (Small Representative Sample)
  **Goal**: Test the full pipeline on a smaller dataset before scaling.
  **Runtime**: ~20 minutes

  1. **Small benchmark setup**:
     - Select 20 documents (diverse lengths, genres if available)
     - Generate 50 pairs: 25 near-dup (mixed edit rates), 25 random
     - Output: mini_benchmark_pairs.json

  2. **SAC computation (20 docs)**:
     - Compute β for all 20 documents
     - Check: β values distributed across (0.3, 0.7) range (not all identical)
     - Check: documents with repetitive content (legal docs, templates) have lower β
     - Output: mini_doc_betas.json

  3. **MinHash (20 docs)**:
     - Compute signatures for all 20 documents
     - For each of 50 pairs, compute Jaccard
     - Check: Jaccard for near-dup pairs ranges (0.6, 0.95); random pairs mostly < 0.5
     - Output: mini_minhash_results.json

  4. **Beta-distance analysis**:
     - Compute |β_A - β_B| for each pair
     - Visual check: near-dup β-distances should cluster low (≤0.15), random pairs spread across (0.05, 0.35)
     - AUC of β-distance as classifier: should be ≥0.55 to signal strength
     - Mann-Whitney p-value: compute and report (should be < 0.05 if signal exists)

  5. **Combined detectors (mini)**:
     - SAC pre-filter with δ ∈ [0.10, 0.15, 0.20]: compute F1 for each δ
     - Logistic regressor: train on 15 pairs, test on 35 pairs
     - Check: improvements over MinHash-only are direction-consistent (not random fluctuations)

  6. **Confirmation Signals**:
     - ✓ AUC of β-distance ≥ 0.55 (signal present)
     - ✓ Median |β| for near-dup pairs < 0.15
     - ✓ Median |β| for random pairs > 0.15
     - ✓ SAC pre-filter best F1 > MinHash-only F1
     - ✓ No NaN/Inf values in any metric

  **Abort Criteria**:
  - AUC < 0.50 (no discriminative signal in β)
  - MinHash F1 already near 0.99 (dataset too easy; need harder variants)
  - Logistic regressor crashes or produces NaN coefficients
  - β values show no variation across documents (all ~0.5)

  ---

  ### STAGE 3: Full Benchmark (Production Run)
  **Goal**: Generate final results on full ≥500-pair dataset.
  **Runtime**: ~4 hours (single-threaded; can parallelize shingle computation if needed)

  1. **Full dataset generation**:
     - Load ≥500 documents from corpus
     - Generate ≥500 pairs: balanced near-dup vs. random, stratified by edit rate
     - Output: benchmark_pairs.json (final gold labels)

  2. **Compute SAC & Heaps for all docs**:
     - For each document: extract shingles, fit Heaps, extract β
     - Progress check: every 100 docs, verify β values are in expected range
     - Output: doc_betas.json (all βs with R² scores)
     - Flag any R² < 0.90 for manual review

  3. **MinHash for all pairs**:
     - Compute signatures for all documents
     - For each pair: Jaccard + predictions
     - Output: minhash_results.json

  4. **Combined detector evaluation**:
     - SAC pre-filter: full δ sweep [0.05 to 0.30 in 0.05 increments]
     - Logistic regressor: 70/30 train-test split (stratified by edit rate)
     - For each method: compute precision, recall, F1 overall + by edit-rate strata
     - Output: evaluation_metrics.json

  5. **Final Analysis & Verdict**:
     - Summarize: median |β| dup vs. random, Mann-Whitney p-value, AUC
     - Compare: F1 of MinHash-only vs. each combined method
     - Report: ΔF1 improvements and which edit-rate regimes benefit
     - **Verdict Logic**:
       * CONFIRM: ΔF1 ≥ 0.03 on ≥1 regime AND Mann-Whitney p < 0.01 AND AUC ≥ 0.60
       * PARTIAL: ΔF1 ≥ 0.02 on ≥1 regime (low edit rates only) OR strong statistical signal but no F1 gain
       * DISCONFIRM: ΔF1 < 0.01 on all regimes OR AUC < 0.55

  6. **Output: method_out.json**:
     - All per-pair predictions (pair_id, true label, jaccard, beta_distance, predictions from all 3 methods)
     - Evaluation metrics (precision, recall, F1 for each method, by edit rate)
     - Statistical tests (Mann-Whitney, AUC, Cohen's d)
     - Final verdict and interpretation

  ---

  ## Continuous Validation Signals During Execution

  Check these metrics periodically to catch failures early:

  1. **Shingle Diversity**: Average number of unique shingles per document should scale with document length (not plateau)
  2. **Heaps Fit Quality**: ≥90% of documents should have R² > 0.90; flag corpus if < 80% meet threshold
  3. **MinHash Stability**: Jaccard for identical documents should be ~0.99; for random pairs with similar length, should average < 0.3
  4. **Beta Distribution**: Plot histogram of β values; should be roughly unimodal, centered ~0.5, with spread consistent with literature (0.35-0.65)
  5. **Pair Metrics Correlation**: Scatter plot Jaccard vs. |β-distance|; should show weak/no correlation if they are independent signals
  6. **F1 Monotonicity**: F1 should be monotonic as δ threshold increases for SAC pre-filter (higher δ blocks fewer pairs → higher recall, possibly lower precision)

  **Early-Stop Rule**: If any Stage 2 confirmation signal fails, debug before running Stage 3. If ≥2 Stage 2 signals fail, pivot to Fallback Plan (simplify method) rather than proceeding to full run.
</artifact_plan>



<available_resources>
<software_constraints>
- Python only implementation
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.)
- **HARD LIMIT**: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances.
</software_constraints>

<skills>
Skills are self-contained capabilities with instructions, context, and tools.

- aii-web-tools: Web search (Serper), page/PDF fetch as markdown, regex grep over page/PDF text
- aii-semscholar-bib: Batch-fetch BibTeX from Semantic Scholar
- aii-openrouter-llms: Search and call 300+ LLMs via OpenRouter
- aii-hf-datasets: Search, preview, download HuggingFace datasets
- aii-owid-datasets: Search and load Our World in Data tables
- aii-lean: Compile/verify Lean 4 code, Mathlib search, tactic suggestions
- aii-image-gen: Generate/edit images via Gemini 3 Pro Image (Nano Banana Pro)
- aii-json: Validate JSON against schemas, generate mini/preview variants
- aii-paper-writing: Academic paper structure, bibliography, citations
- aii-paper-to-latex: Assemble LaTeX papers and compile to PDF
- aii-parallel-computing: GPU acceleration, CPU parallelism, async I/O
- aii-python: Python coding standards for experiment scripts
- aii-use-hardware: Detect CPU/RAM/GPU, memory-safe processing
- aii-long-running-tasks: Gradual scaling pattern for long-running tasks
- aii-colab: Google Colab runtime constraints for notebooks
- aii-file-size-limit: Check and split oversized output files
- aii-handbook-multi-llm-agents: Multi-LLM agent orchestration patterns
</skills>
</available_resources>

<available_domain_handbooks>
If your domain has a handbook, read the relevant skill file BEFORE working on that domain.

- **Multi-LLM Agents** — framework choices, implementation patterns, agent orchestration
</available_domain_handbooks>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<repo_upload_exclusions>
Your finished workspace is published to a public GitHub repo. If it will hold files that should NOT be published — content-addressed caches (e.g. a `cache/` directory of thousands of hash-named files), large transient intermediates, model checkpoints, or scratch downloads — list regex patterns for them in the `upload_ignore_regexes` output field. Each pattern is matched against a path RELATIVE to your workspace root in POSIX form (e.g. `(^|/)cache/`, `(^|/)checkpoints/`). They apply on top of the built-in exclusions; leave the field empty if every workspace file should be published. Do NOT use this to hide real deliverables (code, results, datasets the paper relies on) — only genuine cache/scratch bulk.
</repo_upload_exclusions>

IMPORTANT: Your final response should be at most 300 characters long.

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Use aii-json skill's format script with `--input method_out.json` to generate full, mini, and preview versions. If not in your workspace (see <workspace> above), copy them there. Run 'ls -lh' to verify these three files exist (DO NOT read them).
TODO 2. Apply aii-file-size-limit skill's file size check procedure (100MB limit) to method_out.json and full_method_out.json.
TODO 3. Ensure a `pyproject.toml` exists in your workspace with ALL dependencies pinned to the exact versions installed in your .venv (run `.venv/bin/pip freeze` to get them). This is required for reproducibility. The [project] section must include name, version, requires-python, and a dependencies list with pinned versions (e.g. `numpy==2.0.2`, not `numpy>=2.0`).
</todos>

---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "ExperimentExpectedFiles": {
      "description": "All expected output files from experiment artifact.",
      "properties": {
        "script": {
          "description": "Path to method.py script. Example: 'method.py'",
          "title": "Script",
          "type": "string"
        },
        "full_output": {
          "description": "Full method output JSON file. Example: 'full_method_out.json'",
          "title": "Full Output",
          "type": "string"
        },
        "mini_output": {
          "description": "Mini method output JSON file. Example: 'mini_method_out.json'",
          "title": "Mini Output",
          "type": "string"
        },
        "preview_output": {
          "description": "Preview method output JSON file. Example: 'preview_method_out.json'",
          "title": "Preview Output",
          "type": "string"
        }
      },
      "required": [
        "script",
        "full_output",
        "mini_output",
        "preview_output"
      ],
      "title": "ExperimentExpectedFiles",
      "type": "object"
    }
  },
  "description": "Experiment artifact \u2014 structured output + file metadata.\n\nImplements research methodology with baseline comparison.\nProduces method.py and method_out.json files.",
  "properties": {
    "title": {
      "default": "",
      "description": "Descriptive title (roughly 30-90 characters). Must describe content, NOT a status message.",
      "maxLength": 90,
      "minLength": 30,
      "title": "Title",
      "type": "string"
    },
    "layman_summary": {
      "default": "",
      "description": "One-sentence plain-language summary of what this artifact does, accessible to non-experts. Used only in the per-artifact README, not in downstream prompts.",
      "maxLength": 250,
      "minLength": 80,
      "title": "Layman Summary",
      "type": "string"
    },
    "summary": {
      "default": "",
      "description": "Summary for downstream artifacts: what this artifact provides",
      "maxLength": 5000,
      "minLength": 500,
      "title": "Summary",
      "type": "string"
    },
    "out_expected_files": {
      "$ref": "#/$defs/ExperimentExpectedFiles",
      "description": "All output files you created. Must include method.py script plus full/mini/preview method output JSON files."
    },
    "upload_ignore_regexes": {
      "description": "Regex patterns for workspace paths that must NOT be published to the GitHub repo, matched against each file's path relative to this artifact's workspace root (POSIX form, e.g. 'cache/abc.json'). Applied ON TOP OF the deploy step's built-in exclusions. Use this for executor-specific caches, large transient intermediates, or content-addressed blob stores (e.g. a cache/ dir of thousands of hash-named files) that would bloat the repo. Examples: ['(^|/)cache/', '(^|/)\\\\.weight_cache/', '(^|/)checkpoints/']. Leave empty if every workspace file should be published.",
      "items": {
        "type": "string"
      },
      "title": "Upload Ignore Regexes",
      "type": "array"
    }
  },
  "required": [
    "out_expected_files"
  ],
  "title": "ExperimentArtifact",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `./.terminal_claude_agent_struct_out.json`.
````

### [10] SYSTEM-USER prompt · 2026-06-18 19:55:51 UTC

```
<task-notification>
<task-id>bgx3snwih</task-id>
<tool-use-id>toolu_01EiFvwxkmDx3Fn8VdNpTwgm</tool-use-id>
<output-file>/tmp/claude-0/-ai-inventor-aii-data-runs-run-Td31rGbJC-HF-3-invention-loop-iter-1-gen-art-gen-art-experiment-1/b5acfb2b-2b56-48ce-adb6-17f965ce4769/tasks/bgx3snwih.output</output-file>
<status>completed</status>
<summary>Background command "Wait until method_out.json is ready" completed (exit code 0)</summary>
</task-notification>
```
