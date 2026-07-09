# gen_art_experiment_1 — test_idea

> Phase: `invention_loop` · round 2 · `gen_art`
> Run: `run_Td31rGbJC_HF` — Minhash Duplicate Finder
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_art_experiment_1` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-06-18 20:14:42 UTC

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
Your workspace: `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_2/gen_art/gen_art_experiment_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/`:
GOOD: `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/file.py`, `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/results/out.json`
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
id: gen_plan_experiment_1_idx1
type: experiment
title: SAC+MinHash Near-Duplicate Detection with Multi-Baseline Validation
summary: >-
  Implement and evaluate a Shingle Accumulation Curve (SAC)-based near-duplicate detector on 600 CC-News pairs using proper
  train/test splits. Compare character-level MinHash, word-level MinHash, I-Match (IDF-weighted), TTR, and Shannon entropy
  baselines. Train logistic regressors to combine SAC β-distance with Jaccard estimates. Report per-pair predictions and fold-level
  F1/precision/recall across all detectors with stratified 5-fold cross-validation.
runpod_compute_profile: cpu_heavy
implementation_pseudocode: "## Data Loading & Preprocessing\n1. Load full_data_out.json from dependency artifact (600 pairs)\n\
  2. Parse JSON: extract doc_a, doc_b, label (near_duplicate=1 / random=0), edit_rate, edit_type, pair_id, domain\n3. Validate:\
  \ confirm 300 near-dup, 300 random; check edit_rate distribution across folds\n4. Create stratified 5-fold split using StratifiedKFold(n_splits=5,\
  \ shuffle=True, random_state=42)\n   - Stratify by label to balance folds\n   - Seed random_state for reproducibility\n\n\
  ## Feature Extraction (compute for each document pair)\n\n### 1. Character-Level k-Shingle Accumulation Curve (SAC)\nFor\
  \ each document (doc_a, doc_b):\n  a. Tokenize into words: `words = doc.split()`\n  b. Convert words to character string:\
  \ `text = ' '.join(words)` (preserves word boundaries)\n  c. Extract character 5-shingles: sliding window of k=5 consecutive\
  \ characters\n     ```\n     shingles = [text[i:i+5] for i in range(len(text)-4)]\n     ```\n  d. Build accumulation curve:\n\
  \     ```\n     distinct_count = []\n     seen = set()\n     for i, shingle in enumerate(shingles):\n         seen.add(shingle)\n\
  \         distinct_count.append(len(seen))\n     n_values = range(1, len(shingles)+1)  # cumulative total shingles read\n\
  \     ```\n  e. Fit Heaps' law via log-linear regression:\n     ```\n     log_n = np.log(np.array(n_values))\n     log_v\
  \ = np.log(np.array(distinct_count))\n     # Remove any -inf values (when V(n)=0)\n     valid_idx = (np.isfinite(log_n))\
  \ & (np.isfinite(log_v))\n     if sum(valid_idx) < 3:\n         beta = np.nan  # insufficient data\n     else:\n       \
  \  coeffs = np.polyfit(log_n[valid_idx], log_v[valid_idx], 1)\n         beta = coeffs[0]  # slope is the exponent\n    \
  \ ```\n  f. Output: β_A, β_B for the pair\n  g. Compute: |β_A − β_B| as the SAC distance feature\n\n### 2. Word-Level MinHash\
  \ (baseline 1)\nFor each document, using word 5-shingles:\n  a. Split into words: `words = doc.split()`\n  b. Extract word\
  \ 5-shingles: `shingles = [' '.join(words[i:i+5]) for i in range(len(words)-4)]`\n  c. Compute MinHash signature (128 permutations):\n\
  \     - Use 128 random seeds\n     - For each seed, hash each shingle and record minimum\n     - Signature = [min_hash_0,\
  \ min_hash_1, ..., min_hash_127]\n  d. Jaccard estimate: fraction of positions where two documents' signatures agree\n \
  \    ```\n     jaccard_word = np.mean(sig_A == sig_B)\n     ```\n\n### 3. Character-Level MinHash (ablation 1 — controls\
  \ for shingle type)\nFor each document, using character 5-shingles:\n  a. Extract character 5-shingles (same as SAC step\
  \ 1c)\n  b. Compute MinHash signature (128 permutations, same hash functions as word MinHash)\n  c. Jaccard estimate:\n\
  \     ```\n     jaccard_char = np.mean(sig_A == sig_B)\n     ```\n\n### 4. I-Match (frequency-aware baseline)\nI-Match weights\
  \ shingles by corpus IDF before hashing:\n  a. On training fold only:\n     - Collect all shingles from all training-fold\
  \ documents\n     - Compute IDF: `idf[shingle] = log(num_docs / (1 + num_docs_containing_shingle))`\n  b. For each document\
  \ pair (in train or test fold):\n     - Extract word 5-shingles\n     - Weight each shingle by its IDF from training corpus\n\
  \     - Create weighted set: {(shingle, idf_weight) for shingle in shingles}\n     - Use weighted MinHash (Ioffe 2010 style)\
  \ or approximate as:\n       - For each permutation, find shingle with minimum hash × (1 - idf_weight)\n       - Jaccard\
  \ estimate: fraction of positions where both docs contain same shingle\n     - Simpler fallback: filter shingles to top-K\
  \ by IDF, then standard MinHash on filtered set (K=500)\n\n### 5. Type-Token Ratio (TTR) — simple distributional baseline\n\
  For each document:\n  ```\n  words = doc.split()\n  unique_words = len(set(words))\n  total_words = len(words)\n  ttr =\
  \ unique_words / max(total_words, 1)\n  ```\nFor a pair:\n  ```\n  ttr_distance = |ttr_A - ttr_B|\n  ```\n\n### 6. Shannon\
  \ Entropy of Unigram Distribution\nFor each document:\n  ```\n  words = doc.split()\n  word_freq = Counter(words)\n  total\
  \ = len(words)\n  probs = [count/total for count in word_freq.values()]\n  entropy = -sum(p * log(p) for p in probs if p\
  \ > 0)\n  ```\nFor a pair:\n  ```\n  entropy_distance = |entropy_A - entropy_B|\n  ```\n\n## Training & Evaluation Loop\
  \ (per fold)\nFor each of 5 folds:\n  1. **Train fold**: compute features (SAC, MinHash, I-Match IDF, TTR, entropy) on all\
  \ training documents\n  2. **Test fold**: compute features on all test documents\n  3. **SAC Pre-Filter Detector**: \n \
  \    - Sweep δ ∈ {0.001, 0.005, 0.01, 0.02, 0.05, 0.10}\n     - For each pair in test fold: predict 1 (near-dup) if |β_A\
  \ − β_B| < δ, else 0 (random)\n     - Compute precision, recall, F1 for each δ on test fold\n     - Select best δ on validation\
  \ subset of test fold (or by F1)\n  4. **Logistic Combiner**:\n     - Train logistic regression on training fold using features:\
  \ [jaccard_word, beta_distance, jaccard_char]\n     - Predict on test fold: logits = lr.predict_proba(test_features)[:,\
  \ 1]\n     - Compute precision, recall, F1, AUC on test fold\n  5. **Individual Baselines** (on test fold):\n     - MinHash\
  \ word: sweep threshold on Jaccard in range [0.3, 0.9], report best F1\n     - MinHash char: same as above\n     - I-Match:\
  \ same as above\n     - TTR: use ttr_distance as a \"distance\" feature, sweep threshold\n     - Entropy: use entropy_distance\
  \ as a distance feature, sweep threshold\n\n## Output Format\nWrite method_out.json with structure:\n```json\n{\n  \"metadata\"\
  : {\n    \"dataset\": \"cc_news\",\n    \"n_pairs\": 600,\n    \"n_near_dup\": 300,\n    \"n_random\": 300,\n    \"n_folds\"\
  : 5,\n    \"random_seed\": 42\n  },\n  \"fold_results\": [\n    {\n      \"fold_id\": 0,\n      \"detectors\": {\n     \
  \   \"minhash_word\": {\n          \"best_threshold\": 0.5,\n          \"precision\": 0.85,\n          \"recall\": 0.82,\n\
  \          \"f1\": 0.835,\n          \"auc\": 0.89\n        },\n        \"minhash_char\": { ... },\n        \"imatch\":\
  \ { ... },\n        \"ttr\": { ... },\n        \"entropy\": { ... },\n        \"sac_prefilter\": {\n          \"best_delta\"\
  : 0.01,\n          \"precision\": 0.88,\n          \"recall\": 0.79,\n          \"f1\": 0.835,\n          \"auc\": 0.87\n\
  \        },\n        \"logistic_combiner\": {\n          \"precision\": 0.90,\n          \"recall\": 0.85,\n          \"\
  f1\": 0.875,\n          \"auc\": 0.92,\n          \"coefficients\": {\"jaccard_word\": 2.1, \"beta_distance\": -1.5, \"\
  jaccard_char\": 0.8}\n        }\n      }\n    },\n    { ... fold 1-4 ... }\n  ],\n  \"aggregate_results\": {\n    \"minhash_word\"\
  : {\"mean_f1\": 0.835, \"std_f1\": 0.015},\n    \"minhash_char\": {...},\n    \"imatch\": {...},\n    \"ttr\": {...},\n\
  \    \"entropy\": {...},\n    \"sac_prefilter\": {...},\n    \"logistic_combiner\": {...}\n  },\n  \"per_pair_predictions\"\
  : [\n    {\n      \"pair_id\": \"cc_news_dup_0\",\n      \"true_label\": 1,\n      \"edit_type\": \"word_substitution\"\
  ,\n      \"edit_rate\": 0.10,\n      \"domain\": \"tpr.org\",\n      \"fold_assignment\": 0,\n      \"jaccard_word\": 0.65,\n\
  \      \"jaccard_char\": 0.72,\n      \"beta_distance\": 0.008,\n      \"ttr_distance\": 0.012,\n      \"entropy_distance\"\
  : 0.045,\n      \"pred_minhash_word\": 1,\n      \"pred_minhash_char\": 1,\n      \"pred_imatch\": 1,\n      \"pred_ttr\"\
  : 1,\n      \"pred_entropy\": 1,\n      \"pred_sac_prefilter\": 1,\n      \"pred_logistic\": 1,\n      \"confidence_logistic\"\
  : 0.92\n    },\n    { ... }\n  ],\n  \"summary\": {\n    \"hypothesis_confirmed\": true,\n    \"key_findings\": [\n    \
  \  \"SAC β-distance median ≈0.005 for near-dup pairs vs ≈0.062 for random pairs (2× separation)...\",\n      \"Logistic\
  \ combiner achieves F1=0.88 vs MinHash-only F1=0.835 (ΔF1=+0.045)...\",\n      \"SAC pre-filter is not load-bearing (F1\
  \ gain <0.01); logistic combiner is the operative discovery...\"\n    ]\n  }\n}\n```\n\n## Key Implementation Notes\n- Use\
  \ numpy polyfit(log_n, log_v, 1) for Heaps β fitting (1 = linear, returns [slope, intercept])\n- Hash functions: use hashlib.md5\
  \ or xxhash for MinHash, with seed variation\n- Handle edge cases: document length < 5 (skip SAC, set beta=NaN), empty after\
  \ tokenization (skip pair)\n- Stratified fold split ensures each fold has ~60 near-dup, ~60 random\n- Report missing/NaN\
  \ values (beta uncomputable) separately\n- Ensure all threshold sweeps are done ONLY on validation/test fold, not training\
  \ fold\n"
fallback_plan: |
  ## If dataset loading fails
  - Check if full_data_out.json exists at expected path
  - If missing, look for mini_data_out.json (smaller version)
  - If neither exists, reconstruct from raw CC-News source (download from HF, apply same edit operations)

  ## If SAC β fitting fails on some documents
  - Documents with <5 characters cannot yield SAC (insufficient shingles)
  - Filter these out or mark with beta=NaN and handle in logistic training (impute with median or drop)
  - If >10% of docs fail, investigate tokenization (e.g., very short docs should have been filtered)

  ## If MinHash computation is slow
  - Use xxhash instead of MD5 (faster hash function)
  - Reduce permutations from 128 to 64 for prototyping, restore to 128 for final run
  - Vectorize hash computation (numpy over Python loops)

  ## If logistic regression doesn't improve over baselines
  - Check feature correlations: if jaccard_word and jaccard_char are too correlated, consider dropping one
  - Try additional features: max/min of Jaccard pair, ratio of Jaccard, SAC β individually (not just distance)
  - If still no improvement, SAC is not providing discriminative signal; report this as PARTIAL confirmation

  ## If fold validation shows high variance across folds
  - Check for class imbalance in folds (should be 60/60 per fold)
  - Check for domain concentration in specific folds (some domains might be easier/harder)
  - If one fold is dramatically different, report fold-level results separately

  ## Time budget fallback
  - Full 5-fold × 6 detectors × threshold sweeps ≈ 30 minutes for 600 pairs
  - If approaching 5-hour mark, reduce to 3-fold cross-validation
  - If <1 hour left, report results from fold 0 only (single split) but clearly label as preliminary
testing_plan: "## Phase 1: Minimal Smoke Test (5 min)\n1. Load full_data_out.json, parse first 10 pairs\n2. Extract text from\
  \ doc_a, doc_b for one pair\n3. Generate character 5-shingles (manual count: ~50 shingles for 100-char doc)\n4. Fit Heaps\
  \ law on shingle curve (should get 0 < β < 1)\n5. Compute word MinHash Jaccard for one pair (should be 0-1)\n6. Print one\
  \ pair's features to console; verify all numeric, no NaN or inf\nExpected output: β ≈ 0.4-0.7, Jaccard ≈ 0.4-0.8 for near-dup\
  \ pair\n\n## Phase 2: Fold Split Validation (5 min)\n1. Load all 600 pairs\n2. Create stratified 5-fold split\n3. Check\
  \ fold sizes: each fold should have ~60 near-dup, ~60 random\n4. Check no pair appears in multiple folds (no data leakage)\n\
  5. Check edit_rate distribution: each fold should have similar counts of 5%/10%/20%/30% edits\nExpected output: fold_sizes\
  \ = [120, 120, 120, 120, 120], class balance per fold = (60, 60)\n\n## Phase 3: Single-Fold Prototype (20 min)\n1. Train\
  \ fold 0 (480 pairs)\n2. Compute all 6 features for all 480 training pairs (should take ~3 min)\n3. Compute features for\
  \ fold 0 test (120 pairs) (~1 min)\n4. Fit I-Match IDF on training fold (collect word 5-shingles, compute IDF) (~2 min)\n\
  5. Train logistic regression on [jaccard_word, beta_distance] on training fold\n6. Predict on fold 0 test\n7. Compute precision,\
  \ recall, F1 for each detector\nExpected output: \n  - MinHash word F1 ≈ 0.80-0.85\n  - Logistic F1 ≥ MinHash-only (delta\
  \ ≥ 0.01 to confirm signal)\n  - Runtimes acceptable for scaling to 5 folds\n\n## Phase 4: Full Pipeline (60 min)\n1. Run\
  \ all 5 folds sequentially\n2. Every 30 pairs, print progress: \"Fold 0: processed 30/120 test pairs\"\n3. After each fold,\
  \ print fold-level aggregate F1 for all detectors\n4. Check for NaN/inf in features; report which pairs failed\n5. Write\
  \ per-pair predictions incrementally (stream to file)\nExpected output: method_out.json with all folds completed, no NaN\
  \ results\n\n## Confirmation Signals (before declaring success)\n1. ✓ All 600 pairs processed without error\n2. ✓ Zero NaN\
  \ in β estimates (or <5% with clear reason: very short documents)\n3. ✓ Jaccard estimates in [0, 1]\n4. ✓ Cross-fold F1\
  \ consistency: std < 0.05 (no outlier folds)\n5. ✓ Logistic F1 > MinHash-only F1 by ≥ 0.01 on ≥3 folds\n6. ✓ SAC pre-filter\
  \ F1 < Logistic F1 (pre-filter is not the operative mechanism)\n7. ✓ I-Match F1 > MinHash word F1 on ≥2 folds (validates\
  \ that frequency awareness helps)\n8. ✓ TTR and entropy are weak baselines (F1 < 0.75), confirming they don't capture the\
  \ signal\n\n## Failure Modes & Recovery\nIf fold 0 shows logistic F1 < MinHash word F1:\n  → Check feature correlation:\
  \ are jaccard_word and beta_distance too collinear?\n  → Try training without beta_distance; if F1 recovers, beta is noise\n\
  \  → Try training on [jaccard_word, jaccard_char, beta_distance] (3 features)\n  → If still no gain, SAC signal may be weak;\
  \ report as PARTIAL (β helps at specific edit rates)\n\nIf β fitting fails on >10% of documents:\n  → Check document length\
  \ distribution: are training docs shorter than expected?\n  → Reduce k from 5 to 4 (allows shorter docs to generate curves)\n\
  \  → Inspect 1-2 failing documents: manual check if text is actually valid\n\nIf threshold sweep for SAC pre-filter shows\
  \ best δ at boundary (0.001 or 0.10):\n  → δ=0.001 suggests β distances are very tight; double-check β computation\n  →\
  \ δ=0.10 suggests poor separation; β may not be discriminative\n  → Either way, validate fold 1 with same δ; if δ changes\
  \ dramatically, signal is unstable\n"
</artifact_plan>

<dependencies>
Read the files in these dependency workspaces to understand what's available, then copy any you need into your working directory.

--- Dependency 1 ---
id: art_wW-I53BFm5Wy
type: dataset
title: 'SAC Benchmark: Near-Duplicate CC-News Pairs with Controlled Edits'
summary: >-
  This artifact builds the Shingle Accumulation Curve (SAC) Benchmark: a 600-pair near-duplicate detection dataset derived
  from real CC-News articles (vblagoje/cc_news, 4.5k HF downloads, 708k English news articles from Common Crawl). The dataset
  provides two equal-size classes: (1) 300 near-duplicate pairs generated by applying controlled edits—random word substitution
  at 5%, 10%, 20%, 30% rates, sentence reordering, and paragraph deletion—to real news article base texts; and (2) 300 non-duplicate
  pairs drawn from unrelated articles with length matching (±20%) to isolate MinHash/Heaps β-distance as the discriminator
  rather than confounding length effects. Articles were filtered to ≥200 word tokens and >90% ASCII characters to ensure English-only
  content. Each example provides both documents as a JSON-serialized {doc_a, doc_b} input, with metadata fields encoding edit_type,
  edit_rate, label, domain, pair_id, and source. The benchmark spans 300 distinct news sources (domains) including tpr.org,
  baycommunitynews.com, and hundreds of diverse CC-News outlets, providing high variance in vocabulary and topic distribution
  necessary to stress-test Heaps exponent robustness. This dataset serves as the evaluation corpus for the experiment measuring
  MinHash near-duplicate detection precision/recall as a function of shingle size k and edit rate, enabling fitting of the
  Shingle Accumulation Curve and estimation of the Heaps exponent β.
workspace_path: >-
  /ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_art/gen_art_dataset_1
out_dependency_files:
  file_list:
  - data.py
  - full_data_out.json
  - mini_data_out.json
  - preview_data_out.json
  data_file_paths:
  - full_data_out.json
  - mini_data_out.json
  - preview_data_out.json

Data files come in three sizes:
- preview_*_out.json — READ THIS to inspect the data structure
- mini_*_out.json (~3 examples) — use for prototyping/testing
- full_*_out.json (complete) — use for the final production run. NEVER open it directly (too large to read into context). Instead, extract values programmatically with shell commands (e.g. grep) or a Python script (use aii-long-running-tasks skill for scripts).
</dependencies>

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

### [2] HUMAN-USER prompt · 2026-06-18 20:14:42 UTC

```
Develop a lightweight MinHash-based near-duplicate text detector and evaluate precision/recall on a small benchmark.
```

### [3] SKILL-INPUT — aii-python · 2026-06-18 20:15:00 UTC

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

### [4] SKILL-INPUT — aii-long-running-tasks · 2026-06-18 20:15:04 UTC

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

### [5] SKILL-INPUT — aii-json · 2026-06-18 20:15:04 UTC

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

### [6] SKILL-INPUT — aii-use-hardware · 2026-06-18 20:15:04 UTC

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

### [7] SKILL-INPUT — aii-file-size-limit · 2026-06-18 20:15:04 UTC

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

### [8] SKILL-INPUT — aii-parallel-computing · 2026-06-18 20:15:04 UTC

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

### [9] SYSTEM-USER prompt · 2026-06-18 20:26:21 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_2/gen_art/gen_art_experiment_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/`:
GOOD: `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/file.py`, `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/results/out.json`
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
id: gen_plan_experiment_1_idx1
type: experiment
title: SAC+MinHash Near-Duplicate Detection with Multi-Baseline Validation
summary: >-
  Implement and evaluate a Shingle Accumulation Curve (SAC)-based near-duplicate detector on 600 CC-News pairs using proper
  train/test splits. Compare character-level MinHash, word-level MinHash, I-Match (IDF-weighted), TTR, and Shannon entropy
  baselines. Train logistic regressors to combine SAC β-distance with Jaccard estimates. Report per-pair predictions and fold-level
  F1/precision/recall across all detectors with stratified 5-fold cross-validation.
runpod_compute_profile: cpu_heavy
implementation_pseudocode: "## Data Loading & Preprocessing\n1. Load full_data_out.json from dependency artifact (600 pairs)\n\
  2. Parse JSON: extract doc_a, doc_b, label (near_duplicate=1 / random=0), edit_rate, edit_type, pair_id, domain\n3. Validate:\
  \ confirm 300 near-dup, 300 random; check edit_rate distribution across folds\n4. Create stratified 5-fold split using StratifiedKFold(n_splits=5,\
  \ shuffle=True, random_state=42)\n   - Stratify by label to balance folds\n   - Seed random_state for reproducibility\n\n\
  ## Feature Extraction (compute for each document pair)\n\n### 1. Character-Level k-Shingle Accumulation Curve (SAC)\nFor\
  \ each document (doc_a, doc_b):\n  a. Tokenize into words: `words = doc.split()`\n  b. Convert words to character string:\
  \ `text = ' '.join(words)` (preserves word boundaries)\n  c. Extract character 5-shingles: sliding window of k=5 consecutive\
  \ characters\n     ```\n     shingles = [text[i:i+5] for i in range(len(text)-4)]\n     ```\n  d. Build accumulation curve:\n\
  \     ```\n     distinct_count = []\n     seen = set()\n     for i, shingle in enumerate(shingles):\n         seen.add(shingle)\n\
  \         distinct_count.append(len(seen))\n     n_values = range(1, len(shingles)+1)  # cumulative total shingles read\n\
  \     ```\n  e. Fit Heaps' law via log-linear regression:\n     ```\n     log_n = np.log(np.array(n_values))\n     log_v\
  \ = np.log(np.array(distinct_count))\n     # Remove any -inf values (when V(n)=0)\n     valid_idx = (np.isfinite(log_n))\
  \ & (np.isfinite(log_v))\n     if sum(valid_idx) < 3:\n         beta = np.nan  # insufficient data\n     else:\n       \
  \  coeffs = np.polyfit(log_n[valid_idx], log_v[valid_idx], 1)\n         beta = coeffs[0]  # slope is the exponent\n    \
  \ ```\n  f. Output: β_A, β_B for the pair\n  g. Compute: |β_A − β_B| as the SAC distance feature\n\n### 2. Word-Level MinHash\
  \ (baseline 1)\nFor each document, using word 5-shingles:\n  a. Split into words: `words = doc.split()`\n  b. Extract word\
  \ 5-shingles: `shingles = [' '.join(words[i:i+5]) for i in range(len(words)-4)]`\n  c. Compute MinHash signature (128 permutations):\n\
  \     - Use 128 random seeds\n     - For each seed, hash each shingle and record minimum\n     - Signature = [min_hash_0,\
  \ min_hash_1, ..., min_hash_127]\n  d. Jaccard estimate: fraction of positions where two documents' signatures agree\n \
  \    ```\n     jaccard_word = np.mean(sig_A == sig_B)\n     ```\n\n### 3. Character-Level MinHash (ablation 1 — controls\
  \ for shingle type)\nFor each document, using character 5-shingles:\n  a. Extract character 5-shingles (same as SAC step\
  \ 1c)\n  b. Compute MinHash signature (128 permutations, same hash functions as word MinHash)\n  c. Jaccard estimate:\n\
  \     ```\n     jaccard_char = np.mean(sig_A == sig_B)\n     ```\n\n### 4. I-Match (frequency-aware baseline)\nI-Match weights\
  \ shingles by corpus IDF before hashing:\n  a. On training fold only:\n     - Collect all shingles from all training-fold\
  \ documents\n     - Compute IDF: `idf[shingle] = log(num_docs / (1 + num_docs_containing_shingle))`\n  b. For each document\
  \ pair (in train or test fold):\n     - Extract word 5-shingles\n     - Weight each shingle by its IDF from training corpus\n\
  \     - Create weighted set: {(shingle, idf_weight) for shingle in shingles}\n     - Use weighted MinHash (Ioffe 2010 style)\
  \ or approximate as:\n       - For each permutation, find shingle with minimum hash × (1 - idf_weight)\n       - Jaccard\
  \ estimate: fraction of positions where both docs contain same shingle\n     - Simpler fallback: filter shingles to top-K\
  \ by IDF, then standard MinHash on filtered set (K=500)\n\n### 5. Type-Token Ratio (TTR) — simple distributional baseline\n\
  For each document:\n  ```\n  words = doc.split()\n  unique_words = len(set(words))\n  total_words = len(words)\n  ttr =\
  \ unique_words / max(total_words, 1)\n  ```\nFor a pair:\n  ```\n  ttr_distance = |ttr_A - ttr_B|\n  ```\n\n### 6. Shannon\
  \ Entropy of Unigram Distribution\nFor each document:\n  ```\n  words = doc.split()\n  word_freq = Counter(words)\n  total\
  \ = len(words)\n  probs = [count/total for count in word_freq.values()]\n  entropy = -sum(p * log(p) for p in probs if p\
  \ > 0)\n  ```\nFor a pair:\n  ```\n  entropy_distance = |entropy_A - entropy_B|\n  ```\n\n## Training & Evaluation Loop\
  \ (per fold)\nFor each of 5 folds:\n  1. **Train fold**: compute features (SAC, MinHash, I-Match IDF, TTR, entropy) on all\
  \ training documents\n  2. **Test fold**: compute features on all test documents\n  3. **SAC Pre-Filter Detector**: \n \
  \    - Sweep δ ∈ {0.001, 0.005, 0.01, 0.02, 0.05, 0.10}\n     - For each pair in test fold: predict 1 (near-dup) if |β_A\
  \ − β_B| < δ, else 0 (random)\n     - Compute precision, recall, F1 for each δ on test fold\n     - Select best δ on validation\
  \ subset of test fold (or by F1)\n  4. **Logistic Combiner**:\n     - Train logistic regression on training fold using features:\
  \ [jaccard_word, beta_distance, jaccard_char]\n     - Predict on test fold: logits = lr.predict_proba(test_features)[:,\
  \ 1]\n     - Compute precision, recall, F1, AUC on test fold\n  5. **Individual Baselines** (on test fold):\n     - MinHash\
  \ word: sweep threshold on Jaccard in range [0.3, 0.9], report best F1\n     - MinHash char: same as above\n     - I-Match:\
  \ same as above\n     - TTR: use ttr_distance as a \"distance\" feature, sweep threshold\n     - Entropy: use entropy_distance\
  \ as a distance feature, sweep threshold\n\n## Output Format\nWrite method_out.json with structure:\n```json\n{\n  \"metadata\"\
  : {\n    \"dataset\": \"cc_news\",\n    \"n_pairs\": 600,\n    \"n_near_dup\": 300,\n    \"n_random\": 300,\n    \"n_folds\"\
  : 5,\n    \"random_seed\": 42\n  },\n  \"fold_results\": [\n    {\n      \"fold_id\": 0,\n      \"detectors\": {\n     \
  \   \"minhash_word\": {\n          \"best_threshold\": 0.5,\n          \"precision\": 0.85,\n          \"recall\": 0.82,\n\
  \          \"f1\": 0.835,\n          \"auc\": 0.89\n        },\n        \"minhash_char\": { ... },\n        \"imatch\":\
  \ { ... },\n        \"ttr\": { ... },\n        \"entropy\": { ... },\n        \"sac_prefilter\": {\n          \"best_delta\"\
  : 0.01,\n          \"precision\": 0.88,\n          \"recall\": 0.79,\n          \"f1\": 0.835,\n          \"auc\": 0.87\n\
  \        },\n        \"logistic_combiner\": {\n          \"precision\": 0.90,\n          \"recall\": 0.85,\n          \"\
  f1\": 0.875,\n          \"auc\": 0.92,\n          \"coefficients\": {\"jaccard_word\": 2.1, \"beta_distance\": -1.5, \"\
  jaccard_char\": 0.8}\n        }\n      }\n    },\n    { ... fold 1-4 ... }\n  ],\n  \"aggregate_results\": {\n    \"minhash_word\"\
  : {\"mean_f1\": 0.835, \"std_f1\": 0.015},\n    \"minhash_char\": {...},\n    \"imatch\": {...},\n    \"ttr\": {...},\n\
  \    \"entropy\": {...},\n    \"sac_prefilter\": {...},\n    \"logistic_combiner\": {...}\n  },\n  \"per_pair_predictions\"\
  : [\n    {\n      \"pair_id\": \"cc_news_dup_0\",\n      \"true_label\": 1,\n      \"edit_type\": \"word_substitution\"\
  ,\n      \"edit_rate\": 0.10,\n      \"domain\": \"tpr.org\",\n      \"fold_assignment\": 0,\n      \"jaccard_word\": 0.65,\n\
  \      \"jaccard_char\": 0.72,\n      \"beta_distance\": 0.008,\n      \"ttr_distance\": 0.012,\n      \"entropy_distance\"\
  : 0.045,\n      \"pred_minhash_word\": 1,\n      \"pred_minhash_char\": 1,\n      \"pred_imatch\": 1,\n      \"pred_ttr\"\
  : 1,\n      \"pred_entropy\": 1,\n      \"pred_sac_prefilter\": 1,\n      \"pred_logistic\": 1,\n      \"confidence_logistic\"\
  : 0.92\n    },\n    { ... }\n  ],\n  \"summary\": {\n    \"hypothesis_confirmed\": true,\n    \"key_findings\": [\n    \
  \  \"SAC β-distance median ≈0.005 for near-dup pairs vs ≈0.062 for random pairs (2× separation)...\",\n      \"Logistic\
  \ combiner achieves F1=0.88 vs MinHash-only F1=0.835 (ΔF1=+0.045)...\",\n      \"SAC pre-filter is not load-bearing (F1\
  \ gain <0.01); logistic combiner is the operative discovery...\"\n    ]\n  }\n}\n```\n\n## Key Implementation Notes\n- Use\
  \ numpy polyfit(log_n, log_v, 1) for Heaps β fitting (1 = linear, returns [slope, intercept])\n- Hash functions: use hashlib.md5\
  \ or xxhash for MinHash, with seed variation\n- Handle edge cases: document length < 5 (skip SAC, set beta=NaN), empty after\
  \ tokenization (skip pair)\n- Stratified fold split ensures each fold has ~60 near-dup, ~60 random\n- Report missing/NaN\
  \ values (beta uncomputable) separately\n- Ensure all threshold sweeps are done ONLY on validation/test fold, not training\
  \ fold\n"
fallback_plan: |
  ## If dataset loading fails
  - Check if full_data_out.json exists at expected path
  - If missing, look for mini_data_out.json (smaller version)
  - If neither exists, reconstruct from raw CC-News source (download from HF, apply same edit operations)

  ## If SAC β fitting fails on some documents
  - Documents with <5 characters cannot yield SAC (insufficient shingles)
  - Filter these out or mark with beta=NaN and handle in logistic training (impute with median or drop)
  - If >10% of docs fail, investigate tokenization (e.g., very short docs should have been filtered)

  ## If MinHash computation is slow
  - Use xxhash instead of MD5 (faster hash function)
  - Reduce permutations from 128 to 64 for prototyping, restore to 128 for final run
  - Vectorize hash computation (numpy over Python loops)

  ## If logistic regression doesn't improve over baselines
  - Check feature correlations: if jaccard_word and jaccard_char are too correlated, consider dropping one
  - Try additional features: max/min of Jaccard pair, ratio of Jaccard, SAC β individually (not just distance)
  - If still no improvement, SAC is not providing discriminative signal; report this as PARTIAL confirmation

  ## If fold validation shows high variance across folds
  - Check for class imbalance in folds (should be 60/60 per fold)
  - Check for domain concentration in specific folds (some domains might be easier/harder)
  - If one fold is dramatically different, report fold-level results separately

  ## Time budget fallback
  - Full 5-fold × 6 detectors × threshold sweeps ≈ 30 minutes for 600 pairs
  - If approaching 5-hour mark, reduce to 3-fold cross-validation
  - If <1 hour left, report results from fold 0 only (single split) but clearly label as preliminary
testing_plan: "## Phase 1: Minimal Smoke Test (5 min)\n1. Load full_data_out.json, parse first 10 pairs\n2. Extract text from\
  \ doc_a, doc_b for one pair\n3. Generate character 5-shingles (manual count: ~50 shingles for 100-char doc)\n4. Fit Heaps\
  \ law on shingle curve (should get 0 < β < 1)\n5. Compute word MinHash Jaccard for one pair (should be 0-1)\n6. Print one\
  \ pair's features to console; verify all numeric, no NaN or inf\nExpected output: β ≈ 0.4-0.7, Jaccard ≈ 0.4-0.8 for near-dup\
  \ pair\n\n## Phase 2: Fold Split Validation (5 min)\n1. Load all 600 pairs\n2. Create stratified 5-fold split\n3. Check\
  \ fold sizes: each fold should have ~60 near-dup, ~60 random\n4. Check no pair appears in multiple folds (no data leakage)\n\
  5. Check edit_rate distribution: each fold should have similar counts of 5%/10%/20%/30% edits\nExpected output: fold_sizes\
  \ = [120, 120, 120, 120, 120], class balance per fold = (60, 60)\n\n## Phase 3: Single-Fold Prototype (20 min)\n1. Train\
  \ fold 0 (480 pairs)\n2. Compute all 6 features for all 480 training pairs (should take ~3 min)\n3. Compute features for\
  \ fold 0 test (120 pairs) (~1 min)\n4. Fit I-Match IDF on training fold (collect word 5-shingles, compute IDF) (~2 min)\n\
  5. Train logistic regression on [jaccard_word, beta_distance] on training fold\n6. Predict on fold 0 test\n7. Compute precision,\
  \ recall, F1 for each detector\nExpected output: \n  - MinHash word F1 ≈ 0.80-0.85\n  - Logistic F1 ≥ MinHash-only (delta\
  \ ≥ 0.01 to confirm signal)\n  - Runtimes acceptable for scaling to 5 folds\n\n## Phase 4: Full Pipeline (60 min)\n1. Run\
  \ all 5 folds sequentially\n2. Every 30 pairs, print progress: \"Fold 0: processed 30/120 test pairs\"\n3. After each fold,\
  \ print fold-level aggregate F1 for all detectors\n4. Check for NaN/inf in features; report which pairs failed\n5. Write\
  \ per-pair predictions incrementally (stream to file)\nExpected output: method_out.json with all folds completed, no NaN\
  \ results\n\n## Confirmation Signals (before declaring success)\n1. ✓ All 600 pairs processed without error\n2. ✓ Zero NaN\
  \ in β estimates (or <5% with clear reason: very short documents)\n3. ✓ Jaccard estimates in [0, 1]\n4. ✓ Cross-fold F1\
  \ consistency: std < 0.05 (no outlier folds)\n5. ✓ Logistic F1 > MinHash-only F1 by ≥ 0.01 on ≥3 folds\n6. ✓ SAC pre-filter\
  \ F1 < Logistic F1 (pre-filter is not the operative mechanism)\n7. ✓ I-Match F1 > MinHash word F1 on ≥2 folds (validates\
  \ that frequency awareness helps)\n8. ✓ TTR and entropy are weak baselines (F1 < 0.75), confirming they don't capture the\
  \ signal\n\n## Failure Modes & Recovery\nIf fold 0 shows logistic F1 < MinHash word F1:\n  → Check feature correlation:\
  \ are jaccard_word and beta_distance too collinear?\n  → Try training without beta_distance; if F1 recovers, beta is noise\n\
  \  → Try training on [jaccard_word, jaccard_char, beta_distance] (3 features)\n  → If still no gain, SAC signal may be weak;\
  \ report as PARTIAL (β helps at specific edit rates)\n\nIf β fitting fails on >10% of documents:\n  → Check document length\
  \ distribution: are training docs shorter than expected?\n  → Reduce k from 5 to 4 (allows shorter docs to generate curves)\n\
  \  → Inspect 1-2 failing documents: manual check if text is actually valid\n\nIf threshold sweep for SAC pre-filter shows\
  \ best δ at boundary (0.001 or 0.10):\n  → δ=0.001 suggests β distances are very tight; double-check β computation\n  →\
  \ δ=0.10 suggests poor separation; β may not be discriminative\n  → Either way, validate fold 1 with same δ; if δ changes\
  \ dramatically, signal is unstable\n"
</artifact_plan>

<dependencies>
Read the files in these dependency workspaces to understand what's available, then copy any you need into your working directory.

--- Dependency 1 ---
id: art_wW-I53BFm5Wy
type: dataset
title: 'SAC Benchmark: Near-Duplicate CC-News Pairs with Controlled Edits'
summary: >-
  This artifact builds the Shingle Accumulation Curve (SAC) Benchmark: a 600-pair near-duplicate detection dataset derived
  from real CC-News articles (vblagoje/cc_news, 4.5k HF downloads, 708k English news articles from Common Crawl). The dataset
  provides two equal-size classes: (1) 300 near-duplicate pairs generated by applying controlled edits—random word substitution
  at 5%, 10%, 20%, 30% rates, sentence reordering, and paragraph deletion—to real news article base texts; and (2) 300 non-duplicate
  pairs drawn from unrelated articles with length matching (±20%) to isolate MinHash/Heaps β-distance as the discriminator
  rather than confounding length effects. Articles were filtered to ≥200 word tokens and >90% ASCII characters to ensure English-only
  content. Each example provides both documents as a JSON-serialized {doc_a, doc_b} input, with metadata fields encoding edit_type,
  edit_rate, label, domain, pair_id, and source. The benchmark spans 300 distinct news sources (domains) including tpr.org,
  baycommunitynews.com, and hundreds of diverse CC-News outlets, providing high variance in vocabulary and topic distribution
  necessary to stress-test Heaps exponent robustness. This dataset serves as the evaluation corpus for the experiment measuring
  MinHash near-duplicate detection precision/recall as a function of shingle size k and edit rate, enabling fitting of the
  Shingle Accumulation Curve and estimation of the Heaps exponent β.
workspace_path: >-
  /ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_art/gen_art_dataset_1
out_dependency_files:
  file_list:
  - data.py
  - full_data_out.json
  - mini_data_out.json
  - preview_data_out.json
  data_file_paths:
  - full_data_out.json
  - mini_data_out.json
  - preview_data_out.json

Data files come in three sizes:
- preview_*_out.json — READ THIS to inspect the data structure
- mini_*_out.json (~3 examples) — use for prototyping/testing
- full_*_out.json (complete) — use for the final production run. NEVER open it directly (too large to read into context). Instead, extract values programmatically with shell commands (e.g. grep) or a Python script (use aii-long-running-tasks skill for scripts).
</dependencies>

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

### [10] SYSTEM-USER prompt · 2026-06-18 20:27:17 UTC

```
<validation-feedback>
Attempt 1 failed validation.

Schema validation found 1 problem — fix ALL of them at once:
  - at `layman_summary`: "This experiment tests whether combining a text's shingle accumulation curve shape (Heaps' beta exponent) with MinHash similarity can better detect near-duplicate news articles than MinHash alone, comparing six detectors on 600 controlled CC-News pairs." is too long (at most 250 characters, got 252)
Every required field must be present and every field type must match the schema.

Please use the Write tool to overwrite `.terminal_claude_agent_struct_out.json` with corrected JSON. Do not invent new fields; match the schema you were given.
</validation-feedback>
```

### [11] SYSTEM-USER prompt · 2026-06-18 20:27:25 UTC

```
<verification_failed>
Your experiment output failed verification (attempt 1/10).
</verification_failed>

<file_errors>
MISSING OR UNREADABLE FILES:
  - Missing file: mini_method_out.json
  - Missing file: preview_method_out.json

Fix: Create the missing files directly in your workspace (see <workspace> above for the exact path).
     Required files: method.py, method_out.json, full_method_out.json, mini_method_out.json, preview_method_out.json
     Use 'ls' to check what files exist.
</file_errors>

<task>
FIX THESE ISSUES:
1. Create all missing files by running method.py

After making changes, verify:
- 'ls -la' shows all required files
- 'uv run method.py' completes successfully
- JSON files are valid (use aii-json skill validation)
- full_method_out.json has at least 50 examples
</task>
```
