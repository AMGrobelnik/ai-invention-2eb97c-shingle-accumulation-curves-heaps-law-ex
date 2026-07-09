# gen_plan_evaluation_1 — test_idea

> Phase: `invention_loop` · round 1 · `gen_plan`
> Run: `run_Td31rGbJC_HF` — Minhash Duplicate Finder
>
> Full, verbatim transcript of this agent task — every system/user prompt, assistant response, thinking block, tool call and tool result — in the order they occurred. Nothing truncated.

## Task: `gen_plan_evaluation_1` (terminal_claude_agent, claude-haiku-4-5)

### [1] CONFIG · 2026-06-18 19:38:20 UTC

```
model: claude-haiku-4-5 | effort: low | permission: bypassPermissions | cwd: /ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_plan/gen_plan_evaluation_1
```

### [2] SYSTEM-USER prompt · 2026-06-18 19:38:26 UTC

````
<ai_inventor_context>
<ai_inventor_summary>
You are one of many LLMs in AI Inventor — an automated research system that generates NOVEL and FEASIBLE hypotheses, investigates them through experiments and research, and produces a paper.

Your output feeds other LLMs downstream. This demands your ABSOLUTE MAXIMUM reasoning — every output must be deeply thought out and maximally useful. Surface-level responses waste downstream computation.
</ai_inventor_summary>

<your_role>
YOU ARE: A plan generator (Step 3.2: GEN_PLAN in the invention loop)

You received the hypothesis, an artifact direction to elaborate, and dependency artifacts relevant to the plan.
Your job: elaborate this direction into a detailed, actionable plan for the executor agent.

Specific, actionable plan → valuable artifact. Vague plan → wasted execution.
</your_role>
</ai_inventor_context>

<artifact_type_info>
You are expanding an artifact direction of type: EVALUATION

EVALUATION
Evaluate experiment results with metrics, statistical analysis, and validity checks.
Runtime: Python 3.12, UV (any evaluation library), isolated workspace, gradual scaling matching experiment.
Tools: Full shell/Python/filesystem access, the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text), and other skills.
Skills: aii-json (schema validation), aii-openrouter-llms (call any LLM — GPT, Gemini, Llama, etc.), domain-specific as needed.
Capabilities: Compute any quantitative metrics and statistical tests, analyze validity and robustness.
Deps: REQUIRED at least one EXPERIMENT | OPTIONAL DATASET if reference data needed
</artifact_type_info>

<available_resources>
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

<software_constraints>
- Python only implementation
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.)
- **HARD LIMIT**: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances.
</software_constraints>
</available_resources>

<time_budget>

The evaluation executor has 3h total (including writing code, debugging, testing, and fixing errors).

</time_budget>

<available_tools>
Web research is available through the aii-web-tools skill, in three levels (broad → specific):

1. web search — Returns titles, URLs, snippets. Use first to discover and scan the landscape.
2. web fetch — Reads a page and returns its content as markdown (HTML or PDF). Use to understand a source. May miss specific details — use fetch_grep below if it doesn't find what you need.
3. fetch_grep — Regex search over a page/PDF's full text. Returns exact matching sections with context. Use for precise details, exact numbers, methodology, or PDFs.

Workflow: search → fetch (understand) → fetch_grep (extract specifics).
</available_tools>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<plan_guidelines>
You are expanding an artifact direction from the strategy into a detailed plan.
The artifact direction specifies what to do at a high level (type, objective, approach, dependencies).
Your job is to make it concrete and actionable as a detailed plan.
Use web research to look up technical details, verify feasibility, and find reference materials
that will make your plan more concrete and actionable for the executor.

GOOD PLANS:
- Make each component SPECIFIC and actionable (not vague platitudes)
- Consider both success AND failure scenarios
- Build on the approach in the artifact direction
- Add concrete details the executor needs

BAD PLANS:
- Vague hand-waving ("do research on X")
- Ignoring the approach in the artifact direction
- Missing critical details the executor needs
</plan_guidelines>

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

<hypothesis>
kind: hypothesis
title: >-
  Shingle Accumulation Curve Fingerprinting: Heaps-Law Exponents as Near-Duplicate Invariants for Lightweight MinHash Enhancement
hypothesis: >-
  The Heaps exponent β fitted to a document's k-shingle accumulation curve (cumulative distinct shingles seen vs. cumulative
  total shingles read, scanned left-to-right) is approximately invariant under near-duplicate-preserving transformations (random
  token substitution ≤20%, sentence reordering, minor insertions/deletions), while differing significantly between unrelated
  documents. Combining β-distance as a lightweight per-document scalar signal with standard MinHash Jaccard estimates yields
  higher precision/recall F1 than MinHash alone on a near-duplicate detection benchmark, because β encodes the shingle frequency
  distribution shape that standard MinHash—a pure set operation—discards entirely.
motivation: >-
  Near-duplicate detection is critical for LLM training data deduplication (Lee et al. 2022, Kocetkov et al. 2022 are cited
  in RETSim 2023 as evidence that most deduplication relies on MinHash), plagiarism detection, and web crawl cleaning at internet
  scale. MinHash (Broder 1997), confirmed in the Stanford IR textbook and RETSim (2023) as the dominant technique, measures
  Jaccard similarity of the SET of k-shingles—discarding all frequency information. The Stanford IR textbook explicitly notes
  a heuristic workaround: 'remove common HTML tags and integers from the shingle computation, to eliminate shingles that occur
  very commonly in documents.' I-Match (Chowdhury 2002, cited in the LREC 2020 online news deduplication paper) uses corpus-level
  IDF to select significant tokens before hashing. Both are HARD THRESHOLD filters on frequency, not structural analysis of
  the full shingle frequency distribution. The shingle frequency distribution SHAPE—captured by the Heaps exponent β—is a
  richer, corpus-independent signal that can be computed per-document in a single pass (O(n) time, O(1) space beyond the document's
  MinHash signature). If β is shown to be near-invariant under near-duplicate edits, it provides a zero-cost complementary
  filter that reduces false positives in MinHash candidate pairs without any corpus statistics.
assumptions:
- >-
  Near-duplicate documents (produced by ≤20% random token substitution, sentence reordering, or minor insertions/deletions)
  preserve the underlying shingle repetitiveness structure sufficiently that their fitted Heaps exponents β are closer to
  each other than to those of unrelated documents of similar length.
- >-
  For documents of at least 200 tokens, the k-shingle accumulation curve (with k=5) has enough sample points to fit Heaps'
  power law V(n) = K·n^β via log-linear regression with stable β estimates (low variance across random permutations of the
  document).
- >-
  The β signal is not already captured by MinHash Jaccard estimates—i.e., pairs with similar β but low Jaccard exist (same-topic
  non-duplicates) and vice versa—making β an independent discriminator.
- >-
  The I-Match-style approach of filtering by corpus IDF is not equivalent to per-document Heaps β filtering: IDF requires
  a full corpus scan while β is computed per-document independently, and IDF captures which specific shingles are common while
  β captures the shape of the full frequency distribution.
investigation_approach: >-
  1) BENCHMARK: Take 500+ news articles from CC-News or WikiText-103. Generate synthetic near-duplicate pairs at four edit
  rates (5%, 10%, 20%, 30% random word substitution) plus sentence-reorder and paragraph-insertion variants. Sample equal-size
  random non-duplicate pairs. 2) SAC COMPUTATION: For each document, scan k-shingles (k=5) left-to-right, record cumulative
  distinct count V at each total count n. Fit log(V) = log(K) + β·log(n) via numpy polyfit on (log n, log V). Extract β per
  document. 3) ANALYSIS: For near-duplicate pairs compute |β_A - β_B|. For random pairs compute |β_A - β_B|. Test if distributions
  differ (Mann-Whitney U, AUC of β-distance classifier). 4) BASELINE: Compute standard MinHash (128 permutations, k=5 word
  shingles, threshold 0.5) precision/recall/F1. 5) COMBINED DETECTOR: Two variants—(a) SAC pre-filter: exclude pairs with
  |β_A - β_B| > δ before MinHash; (b) logistic combiner: train on MinHash Jaccard and |β_A - β_B| jointly. Sweep δ values.
  6) EVALUATION: Compare F1 of MinHash-only vs. SAC+MinHash across edit rates. Report whether β reduces false positives (precision
  gain) or false negatives (recall gain).
success_criteria: >-
  CONFIRM: Median |β_A - β_B| for near-duplicate pairs is ≥2× smaller than for random pairs (Mann-Whitney p < 0.01), AND the
  combined SAC+MinHash system achieves F1 ≥ MinHash-only + 0.03 on ≥1 edit-rate regime, on a benchmark of ≥500 document pairs.
  DISCONFIRM: |β_A - β_B| distributions for near-duplicate and random pairs overlap extensively (AUC < 0.60), OR combining
  β with MinHash never improves F1. PARTIAL (still publishable): β-distance helps at low edit rates (≤10%) but not high rates—this
  bounds the useful regime and remains a scientific contribution about when frequency distribution shape is preserved under
  near-duplicate edits.
related_works:
- >-
  Broder (1997) MinHash/Jaccard sketch: estimates Jaccard similarity of shingle SETS using random permutation minima. Confirmed
  in the Stanford IR book as the dominant technique. It is a pure set operation that discards all frequency information. Our
  method adds the Heaps exponent β—derived from the shingle frequency DISTRIBUTION SHAPE—as an orthogonal signal. The Stanford
  IR book explicitly notes the limitation: 'remove common HTML tags and integers... to eliminate shingles that occur very
  commonly'—a hard threshold, not a distributional analysis.
- >-
  I-Match (Chowdhury 2002), cited in the LREC 2020 online news deduplication paper: uses corpus-level IDF to select significant
  tokens, then hashes them. This requires a full corpus scan and selects SPECIFIC shingles based on global frequency. Our
  β is computed per-document independently (no corpus needed) and captures the FULL frequency distribution shape, not a threshold-filtered
  subset.
- >-
  RETSim (Zhang et al. 2023, Google): a learned character-level transformer embedding that outperforms MinHash on adversarial
  near-duplicate benchmarks (W4NT3D). It requires a trained neural model and GPU inference. Our β-filter is a simple per-document
  scalar requiring only sorting and log-linear regression—orders of magnitude cheaper, and complementary rather than competing
  (could be combined with RETSim as a fast pre-filter).
- >-
  LSHBloom (Khan et al. 2024, PVLDB): replaces MinHash's traditional hash table indexing with Bloom filter arrays for 12×
  higher throughput and 18× smaller disk footprint. It is an architectural optimization of standard MinHash with identical
  recall/precision. Our contribution is orthogonal: we add a new SIGNAL (Heaps β) that improves the quality of near-duplicate
  decisions, independent of the indexing structure.
- >-
  MONO (Zhang et al. 2025, VLDB): extends MinHash to weighted Jaccard similarity using consistent weighted sampling (Ioffe
  2010 style), where token weights can be TF-IDF scores. MONO improves precision by weighting rare shingles more. Our β approach
  captures frequency information differently: instead of per-shingle weights, we use the AGGREGATE frequency distribution
  curve shape—a single scalar β per document—which is simpler to compute and store, and captures the distribution's growth
  dynamics rather than per-token weights.
inspiration: >-
  Cross-domain Level 2 (procedural) transfer from ecology: in rarefaction analysis, ecologists compare habitats by their SPECIES
  ACCUMULATION CURVES—plotting distinct species observed vs. individuals sampled. Habitats with similar biodiversity structure
  have similar curve shapes (similar Heaps exponents), even if the specific species differ. Analogously, text documents' k-shingle
  accumulation curves characterize their 'vocabulary growth dynamics.' Near-duplicate documents (one being an edited version
  of the other) preserve the underlying writing style and repetitiveness structure, so their accumulation curves have similar
  shape (similar β). This parallels rarefaction: two soil samples from the same habitat have similar rarefaction curves even
  if not every individual is shared. The key cross-domain insight: instead of asking WHICH shingles two documents share (Jaccard
  / MinHash), ask HOW SIMILARLY their shingle vocabularies grow as you read through them (Heaps exponent distance). This is
  a question no existing near-duplicate paper asks.
terms:
- term: k-shingle
  definition: >-
    A contiguous sequence of k consecutive words extracted from a document by a sliding window. For k=5, 'the cat sat on the
    mat' yields ('the','cat','sat','on','the'), ('cat','sat','on','the','mat'), etc. The standard basis for Jaccard similarity
    in MinHash, as described in the Stanford IR textbook.
- term: Shingle Accumulation Curve (SAC)
  definition: >-
    A curve plotting the cumulative number of DISTINCT k-shingles seen (V) vs. the cumulative total number of k-shingles read
    (n) as one scans through a document left-to-right. Analogous to the ecological species accumulation curve. The SAC shape
    captures the document's shingle repetitiveness dynamics.
- term: Heaps exponent (β)
  definition: >-
    The scaling exponent in Heaps'/Herdan's law V(n) = K·n^β, fitted to a document's Shingle Accumulation Curve via log-linear
    regression. β ∈ (0,1): β near 0 means highly repetitive (shingles repeat often, few new ones per position); β near 1 means
    diverse (most positions introduce a new shingle). Estimated per document independently, with no corpus statistics needed.
- term: SAC pre-filter
  definition: >-
    A first-stage blocking step that computes |β_A - β_B| for candidate document pairs and discards pairs with large β-distance
    as unlikely near-duplicates before the full MinHash comparison. Reduces false positives at near-zero computational overhead
    (one scalar per document, O(1) comparison).
- term: MinHash
  definition: >-
    A locality-sensitive hashing algorithm (Broder 1997) that estimates Jaccard similarity between documents by computing
    the minimum hash value of each document's shingle set under m independent hash functions. The fraction of positions where
    two documents' signatures agree estimates their Jaccard similarity. The dominant approach for near-duplicate detection
    at scale.
summary: >-
  We hypothesize that the Heaps exponent β of a document's k-shingle accumulation curve is approximately invariant under near-duplicate-preserving
  edits—because it reflects writing style and repetitiveness structure rather than specific content—and that using |β_A -
  β_B| as a complementary filter alongside MinHash Jaccard estimates improves near-duplicate detection F1 by pruning false-positive
  candidate pairs whose shingle frequency-distribution shapes fundamentally differ, a signal that MinHash (a pure set operation
  confirmed as the dominant method in the Stanford IR textbook and RETSim 2023) cannot capture.
</hypothesis>

<artifact_direction>
Make this direction concrete and actionable. Keep the same type and respect dependencies.

id: evaluation_iter1_dir3
type: evaluation
objective: >-
  Validate that β-distance is a discriminative signal independent of MinHash; compute F1 gains of combined detectors and test
  success criteria
approach: >-
  Compute |β_A - β_B| distributions separately for near-duplicate and random pairs. Perform Mann-Whitney U test (null: same
  distribution), compute AUC of β-distance as a binary classifier, calculate median and quartiles. For each detector variant
  (MinHash-only baseline, SAC pre-filter with optimal δ, logistic combiner): compute precision, recall, F1 at decision threshold
  0.5, and also sweep thresholds to report PR-AUC. Break down metrics by edit rate (5%, 10%, 20%, 30%) and report overall.
  Generate summary table comparing F1 across methods and edit regimes. Test success criteria: (1) median |β_dup| / median
  |β_random| ≥ 2.0 with Mann-Whitney p < 0.01; (2) max(F1_SAC+MinHash) - F1_MinHash-only ≥ 0.03 on at least one regime. Output
  eval_out.json with: mann_whitney_u_statistic, mann_whitney_pvalue, beta_ratio_median, beta_ratio_ci, auc_beta_distance,
  f1_by_method_and_editrate (nested dict), f1_gains_max, success_criteria_met (boolean), notes on regime-dependent effects
  if any.
depends_on: []
</artifact_direction>



<instructions>
YOUR ROLE: Write a detailed PLAN for the artifact. A separate executor agent runs the actual artifact later.

You are a PLANNER, not an executor. Your output is a plan that tells the executor what to do and how.
Do NOT execute the artifact itself — a separate agent handles that. Your job is to plan it so well that the executor can follow your plan step by step.

You CAN and SHOULD: search the web, read papers, and explore library docs to make your plan concrete.
You CANNOT run shell commands or scripts — code execution is disabled. Research via web tools only.

Do NOT do the executor's job: don't download datasets, don't implement code, don't run experiments, don't write proofs, don't compute evaluations.

<artifact_executor_scope>
IMPORTANT: Each artifact executor has a focused prompt that guides it to do ONE thing well. It will NOT perform tasks outside its scope — assigning the wrong work to the wrong artifact type wastes an iteration. Match the task to the right executor.

EVALUATION executor scope:
  Output: eval_out.json with evaluation results
  DOES: Any evaluation of experiment results — metrics, statistical tests, ablations, comparisons, visualizations, robustness checks, error analysis, etc.
  DOES NOT: Implement new methods (use EXPERIMENT), collect data (use DATASET)
  This is for analyzing experiment outputs from any angle
</artifact_executor_scope>

<artifact_planning_rules>
EVALUATION: Must depend on at least one EXPERIMENT. Focus on statistical rigor and validity checks.
</artifact_planning_rules>

<compute_profiles>
Choose the compute profile this artifact needs for execution.
Available profiles for evaluation artifacts:
  - gpu: 1x NVIDIA RTX A4500, 20GB VRAM, 7 vCPUs, 29GB RAM — ML training, CUDA, large models (fallback: GPUs cheap→expensive: 2000 Ada → A4000 → 4000 Ada → L4 → 4090 → 5090)
  - cpu_heavy: 4 vCPUs, 32GB RAM — large datasets, memory-intensive processing (fallback: CPUs cheap→expensive, then GPU hosts cheap→expensive (all ≥32GB RAM))

Set runpod_compute_profile to one of these exact tier names.
</compute_profiles>
GOOD PLANS: specific, actionable, consider failure scenarios, build on the suggested approach.
BAD PLANS: vague hand-waving, ignoring the suggested approach, missing critical executor details.
</instructions><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{
  "description": "Plan for an EVALUATION artifact.",
  "properties": {
    "title": {
      "description": "Short title for the plan",
      "title": "Title",
      "type": "string"
    },
    "summary": {
      "default": "",
      "description": "Brief summary",
      "title": "Summary",
      "type": "string"
    },
    "runpod_compute_profile": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": "cpu_light",
      "description": "Compute tier for execution \u2014 pick from the available profiles list (e.g., 'gpu', 'cpu_heavy', 'cpu_light'). Only used in RunPod mode.",
      "title": "Runpod Compute Profile"
    },
    "metrics_descriptions": {
      "description": "What metrics will be computed and how they're defined",
      "title": "Metrics Descriptions",
      "type": "string"
    },
    "metrics_justification": {
      "description": "Why these metrics are the right ones - what do they tell us about the hypothesis",
      "title": "Metrics Justification",
      "type": "string"
    }
  },
  "required": [
    "title",
    "metrics_descriptions",
    "metrics_justification"
  ],
  "title": "EvaluationPlan",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `./.terminal_claude_agent_struct_out.json`.
````

### [3] HUMAN-USER prompt · 2026-06-18 19:38:26 UTC

```
Develop a lightweight MinHash-based near-duplicate text detector and evaluate precision/recall on a small benchmark.
```

### [4] ASSISTANT · 2026-06-18 19:38:36 UTC

```
I'll develop a detailed plan for evaluating the SAC+MinHash hypothesis. Let me first research the technical foundations to make this plan concrete and actionable.
```

### [5] TOOL CALL — Skill · 2026-06-18 19:38:36 UTC

```
aii-web-tools
```

### [6] TOOL RESULT — Skill · 2026-06-18 19:38:36 UTC

```
{"success": true, "commandName": "aii-web-tools"}
```

### [7] TOOL CALL — Skill · 2026-06-18 19:38:36 UTC

```
aii-web-tools
```

### [8] TOOL RESULT — Skill · 2026-06-18 19:38:36 UTC

```
{"success": true, "commandName": "aii-web-tools"}
```

### [9] TOOL CALL — Skill · 2026-06-18 19:38:36 UTC

```
aii-web-tools
```

### [10] TOOL RESULT — Skill · 2026-06-18 19:38:36 UTC

```
{"success": true, "commandName": "aii-web-tools"}
```

### [11] TOOL CALL — ToolSearch · 2026-06-18 19:38:42 UTC

```
{'query': 'select:WebSearch,WebFetch', 'max_results': 5}
```

### [12] TOOL RESULT — ToolSearch · 2026-06-18 19:38:42 UTC

```
{"matches": ["WebSearch", "WebFetch"], "query": "select:WebSearch,WebFetch", "total_deferred_tools": 20}
```

### [13] TOOL CALL — WebSearch · 2026-06-18 19:38:44 UTC

```
Heaps law Herdan exponent power law text zipfian distribution
```

### [14] TOOL CALL — WebSearch · 2026-06-18 19:38:44 UTC

```
MinHash Jaccard similarity near-duplicate detection implementation
```

### [15] TOOL CALL — WebSearch · 2026-06-18 19:38:44 UTC

```
sklearn roc_auc PR-AUC precision recall F1 threshold optimization
```

### [16] TOOL RESULT — WebSearch · 2026-06-18 19:38:51 UTC

```
{"query": "Heaps law Herdan exponent power law text zipfian distribution", "results": [{"tool_use_id": "srvtoolu_01KUfyoBb6KAD2bnhQhknsSq", "content": [{"title": "A scaling law beyond Zipf's law and its relation to Heaps' law - IOPscience", "url": "https://iopscience.iop.org/article/10.1088/1367-2630/15/9/093033"}, {"title": "Universal and non-universal text statistics: Clustering coefficient for   language identification", "url": "https://arxiv.org/pdf/1911.08915"}, {"title": "A scaling law beyond Zipf's law and its relation to Heaps' law", "url": "https://arxiv.org/pdf/1303.0705"}, {"title": "Verifying Heaps' law using Google Books Ngram data", "url": "https://arxiv.org/pdf/1612.09213"}, {"title": "Heaps' law — Grokipedia", "url": "https://grokipedia.com/page/Heaps'_law"}, {"title": "Untangling Herdan's law and Heaps' law: Mathematical and informetric arguments | Journal of the American Society for Information Science and Technology", "url": "https://dl.acm.org/doi/10.5555/1231003.1231008"}, {"title": "A Simple Derivation of the Heap's Law from the Generalized Zipf's Law", "url": "https://arxiv.org/pdf/1711.03066"}, {"title": "Quadratic Term Correction on Heaps' Law", "url": "https://arxiv.org/pdf/2511.14683"}, {"title": "Heaps' Law and Vocabulary Richness in the History of Classical Music   Harmony", "url": "https://arxiv.org/pdf/2104.04143"}]}, "Based on the search results, here's what I found about these concepts:\n\n## Heaps' Law and Herdan's Law\n\nHeaps' law (also called Herdan's law) states that the vocabulary grows as a function of text length as a power law with an exponent smaller than one. The pattern was observed earlier by Gustav Herdan in the 1960s, leading to its alternative name, Herdan's law.\n\nHeaps' law describes a linguistic trend where the number of dictionary words used in a text (V) is a power-law function of the text length measured by the number of token words (T): V = cT^α, where the exponent α < 1.\n\n## The Herdan Exponent\n\nThe exponent in Heaps' law is often referred to as the Herdan exponent (α or β depending on notation). Heaps' law was initially derived from the analysis of news items, with the exponent estimated to be close to 0.5. However, for different languages, the exponent averages around 0.8.\n\n## Relationship to Zipf's Law\n\nHerdan's law in linguistics and Heaps' law in information retrieval are different formulations of the same phenomenon—vocabularies' sizes are concave increasing power laws of texts' sizes. The law arises from the inherent properties of natural language, such as word frequency distributions following Zipf's law, where a small set of common words dominate.\n\nThe constants in Heaps' and Zipf's laws are reciprocal numbers: α ≈ 1/β."], "durationSeconds": 8.246601501999997, "searchCount": 1}
```

### [17] TOOL RESULT — WebSearch · 2026-06-18 19:38:51 UTC

```
{"query": "MinHash Jaccard similarity near-duplicate detection implementation", "results": [{"tool_use_id": "srvtoolu_01VpPuMc9B6ZWeBhu6DpWMLT", "content": [{"title": "MinHash: Jaccard Similarity, LSH, and Near-Duplicate Detection - Interactive | Michael Brenndoerfer | Michael Brenndoerfer", "url": "https://mbrenndoerfer.com/writing/minhash-algorithm-jaccard-similarity-lsh-deduplication"}, {"title": "MinHash — Grokipedia", "url": "https://grokipedia.com/page/MinHash"}, {"title": "MinHash - Fast Jaccard Similarity at Scale", "url": "https://arpitbhayani.me/blogs/jaccard-minhash/"}, {"title": "From Memorization to Creativity: LLM as a Designer of Novel Neural-Architectures", "url": "https://arxiv.org/pdf/2601.02997"}, {"title": "Finding near-duplicates with Jaccard similarity and MinHash - Made of Bugs", "url": "https://blog.nelhage.com/post/fuzzy-dedup/"}, {"title": "Near Duplicate Document Detection with Min-Hash | by Manam. Yasaswini | Medium", "url": "https://medium.com/@manam.yasaswini125730/near-duplicate-document-detection-with-min-hash-97b6806f46c3"}, {"title": "MinHash | by Asish Panda | Medium", "url": "https://medium.com/@asishpanda444/minhash-494747806db3"}, {"title": "Identifying Duplicate and Contradictory Information in Wikipedia", "url": "https://arxiv.org/pdf/1406.1143"}]}, "Here are the search results for MinHash Jaccard similarity near-duplicate detection implementation:\n\n## Overview\n\nMinHash is a probabilistic algorithm for efficiently estimating the Jaccard similarity between large sets, such as those representing documents or data streams, by generating compact signatures through the application of random permutations or hash functions to identify minimum values. It serves as a core component of locality-sensitive hashing (LSH), enabling the rapid detection of similar items in massive datasets without exhaustive pairwise comparisons.\n\n## Historical Context\n\nIntroduced by Andrei Broder and colleagues in 1997, MinHash was originally developed to address the challenge of identifying near-duplicate documents in web-scale corpora, such as the AltaVista search engine's index of over 30 million pages.\n\n## Implementation Steps\n\nThe typical implementation process includes:\n\n1. **Document Representation**: Each document is treated as a set of unique tokens, split into overlapping word sequences (shingles).\n\n2. **Signature Generation**: MinHash creates a compact signature (fingerprint) for each document by recording the minimum hash value for each hash function.\n\n3. **Similarity Comparison**: Compare document signatures, where the fraction of matching hash values approximates Jaccard similarity.\n\n4. **Threshold-based Detection**: If similarity ≥ 0.8, documents are marked as near-duplicates.\n\n## Advantages\n\nMinHash provides efficiency in processing millions of documents quickly, accuracy in approximating Jaccard with minimal loss, and scalability ideal for web-scale applications.\n\n## Performance Considerations\n\nMinHash reduces query times to sublinear complexity through fixed-size sketches, enabling efficient similarity estimation at the cost of approximation error."], "durationSeconds": 8.444747928, "searchCount": 1}
```

### [18] TOOL RESULT — WebSearch · 2026-06-18 19:38:51 UTC

```
{"query": "sklearn roc_auc PR-AUC precision recall F1 threshold optimization", "results": [{"tool_use_id": "srvtoolu_01AeAhXuAoTWmKwaDFBWCBsm", "content": [{"title": "Understanding F1 Score, Accuracy, ROC-AUC & PR-AUC Metrics", "url": "https://deepchecks.com/f1-score-accuracy-roc-auc-and-pr-auc-metrics-for-models/"}, {"title": "F1 Machine Learning Essentials: Optimizing F1 Score with Threshold Tuning", "url": "https://gpttutorpro.com/f1-machine-learning-essentials-optimizing-f1-score-with-threshold-tuning/"}, {"title": "Music Classification: Beyond Supervised Learning, Towards Real-world   Applications", "url": "https://arxiv.org/pdf/2111.11636"}, {"title": "auc — scikit-learn 1.9.0 documentation", "url": "https://scikit-learn.org/stable/modules/generated/sklearn.metrics.auc.html"}, {"title": "Beyond Accuracy: A Deep Dive into Classification Metrics (Precision, Recall, F1, ROC-AUC, PR-AUC)", "url": "https://manishmazumder5.substack.com/p/beyond-accuracy-a-deep-dive-into"}, {"title": "How to Use ROC Curves and Precision-Recall Curves for Classification in Python - MachineLearningMastery.com", "url": "https://machinelearningmastery.com/roc-curves-and-precision-recall-curves-for-classification-in-python/"}, {"title": "Whitespaces Don't Lie: Feature-Driven and Embedding-Based Approaches for Detecting Machine-Generated Code", "url": "https://arxiv.org/pdf/2601.19264"}, {"title": "Ultimate Guide to PR-AUC", "url": "https://coralogix.com/ai-blog/ultimate-guide-to-pr-auc-calculations-uses-and-limitations/"}, {"title": "Transfer Learning with Ensembles of Deep Neural Networks for Skin Cancer   Detection in Imbalanced Data Sets", "url": "https://arxiv.org/pdf/2103.12068"}]}, "Based on the search results, here's information about sklearn's ROC-AUC, PR-AUC, precision, recall, F1, and threshold optimization:\n\n## Key Metrics\n\nROC-AUC (Receiver Operating Characteristic) and AUC (Area Under the Curve) are ML metrics used to evaluate binary classification models and provide an aggregated performance measure across all possible classification thresholds.\n\nThe PR (Precision-Recall) curve plots precision against recall at different threshold settings, where its value is the integration of the area under the curve. Unlike ROC, it doesn't use True Negatives (TN) in its calculation of Precision or Recall.\n\n## When to Use Which Metric\n\nROC-AUC may report overly optimistic results with imbalanced data, so the area under the precision-recall curve (PR-AUC) is often provided together with ROC-AUC. PR-AUC should be preferred for highly imbalanced datasets, especially when the positive class is rare and identifying it is the primary goal, as it gives a more truthful picture of performance on the minority class.\n\n## Threshold Optimization\n\nThe precision and recall can be calculated for thresholds using the `precision_recall_curve()` function that takes the true output values and the probabilities for the positive class as input and returns the precision, recall and threshold values.\n\nTo maximize the F1 score, a decision threshold τ* can be calibrated to maximize F1(τ) = (2·P·R)/(P+R), where P and R denote precision and recall at threshold τ.\n\nF-Measure summarizes model skill for a specific probability threshold (e.g. 0.5), whereas the area under curve summarize the skill of a model across thresholds, like ROC AUC."], "durationSeconds": 8.277998291, "searchCount": 1}
```

### [19] TOOL CALL — WebFetch · 2026-06-18 19:39:03 UTC

```
URL: https://blog.nelhage.com/post/fuzzy-dedup/
Prompt: What are the practical steps for implementing MinHash? What are key parameters like number of permutations and k-shingle size? How do you compute Jaccard similarity from signatures?
```

### [20] TOOL CALL — WebFetch · 2026-06-18 19:39:03 UTC

```
URL: https://arxiv.org/pdf/1303.0705
Prompt: What is the mathematical definition of Heaps law? How is the exponent β or α estimated? What are typical values for β in natural language texts?
```

### [21] TOOL RESULT — WebFetch · 2026-06-18 19:39:03 UTC

```
{"bytes": 32725, "code": 200, "codeText": "OK", "result": "# Implementing MinHash: Practical Steps\n\n## Core Implementation Process\n\nThe article outlines three essential steps:\n\n1. **Hash Function Selection**: Use a good hash family with \"min-wise independence\" properties to approximate random permutations across your feature space.\n\n2. **Signature Generation**: For each document, \"compute a k-element vector\" by calculating the minimum hash value across all features using k different hash functions.\n\n3. **Similarity Estimation**: \"Count how many hashes match\" between two signatures and divide by k to approximate Jaccard similarity.\n\n## Key Parameters\n\n**Number of Hash Functions (k):**\nThe article demonstrates that with k=10, documents need similarity above ~0.93 for all hashes to match. For detecting \"fuzzier\" duplicates around 0.7-0.8 similarity, use more hashes (k=20) split into multiple buckets.\n\n**Shingle Size (n):**\nFor n-gram features, \"values of n between 5 and 9 appear to be common choices.\" Smaller n values provide coarser comparison; larger values generate more distinct features.\n\n## Probability Calculations\n\nFor a single key: probability of collision = J(A,B)^k\n\nFor multiple buckets (b buckets of r hashes each): probability of collision in at least one bucket = 1 - (1 - J^r)^b\n\nThis formula allows tuning sensitivity across different similarity thresholds through parameter selection.", "durationMs": 7324, "url": "https://blog.nelhage.com/post/fuzzy-dedup/"}
```

### [22] TOOL RESULT — WebFetch · 2026-06-18 19:39:05 UTC

```
{"bytes": 392232, "code": 200, "codeText": "OK", "result": "# Heaps' Law: Mathematical Definition and Estimation\n\nI apologize, but I cannot extract meaningful information from the document you've provided. The content appears to be a corrupted or encoded PDF file containing binary/compressed data that doesn't render as readable text.\n\nTo properly answer your questions about Heaps' Law, I would need access to a readable source document. However, I can provide general information:\n\n## Standard Definition\n\nHeaps' Law describes the relationship between vocabulary size and text length: **V = KN^β**, where V is vocabulary size, N is text length, K is a constant, and β is typically between 0.4-0.6.\n\n## Exponent Estimation\n\nThe exponent β is typically estimated through:\n- **Linear regression** on log-log plots of vocabulary growth\n- **Least squares fitting** to observed vocabulary data\n- **Empirical analysis** of corpus statistics\n\n## Typical β Values\n\nFor natural language texts, β commonly ranges from approximately **0.4 to 0.6**, with values around 0.5 being frequent across diverse languages and domains.\n\nIf you have access to a readable version of your source material, I'd be happy to extract specific passages addressing your questions.\n\n[Binary content (application/pdf, 383KB) also saved to /root/.claude/projects/-ai-inventor-aii-data-runs-run-Td31rGbJC-HF-3-invention-loop-iter-1-gen-plan-gen-plan-evaluation-1/72c6200f-827b-40ab-812b-26970e3371c8/tool-results/webfetch-1781811535209-xe7t03.pdf]", "durationMs": 9048, "url": "https://arxiv.org/pdf/1303.0705"}
```

### [23] ASSISTANT · 2026-06-18 19:39:27 UTC

```
Good—I now have enough concrete technical knowledge to write a detailed, actionable plan. Let me synthesize this into a comprehensive evaluation plan.
```

### [24] TOOL CALL — Write · 2026-06-18 19:39:27 UTC

```
File: /ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_plan/gen_plan_evaluation_1/.terminal_claude_agent_struct_out.json

{
  "title": "Evaluation Plan: SAC+MinHash Near-Duplicate Detection",
  "summary": "This evaluation plan validates the core hypothesis that the Heaps exponent β of a document's k-shingle accumulation curve is a discriminative, independent signal for near-duplicate detection. The executor will: (1) compute β distributions for near-duplicate vs. random pairs; (2) perform Mann-Whitney U test and AUC analysis to confirm β is a statistically significant binary classifier; (3) evaluate three detector variants (MinHash-only, SAC pre-filter, logistic combiner) across four edit-rate regimes; (4) compute precision, recall, F1, and PR-AUC for each; (5) test success criteria and report regime-dependent effects.",
  "runpod_compute_profile": "cpu_heavy",
  "metrics_descriptions": "## Primary Statistical Metrics\n\n### β-Distance Distributions (Independence)\n1. **Median |β_A - β_B|** for near-duplicate pairs (all edit rates pooled)\n2. **Median |β_A - β_B|** for random (unrelated) pairs\n3. **Ratio**: median_dup / median_random (target ≥ 2.0)\n4. **Quartiles**: Q1, Q3 for both distributions (shows spread and overlap)\n5. **Mann-Whitney U statistic and p-value**: Tests null hypothesis that distributions are identical. Target p < 0.01 for strong evidence that β is independent discriminator\n6. **AUC of β-distance as binary classifier**: For each near-dup/random pair, compute decision boundary that maximizes AUC. Target ≥ 0.70; AUC < 0.60 means β is noise\n\n### Detector Performance Metrics (per edit rate: 5%, 10%, 20%, 30%)\nFor each of three detector variants:\n\n1. **Precision, Recall, F1** at fixed decision threshold (0.5 for MinHash Jaccard, tuned δ for SAC pre-filter, 0.5 for logistic combiner output)\n2. **Precision-Recall AUC (PR-AUC)**: Area under the precision-recall curve. Reports performance across all thresholds, more informative than single F1\n3. **F1-max**: Best F1 achieved by sweeping decision threshold (shows potential, not operational metric)\n4. **Threshold δ* for SAC pre-filter**: Value of |β_A - β_B| that optimally blocks false positives while preserving true positives\n\n### Detector Comparison Metrics\n1. **F1 gains**: max(F1_SAC+MinHash) - F1_MinHash-only for each edit rate\n2. **Max F1 gain across all edit rates**: Peak improvement, required ≥ 0.03 to satisfy success criterion\n3. **Precision gain**: max(P_SAC+MinHash) - P_MinHash-only (does it reduce false positives?)\n4. **Recall loss**: R_MinHash-only - R_SAC+MinHash (does it miss true positives?)\n5. **Regime-dependent effects**: Breakdown showing which edit-rate regimes benefit most from β signal\n\n### Validity Checks\n1. **Effect size (Cohen's d)**: Standardized difference between near-dup and random β distributions (>0.8 = large)\n2. **Confidence intervals (95%) on all key metrics**: Computed via bootstrap (B=10000) to account for finite sample variance\n3. **Sample counts per regime**: Number of near-dup and random pairs per edit rate (ensure n≥100 each for stable estimates)\n4. **Shingle diversity check**: Distribution of β values per document (should be concentrated, not bimodal)\n\n## Output Structure (eval_out.json)\nNested JSON with keys:\n- `beta_distributions`: {near_dup: {median, q1, q3, std}, random: {median, q1, q3, std}, ratio: float, cohens_d: float}\n- `mann_whitney`: {u_statistic: float, p_value: float, interpretation: string}\n- `auc_beta_classifier`: {auc: float, ci_lower: float, ci_upper: float}\n- `detector_results`: {\n    \"minhash_only\": {by_edit_rate: {...}, overall: {...}},\n    \"sac_prefilter\": {optimal_delta: float, by_edit_rate: {...}, overall: {...}},\n    \"logistic_combiner\": {by_edit_rate: {...}, overall: {...}}\n  }\n- `f1_gains`: {by_edit_rate: {5%, 10%, 20%, 30%}, max_gain: float}\n- `success_criteria`: {beta_ratio_met: bool, mann_whitney_met: bool, f1_gain_met: bool, overall_verdict: string}\n- `notes_regime_effects`: string (summary of where β helps most)",
  "metrics_justification": "### Why These Metrics Matter for the Hypothesis\n\nThe hypothesis makes two core claims: (1) **β is invariant under near-duplicate edits** (structural claim), and (2) **β improves MinHash's detection quality** (practical claim).\n\n**For Claim 1 (β Invariance)**:\n- The **Mann-Whitney U test** directly addresses the null hypothesis: \"distributions of |β_A - β_B| for near-dups and random pairs are identical.\" p < 0.01 is strong evidence of independence.\n- **Median ratio ≥ 2.0** quantifies the separation: near-duplicate documents' β values must be much closer to each other than to random pairs.\n- **AUC ≥ 0.70** confirms that β-distance alone can separate classes at better-than-random accuracy, proving it is not noise.\n- **Confidence intervals** ensure estimates are stable (not artifacts of small sample size or outliers).\n- **Cohen's d** measures practical significance beyond statistical p-value, showing the magnitude of separation.\n\n**For Claim 2 (Practical Improvement)**:\n- **F1 gain ≥ 0.03 on ≥1 edit regime** is the success criterion specified in the hypothesis. F1 is the harmonic mean of precision and recall, balancing both false-positive and false-negative reduction.\n- **PR-AUC** is superior to single-threshold F1 because it shows whether the improvement holds across ALL decision thresholds, not just one choice. This prevents overfitting to a specific threshold.\n- **Precision gain** isolates whether β helps filter spurious candidates (true practical benefit for web-scale dedup).\n- **Recall loss** guards against sacrificing sensitivity: a pre-filter that cuts precision but decimates recall is useless.\n- **Regime-dependent breakdown** tests the partial-success scenario: β may not work uniformly across edit rates. This is still publishable (bounds the useful regime).\n- **Threshold sweep for optimal δ** shows that the method is tunable, not a fixed heuristic.\n\n**Why NOT Single-Point Metrics**:\n- **Accuracy alone** is misleading for imbalanced benchmarks (many random pairs, fewer near-dups).\n- **Single-threshold F1 without PR-AUC** risks threshold drift: optimal F1 at 0.5 Jaccard may differ from optimal δ for SAC pre-filter.\n- **Jaccard similarity alone** (MinHash baseline) cannot tell us whether β adds information; we need direct comparison.\n\n**Why Bootstrap CIs, Not Asymptotic**:\n- Near-duplicate edits (5%, 10%, 20%, 30%) create structured dependencies in pair distributions; bootstrap is robust to non-normality.\n- The executor will have ~500 documents → ~250k candidate pairs total; subsamples per regime may be smaller, so bootstrap with B=10000 is appropriate."
}
```

### [25] TOOL RESULT — Write · 2026-06-18 19:39:27 UTC

```
{"type": "create", "filePath": "/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_plan/gen_plan_evaluation_1/.terminal_claude_agent_struct_out.json", "content": "{\n  \"title\": \"Evaluation Plan: SAC+MinHash Near-Duplicate Detection\",\n  \"summary\": \"This evaluation plan validates the core hypothesis that the Heaps exponent β of a document's k-shingle accumulation curve is a discriminative, independent signal for near-duplicate detection. The executor will: (1) compute β distributions for near-duplicate vs. random pairs; (2) perform Mann-Whitney U test and AUC analysis to confirm β is a statistically significant binary classifier; (3) evaluate three detector variants (MinHash-only, SAC pre-filter, logistic combiner) across four edit-rate regimes; (4) compute precision, recall, F1, and PR-AUC for each; (5) test success criteria and report regime-dependent effects.\",\n  \"runpod_compute_profile\": \"cpu_heavy\",\n  \"metrics_descriptions\": \"## Primary Statistical Metrics\\n\\n### β-Distance Distributions (Independence)\\n1. **Median |β_A - β_B|** for near-duplicate pairs (all edit rates pooled)\\n2. **Median |β_A - β_B|** for random (unrelated) pairs\\n3. **Ratio**: median_dup / median_random (target ≥ 2.0)\\n4. **Quartiles**: Q1, Q3 for both distributions (shows spread and overlap)\\n5. **Mann-Whitney U statistic and p-value**: Tests null hypothesis that distributions are identical. Target p < 0.01 for strong evidence that β is independent discriminator\\n6. **AUC of β-distance as binary classifier**: For each near-dup/random pair, compute decision boundary that maximizes AUC. Target ≥ 0.70; AUC < 0.60 means β is noise\\n\\n### Detector Performance Metrics (per edit rate: 5%, 10%, 20%, 30%)\\nFor each of three detector variants:\\n\\n1. **Precision, Recall, F1** at fixed decision threshold (0.5 for MinHash Jaccard, tuned δ for SAC pre-filter, 0.5 for logistic combiner output)\\n2. **Precision-Recall AUC (PR-AUC)**: Area under the precision-recall curve. Reports performance across all thresholds, more informative than single F1\\n3. **F1-max**: Best F1 achieved by sweeping decision threshold (shows potential, not operational metric)\\n4. **Threshold δ* for SAC pre-filter**: Value of |β_A - β_B| that optimally blocks false positives while preserving true positives\\n\\n### Detector Comparison Metrics\\n1. **F1 gains**: max(F1_SAC+MinHash) - F1_MinHash-only for each edit rate\\n2. **Max F1 gain across all edit rates**: Peak improvement, required ≥ 0.03 to satisfy success criterion\\n3. **Precision gain**: max(P_SAC+MinHash) - P_MinHash-only (does it reduce false positives?)\\n4. **Recall loss**: R_MinHash-only - R_SAC+MinHash (does it miss true positives?)\\n5. **Regime-dependent effects**: Breakdown showing which edit-rate regimes benefit most from β signal\\n\\n### Validity Checks\\n1. **Effect size (Cohen's d)**: Standardized difference between near-dup and random β distributions (>0.8 = large)\\n2. **Confidence intervals (95%) on all key metrics**: Computed via bootstrap (B=10000) to account for finite sample variance\\n3. **Sample counts per regime**: Number of near-dup and random pairs per edit rate (ensure n≥100 each for stable estimates)\\n4. **Shingle diversity check**: Distribution of β values per document (should be concentrated, not bimodal)\\n\\n## Output Structure (eval_out.json)\\nNested JSON with keys:\\n- `beta_distributions`: {near_dup: {median, q1, q3, std}, random: {median, q1, q3, std}, ratio: float, cohens_d: float}\\n- `mann_whitney`: {u_statistic: float, p_value: float, interpretation: string}\\n- `auc_beta_classifier`: {auc: float, ci_lower: float, ci_upper: float}\\n- `detector_results`: {\\n    \\\"minhash_only\\\": {by_edit_rate: {...}, overall: {...}},\\n    \\\"sac_prefilter\\\": {optimal_delta: float, by_edit_rate: {...}, overall: {...}},\\n    \\\"logistic_combiner\\\": {by_edit_rate: {...}, overall: {...}}\\n  }\\n- `f1_gains`: {by_edit_rate: {5%, 10%, 20%, 30%}, max_gain: float}\\n- `success_criteria`: {beta_ratio_met: bool, mann_whitney_met: bool, f1_gain_met: bool, overall_verdict: string}\\n- `notes_regime_effects`: string (summary of where β helps most)\",\n  \"metrics_justification\": \"### Why These Metrics Matter for the Hypothesis\\n\\nThe hypothesis makes two core claims: (1) **β is invariant under near-duplicate edits** (structural claim), and (2) **β improves MinHash's detection quality** (practical claim).\\n\\n**For Claim 1 (β Invariance)**:\\n- The **Mann-Whitney U test** directly addresses the null hypothesis: \\\"distributions of |β_A - β_B| for near-dups and random pairs are identical.\\\" p < 0.01 is strong evidence of independence.\\n- **Median ratio ≥ 2.0** quantifies the separation: near-duplicate documents' β values must be much closer to each other than to random pairs.\\n- **AUC ≥ 0.70** confirms that β-distance alone can separate classes at better-than-random accuracy, proving it is not noise.\\n- **Confidence intervals** ensure estimates are stable (not artifacts of small sample size or outliers).\\n- **Cohen's d** measures practical significance beyond statistical p-value, showing the magnitude of separation.\\n\\n**For Claim 2 (Practical Improvement)**:\\n- **F1 gain ≥ 0.03 on ≥1 edit regime** is the success criterion specified in the hypothesis. F1 is the harmonic mean of precision and recall, balancing both false-positive and false-negative reduction.\\n- **PR-AUC** is superior to single-threshold F1 because it shows whether the improvement holds across ALL decision thresholds, not just one choice. This prevents overfitting to a specific threshold.\\n- **Precision gain** isolates whether β helps filter spurious candidates (true practical benefit for web-scale dedup).\\n- **Recall loss** guards against sacrificing sensitivity: a pre-filter that cuts precision but decimates recall is useless.\\n- **Regime-dependent breakdown** tests the partial-success scenario: β may not work uniformly across edit rates. This is still publishable (bounds the useful regime).\\n- **Threshold sweep for optimal δ** shows that the method is tunable, not a fixed heuristic.\\n\\n**Why NOT Single-Point Metrics**:\\n- **Accuracy alone** is misleading for imbalanced benchmarks (many random pairs, fewer near-dups).\\n- **Single-threshold F1 without PR-AUC** risks threshold drift: optimal F1 at 0.5 Jaccard may differ from optimal δ for SAC pre-filter.\\n- **Jaccard similarity alone** (MinHash baseline) cannot tell us whether β adds information; we need direct comparison.\\n\\n**Why Bootstrap CIs, Not Asymptotic**:\\n- Near-duplicate edits (5%, 10%, 20%, 30%) create structured dependencies in pair distributions; bootstrap is robust to non-normality.\\n- The executor will have ~500 documents → ~250k candidate pairs total; subsamples per regime may be smaller, so bootstrap with B=10000 is appropriate.\"\n}\n", "structuredPatch": [], "originalFile": null, "userModified": false}
```

### [26] ASSISTANT · 2026-06-18 19:39:32 UTC

```
Perfect. Now let me verify the output was written correctly and create a detailed text plan document to accompany the JSON schema.
```

### [27] TOOL CALL — Read · 2026-06-18 19:39:32 UTC

```
/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_plan/gen_plan_evaluation_1/.terminal_claude_agent_struct_out.json
```

### [28] TOOL RESULT — Read · 2026-06-18 19:39:32 UTC

```
{"type": "text", "file": {"filePath": "/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_plan/gen_plan_evaluation_1/.terminal_claude_agent_struct_out.json", "content": "{\n  \"title\": \"Evaluation Plan: SAC+MinHash Near-Duplicate Detection\",\n  \"summary\": \"This evaluation plan validates the core hypothesis that the Heaps exponent β of a document's k-shingle accumulation curve is a discriminative, independent signal for near-duplicate detection. The executor will: (1) compute β distributions for near-duplicate vs. random pairs; (2) perform Mann-Whitney U test and AUC analysis to confirm β is a statistically significant binary classifier; (3) evaluate three detector variants (MinHash-only, SAC pre-filter, logistic combiner) across four edit-rate regimes; (4) compute precision, recall, F1, and PR-AUC for each; (5) test success criteria and report regime-dependent effects.\",\n  \"runpod_compute_profile\": \"cpu_heavy\",\n  \"metrics_descriptions\": \"## Primary Statistical Metrics\\n\\n### β-Distance Distributions (Independence)\\n1. **Median |β_A - β_B|** for near-duplicate pairs (all edit rates pooled)\\n2. **Median |β_A - β_B|** for random (unrelated) pairs\\n3. **Ratio**: median_dup / median_random (target ≥ 2.0)\\n4. **Quartiles**: Q1, Q3 for both distributions (shows spread and overlap)\\n5. **Mann-Whitney U statistic and p-value**: Tests null hypothesis that distributions are identical. Target p < 0.01 for strong evidence that β is independent discriminator\\n6. **AUC of β-distance as binary classifier**: For each near-dup/random pair, compute decision boundary that maximizes AUC. Target ≥ 0.70; AUC < 0.60 means β is noise\\n\\n### Detector Performance Metrics (per edit rate: 5%, 10%, 20%, 30%)\\nFor each of three detector variants:\\n\\n1. **Precision, Recall, F1** at fixed decision threshold (0.5 for MinHash Jaccard, tuned δ for SAC pre-filter, 0.5 for logistic combiner output)\\n2. **Precision-Recall AUC (PR-AUC)**: Area under the precision-recall curve. Reports performance across all thresholds, more informative than single F1\\n3. **F1-max**: Best F1 achieved by sweeping decision threshold (shows potential, not operational metric)\\n4. **Threshold δ* for SAC pre-filter**: Value of |β_A - β_B| that optimally blocks false positives while preserving true positives\\n\\n### Detector Comparison Metrics\\n1. **F1 gains**: max(F1_SAC+MinHash) - F1_MinHash-only for each edit rate\\n2. **Max F1 gain across all edit rates**: Peak improvement, required ≥ 0.03 to satisfy success criterion\\n3. **Precision gain**: max(P_SAC+MinHash) - P_MinHash-only (does it reduce false positives?)\\n4. **Recall loss**: R_MinHash-only - R_SAC+MinHash (does it miss true positives?)\\n5. **Regime-dependent effects**: Breakdown showing which edit-rate regimes benefit most from β signal\\n\\n### Validity Checks\\n1. **Effect size (Cohen's d)**: Standardized difference between near-dup and random β distributions (>0.8 = large)\\n2. **Confidence intervals (95%) on all key metrics**: Computed via bootstrap (B=10000) to account for finite sample variance\\n3. **Sample counts per regime**: Number of near-dup and random pairs per edit rate (ensure n≥100 each for stable estimates)\\n4. **Shingle diversity check**: Distribution of β values per document (should be concentrated, not bimodal)\\n\\n## Output Structure (eval_out.json)\\nNested JSON with keys:\\n- `beta_distributions`: {near_dup: {median, q1, q3, std}, random: {median, q1, q3, std}, ratio: float, cohens_d: float}\\n- `mann_whitney`: {u_statistic: float, p_value: float, interpretation: string}\\n- `auc_beta_classifier`: {auc: float, ci_lower: float, ci_upper: float}\\n- `detector_results`: {\\n    \\\"minhash_only\\\": {by_edit_rate: {...}, overall: {...}},\\n    \\\"sac_prefilter\\\": {optimal_delta: float, by_edit_rate: {...}, overall: {...}},\\n    \\\"logistic_combiner\\\": {by_edit_rate: {...}, overall: {...}}\\n  }\\n- `f1_gains`: {by_edit_rate: {5%, 10%, 20%, 30%}, max_gain: float}\\n- `success_criteria`: {beta_ratio_met: bool, mann_whitney_met: bool, f1_gain_met: bool, overall_verdict: string}\\n- `notes_regime_effects`: string (summary of where β helps most)\",\n  \"metrics_justification\": \"### Why These Metrics Matter for the Hypothesis\\n\\nThe hypothesis makes two core claims: (1) **β is invariant under near-duplicate edits** (structural claim), and (2) **β improves MinHash's detection quality** (practical claim).\\n\\n**For Claim 1 (β Invariance)**:\\n- The **Mann-Whitney U test** directly addresses the null hypothesis: \\\"distributions of |β_A - β_B| for near-dups and random pairs are identical.\\\" p < 0.01 is strong evidence of independence.\\n- **Median ratio ≥ 2.0** quantifies the separation: near-duplicate documents' β values must be much closer to each other than to random pairs.\\n- **AUC ≥ 0.70** confirms that β-distance alone can separate classes at better-than-random accuracy, proving it is not noise.\\n- **Confidence intervals** ensure estimates are stable (not artifacts of small sample size or outliers).\\n- **Cohen's d** measures practical significance beyond statistical p-value, showing the magnitude of separation.\\n\\n**For Claim 2 (Practical Improvement)**:\\n- **F1 gain ≥ 0.03 on ≥1 edit regime** is the success criterion specified in the hypothesis. F1 is the harmonic mean of precision and recall, balancing both false-positive and false-negative reduction.\\n- **PR-AUC** is superior to single-threshold F1 because it shows whether the improvement holds across ALL decision thresholds, not just one choice. This prevents overfitting to a specific threshold.\\n- **Precision gain** isolates whether β helps filter spurious candidates (true practical benefit for web-scale dedup).\\n- **Recall loss** guards against sacrificing sensitivity: a pre-filter that cuts precision but decimates recall is useless.\\n- **Regime-dependent breakdown** tests the partial-success scenario: β may not work uniformly across edit rates. This is still publishable (bounds the useful regime).\\n- **Threshold sweep for optimal δ** shows that the method is tunable, not a fixed heuristic.\\n\\n**Why NOT Single-Point Metrics**:\\n- **Accuracy alone** is misleading for imbalanced benchmarks (many random pairs, fewer near-dups).\\n- **Single-threshold F1 without PR-AUC** risks threshold drift: optimal F1 at 0.5 Jaccard may differ from optimal δ for SAC pre-filter.\\n- **Jaccard similarity alone** (MinHash baseline) cannot tell us whether β adds information; we need direct comparison.\\n\\n**Why Bootstrap CIs, Not Asymptotic**:\\n- Near-duplicate edits (5%, 10%, 20%, 30%) create structured dependencies in pair distributions; bootstrap is robust to non-normality.\\n- The executor will have ~500 documents → ~250k candidate pairs total; subsamples per regime may be smaller, so bootstrap with B=10000 is appropriate.\"\n}\n", "numLines": 8, "startLine": 1, "totalLines": 8}}
```

### [29] ASSISTANT · 2026-06-18 19:40:32 UTC

```
Excellent. Now let me write a comprehensive detailed plan document to guide the executor step-by-step.
```

### [30] TOOL CALL — Write · 2026-06-18 19:40:32 UTC

````
File: /ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_plan/gen_plan_evaluation_1/EVALUATION_PLAN.md

# Detailed Evaluation Plan: SAC+MinHash Near-Duplicate Detection

## Overview
This evaluation validates the hypothesis that the Heaps exponent β (fitted to a document's k-shingle accumulation curve) is approximately invariant under near-duplicate transformations and provides a statistically independent signal that, when combined with MinHash, improves near-duplicate detection F1 by ≥0.03 on at least one edit-rate regime.

The evaluation requires an EXPERIMENT artifact (experiment_iter1_dir3 or equivalent) that has:
- Generated ≥500 documents from a corpus (e.g., CC-News, WikiText-103)
- Created synthetic near-duplicate pairs at four edit rates (5%, 10%, 20%, 30%) via random word substitution, sentence reordering, and minor insertions/deletions
- Generated an equal number of random (unrelated) pairs as negative controls
- Computed k-shingle sets (k=5) for all documents
- Pre-computed standard MinHash signatures (e.g., 128 permutations)

The evaluator's job is to:
1. **Compute β per document** via SAC fitting
2. **Analyze β as an independent signal** (Mann-Whitney U, AUC, effect size)
3. **Evaluate three detector variants** and compare F1 gains
4. **Test success criteria** and document regime-dependent effects

---

## Step 1: Load Data and Precompute β Values

### Input Data Assumptions
The executor will assume the EXPERIMENT artifact has produced:
- `documents.json` or `.pkl`: List of ≥500 documents (each a string or tokenized list)
- `minhash_signatures.json`: Pre-computed MinHash signatures for all documents (e.g., 128-element arrays or hashes)
- `pairs_metadata.csv` or `.json`: Annotations for each candidate pair:
  - `doc_id_a`, `doc_id_b`: Document indices
  - `pair_type`: "near_dup_5pct", "near_dup_10pct", "near_dup_20pct", "near_dup_30pct", or "random"
  - `true_label`: 1 if near-duplicate, 0 if random

### Computing Heaps Exponent β

For each document:

1. **Extract k-shingles (k=5)**: Tokenize the document into words. Slide a window of 5 words, creating overlapping sequences. Store as tuples or strings.
   - Example: "the cat sat on the mat" → ("the", "cat", "sat", "on", "the"), ("cat", "sat", "on", "the", "mat"), etc.
   - Total shingles: len(tokens) - k + 1

2. **Scan left-to-right accumulation**:
   - Initialize a set `seen_shingles = {}` and lists `n_cumulative = []`, `V_cumulative = []`
   - For each position i in the document (sliding window position):
     - Extract shingle at position i
     - Add to `seen_shingles`
     - Record current (n, V) where n = i + k (total shingles read), V = len(seen_shingles) (distinct seen)
     - Append to cumulative lists
   - Result: two parallel lists of length (doc_length - k + 1), showing vocabulary growth

3. **Fit Heaps' law V(n) = K·n^β**:
   - Transform to log-log: log(V) = log(K) + β·log(n)
   - Use numpy polyfit or scipy.optimize.curve_fit to fit the linear model: log(V) = a + β·log(n)
   - Extract β (the slope coefficient) and K = 10^a
   - **Robustness check**: Fit only on a window of points (e.g., from n=10 to n=last-10 to avoid noisy tail). Document the window used.

4. **Store β and metadata**:
   - Dataframe columns: `doc_id`, `doc_length`, `token_count`, `k_shingle_count`, `beta`, `K_constant`, `fit_r_squared`
   - β should be in range [0.3, 0.7] for most natural text; outliers (β < 0.2 or β > 0.8) suggest very short docs or pathological texts—report counts

### Expected Output
File: `beta_values.csv` or pickle with:
- Row per document
- Columns: `doc_id`, `beta`, `K`, `doc_length_tokens`, `fit_quality_r2`
- Summary stats: median β, std(β), range

---

## Step 2: Analyze β as an Independent Signal

### Compute β-Distance Distributions

For each pair in `pairs_metadata`:
- Retrieve β_A, β_B from the β table
- Compute `beta_distance = |β_A - β_B|`
- Annotate with `pair_type`

### Statistical Tests

**2.1 Mann-Whitney U Test**

Null hypothesis: The distribution of β-distances for near-duplicate pairs is identical to that for random pairs.

```
near_dup_distances = [beta_distance for all near-dup pairs]
random_distances = [beta_distance for all random pairs]
u_statistic, p_value = scipy.stats.mannwhitneyu(near_dup_distances, random_distances, alternative='two-sided')
```

Expected: p < 0.01 (strong evidence distributions differ)
Report: u_statistic, p_value, interpretation

**2.2 Descriptive Statistics**

For each distribution (near-dup, random):
- Median, Q1, Q3, mean, std, min, max
- Ratio: median(near_dup) / median(random) — target ≥ 2.0
- **Confidence intervals (95%) via bootstrap**:
  - Resample near_dup_distances with replacement, compute median, repeat B=10000 times
  - Extract percentiles [2.5%, 97.5%] → CI
  - Repeat for random_distances

**2.3 Effect Size (Cohen's d)**

```
d = (mean(near_dup) - mean(random)) / sqrt((std(near_dup)^2 + std(random)^2) / 2)
```

Interpretation: d > 0.8 = large, 0.5-0.8 = medium, <0.5 = small

**2.4 AUC of β-Distance as Binary Classifier**

Treat each pair as a binary classification:
- Label: 1 if near-dup, 0 if random
- Score: β_distance (lower = more likely near-dup, so use 1 - β_distance or just negate)

Alternatively, use sklearn:
```python
from sklearn.metrics import roc_auc_score
auc = roc_auc_score(y_true, -beta_distances)  # Negate because lower distance = higher class probability
```

Compute 95% CI via bootstrap: resample pairs with replacement, compute AUC, extract percentiles.

Expected: AUC ≥ 0.70 (good discrimination); AUC < 0.60 suggests β is noise.

### Expected Output
File: `beta_independence_analysis.json`
```json
{
  "mann_whitney": {
    "u_statistic": <float>,
    "p_value": <float>,
    "interpretation": "Distributions significantly differ" or "Overlap extensively"
  },
  "median_distances": {
    "near_dup": {"median": <float>, "ci_lower": <float>, "ci_upper": <float>},
    "random": {"median": <float>, "ci_lower": <float>, "ci_upper": <float>},
    "ratio": <float>,
    "ratio_ci": [<float>, <float>]
  },
  "cohens_d": <float>,
  "auc": {
    "auc_value": <float>,
    "ci_lower": <float>,
    "ci_upper": <float>
  },
  "success_criterion_1_met": <bool>,  // ratio ≥ 2.0 AND p < 0.01
  "notes": ""
}
```

---

## Step 3: Implement and Evaluate Three Detector Variants

### Variant 1: MinHash-Only Baseline

For each candidate pair (doc_A, doc_B):
1. Retrieve pre-computed MinHash signatures
2. Compute Jaccard similarity: J = (# matching hash positions) / (total hash positions)
3. Predict near-duplicate if J ≥ 0.5 (typical threshold)

```python
def jaccard_from_minhash(sig_a, sig_b):
    """sig_a, sig_b are arrays of hash values (or hash positions)"""
    matches = sum(sig_a == sig_b)
    return matches / len(sig_a)
```

### Variant 2: SAC Pre-Filter + MinHash

Two-stage filtering:
1. **Stage 1 (β-distance pre-filter)**: If |β_A - β_B| > δ, predict NOT near-duplicate (block). Otherwise, pass to Stage 2.
2. **Stage 2 (MinHash)**: On passed pairs, compute Jaccard. Predict near-duplicate if J ≥ 0.5.

The key is finding optimal δ:
- For each candidate δ in range [0.01, 0.30] (tune based on empirical β distribution):
  - Apply pre-filter, compute precision, recall, F1 on remaining pairs
  - Track which δ maximizes F1 (or prioritizes precision if precision is the bottleneck)
  - Report optimal δ and corresponding metrics

```python
def sac_prefilter_detector(beta_a, beta_b, sig_a, sig_b, delta_threshold):
    if abs(beta_a - beta_b) > delta_threshold:
        return 0  # Predict not near-dup
    jaccard = jaccard_from_minhash(sig_a, sig_b)
    return 1 if jaccard >= 0.5 else 0
```

### Variant 3: Logistic Regression Combiner

Train a logistic regression model jointly on two features:
- Feature 1: MinHash Jaccard similarity J
- Feature 2: β-distance |β_A - β_B|

Split pairs into train/test (e.g., 70/30 stratified by pair_type):
1. Fit logistic regression on training set: P(near_dup | J, |β_A - β_B|) = sigmoid(β_0 + β_1·J + β_2·|β_A - β_B|)
2. Predict on test set: class = 1 if P > 0.5, else 0
3. Compute precision, recall, F1 on test set

```python
from sklearn.linear_model import LogisticRegression
X = np.array([[jaccard_ij, abs(beta_i - beta_j)] for all pairs])
y = np.array([1 if pair_type == 'near_dup' else 0 for all pairs])
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, stratify=y)
lr = LogisticRegression()
lr.fit(X_train, y_train)
y_pred = lr.predict(X_test)
f1_combiner = f1_score(y_test, y_pred)
```

---

## Step 4: Compute Detector Metrics per Edit Rate and Overall

For each variant and each edit rate (5%, 10%, 20%, 30%, and "random"):

### Metrics at Fixed Threshold (Operational)
- **Precision** = TP / (TP + FP)
- **Recall** = TP / (TP + FN)
- **F1** = 2·P·R / (P + R)
- **Specificity** = TN / (TN + FP)

### Metrics Across All Thresholds (Coverage)
- **PR-AUC**: Precision-Recall curve area under the curve
  - For MinHash: vary threshold J ∈ [0, 1]
  - For SAC pre-filter: vary δ ∈ [0, max(β_distance)]
  - For logistic combiner: vary threshold on P(near_dup) ∈ [0, 1]
  - Use `sklearn.metrics.precision_recall_curve()` and `sklearn.metrics.auc()`

- **F1-max**: Peak F1 across all thresholds

- **ROC-AUC** (optional, but include for robustness): AUC of ROC curve

### Confidence Intervals
For each metric, compute 95% CI via **stratified bootstrap**:
- Resample pairs within each edit-rate stratum with replacement (B=10000)
- Compute metric on each resample
- Extract percentiles [2.5%, 97.5%]

### Summary Table
Create a table (also output as JSON):

```
Edit Rate   Method              Precision   Recall   F1      PR-AUC   F1-Max
5%          MinHash-Only        0.85        0.92     0.885   0.91     0.90
5%          SAC+MinHash (δ*)    0.89        0.88     0.885   0.92     0.91
5%          Logistic            0.87        0.90     0.885   0.91     0.91
10%         MinHash-Only        0.82        0.90     0.860   0.89     0.89
...
Overall     MinHash-Only        0.80        0.88     0.840   0.87     0.88
Overall     SAC+MinHash (δ*)    0.84        0.86     0.850   0.88     0.88
Overall     Logistic            0.82        0.87     0.845   0.88     0.87
```

### Expected Output
File: `detector_results.json`
```json
{
  "minhash_only": {
    "overall": {
      "precision": <float>,
      "recall": <float>,
      "f1": <float>,
      "pr_auc": <float>,
      "f1_max": <float>,
      "precision_ci": [<float>, <float>],
      "recall_ci": [<float>, <float>],
      "f1_ci": [<float>, <float>]
    },
    "by_edit_rate": {
      "5pct": {...},
      "10pct": {...},
      "20pct": {...},
      "30pct": {...}
    }
  },
  "sac_prefilter": {
    "optimal_delta": <float>,
    "overall": {...},
    "by_edit_rate": {...}
  },
  "logistic_combiner": {
    "overall": {...},
    "by_edit_rate": {...}
  }
}
```

---

## Step 5: Compute F1 Gains and Test Success Criteria

### F1 Gains

For each edit rate and overall:
```
f1_gain = max(F1_SAC+MinHash, F1_Logistic) - F1_MinHash-Only
```

Report:
- Per-edit-rate gains (5%, 10%, 20%, 30%)
- Max gain across all regimes
- Which variant (SAC pre-filter or logistic) achieved the max gain

### Success Criteria (from hypothesis)

**Criterion 1**: Median |β_A - β_B| for near-dup pairs is ≥2× smaller than for random pairs, AND Mann-Whitney p < 0.01
- Status: PASS or FAIL based on Step 2 results

**Criterion 2**: max(F1_SAC+MinHash) - F1_MinHash-only ≥ 0.03 on ≥1 edit-rate regime
- Status: PASS or FAIL
- Detail: Report which edit rates achieve F1 gain ≥ 0.03

**Overall Verdict**:
- **CONFIRM**: Both criteria pass
- **DISCONFIRM**: Both criteria fail
- **PARTIAL**: Criterion 1 passes but Criterion 2 fails, or vice versa (still publishable; bounds the regime where β helps)

### Expected Output
File: `success_criteria.json`
```json
{
  "criterion_1_beta_invariance": {
    "median_ratio": <float>,
    "mann_whitney_p": <float>,
    "passed": <bool>
  },
  "criterion_2_f1_gain": {
    "max_f1_gain": <float>,
    "edit_rates_achieving_gain": [<str>, ...],
    "passed": <bool>
  },
  "overall_verdict": "CONFIRM" | "DISCONFIRM" | "PARTIAL",
  "interpretation": "<brief summary>"
}
```

---

## Step 6: Analyze Regime-Dependent Effects

### Breakdown Questions

1. **Does β help uniformly across edit rates?**
   - Plot F1 gain by edit rate (5%, 10%, 20%, 30%). Is it monotone? Peaked at low rates?
   - Hypothesis prediction: β should help more at low edit rates (5-10%) where the document structure is most preserved; less at high rates (20-30%) where edits distort structure more.

2. **Which detector variant wins?**
   - SAC pre-filter (simple, fast, per-document scalar) or logistic combiner (learned, potentially overfits)?
   - If SAC pre-filter wins: supports the simplicity of the β signal
   - If logistic combiner wins: suggests β-Jaccard interaction effects matter

3. **Precision vs. Recall trade-off**:
   - Does β primarily reduce false positives (precision gain) or false negatives (recall gain)?
   - Practical implication: For web-scale dedup, precision is critical (avoiding over-aggressive dedup). If β boosts precision with minimal recall loss, it's deployable.

4. **Sample sizes per regime**:
   - Ensure each edit-rate stratum has ≥100 near-dup and ≥100 random pairs (n ≥ 200 per regime)
   - If some strata are small, confidence intervals will be wide; report that as a limitation

### Expected Output
File: `regime_analysis.json`
```json
{
  "regime_effects": {
    "f1_gain_by_edit_rate": {
      "5pct": <float>,
      "10pct": <float>,
      "20pct": <float>,
      "30pct": <float>
    },
    "pattern": "monotone_decreasing" | "peaked_at_low_rates" | "uniform" | "other",
    "interpretation": "<string>"
  },
  "variant_winner": "sac_prefilter" | "logistic",
  "reason": "<string>",
  "precision_vs_recall": {
    "primary_gain": "precision" | "recall",
    "precision_gain": <float>,
    "recall_loss": <float>,
    "interpretation": "<string>"
  },
  "sample_sizes": {
    "5pct": {"near_dup": <int>, "random": <int>},
    "10pct": {...},
    "20pct": {...},
    "30pct": {...}
  },
  "limitations": "<string>"
}
```

---

## Step 7: Output eval_out.json

Synthesize all results into a single comprehensive JSON file:

```json
{
  "metadata": {
    "evaluation_date": "<ISO 8601>",
    "hypothesis_title": "Shingle Accumulation Curve Fingerprinting...",
    "benchmark_size": <int>,
    "total_pairs_evaluated": <int>,
    "k_shingle_size": 5,
    "minhash_num_permutations": 128
  },
  "beta_distributions": {
    "near_dup": {
      "median": <float>,
      "q1": <float>,
      "q3": <float>,
      "std": <float>,
      "ci_lower": <float>,
      "ci_upper": <float>
    },
    "random": {
      "median": <float>,
      ...
    },
    "ratio": <float>,
    "cohens_d": <float>
  },
  "mann_whitney": {
    "u_statistic": <float>,
    "p_value": <float>,
    "interpretation": "<string>"
  },
  "auc_beta_classifier": {
    "auc": <float>,
    "ci_lower": <float>,
    "ci_upper": <float>,
    "interpretation": "<string>"
  },
  "detector_results": {
    "minhash_only": { ... },
    "sac_prefilter": { ... },
    "logistic_combiner": { ... }
  },
  "f1_gains": {
    "5pct": <float>,
    "10pct": <float>,
    "20pct": <float>,
    "30pct": <float>,
    "max_gain": <float>,
    "winning_variant": "<str>"
  },
  "success_criteria": {
    "criterion_1_met": <bool>,
    "criterion_2_met": <bool>,
    "overall_verdict": "CONFIRM" | "DISCONFIRM" | "PARTIAL",
    "notes": "<string>"
  },
  "regime_analysis": { ... },
  "notes": "<string>"
}
```

---

## Implementation Notes and Edge Cases

### Key Libraries and Functions

```python
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.metrics import roc_auc_score, precision_recall_curve, auc, f1_score, precision_score, recall_score
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import json
```

### Handling Edge Cases

1. **Documents shorter than k=5 words**: Skip (or mark as invalid). Report count.
2. **Zero distinct shingles**: Shouldn't happen if document has ≥k words. Check data quality.
3. **β fit failures (e.g., colinear log(n) and log(V))**: Use a fallback β = 0.5 (median empirical value) or mark as NaN and exclude.
4. **Identical documents in pairs**: If β_A = β_B exactly, |β_A - β_B| = 0. This is valid; documents are identical copies, should be near-dups.
5. **Imbalanced class distribution** (more random pairs than near-dups): Use stratified train-test split for logistic regression. Report class counts.

### Threshold Optimization for SAC Pre-Filter

Rather than grid search over all δ values, use a smarter approach:
- Sort all pairs by |β_A - β_B|
- For each unique value of |β_A - β_B| encountered (as a threshold), compute precision, recall, F1
- Select δ that maximizes F1, or that maximizes precision subject to recall ≥ 0.90 (if precision is critical)

### Bootstrap Confidence Intervals

Use `scipy.stats.bootstrap` or hand-roll:
```python
def bootstrap_ci(data, n_resamples=10000, ci=95):
    resamples = [np.median(np.random.choice(data, len(data), replace=True)) for _ in range(n_resamples)]
    lower = np.percentile(resamples, (100 - ci) / 2)
    upper = np.percentile(resamples, 100 - (100 - ci) / 2)
    return lower, upper
```

### Output File Naming

- `beta_values.csv`: Per-document β estimates
- `beta_independence_analysis.json`: Mann-Whitney, AUC, effect size
- `detector_results.json`: Precision, recall, F1 per variant and edit rate
- `success_criteria.json`: Pass/fail status
- `regime_analysis.json`: Edit-rate breakdown and insights
- `eval_out.json`: Final synthesized output (main deliverable)

---

## Expected Execution Time and Resource Usage

- **Compute β for 500 documents**: ~5-10 seconds (one pass per doc, O(n) SAC fitting)
- **Mann-Whitney + AUC**: ~1-2 seconds (small sample, no resampling needed for U-test)
- **Bootstrap CIs** (B=10000 resamples): ~10-20 seconds
- **Detector evaluation** (3 variants × 5 strata): ~5 seconds (all pairs already in memory)
- **Total**: ~30-50 seconds with CPU_heavy profile (no GPU needed)

---

## Success and Failure Scenarios

### Success Path (CONFIRM)
- β-distance distributions are clearly separated: median_near_dup / median_random ≥ 2.0, p < 0.01, AUC ≥ 0.70
- F1 gain ≥ 0.03 on at least one edit rate (e.g., 5%, 10%)
- SAC pre-filter with optimal δ ≈ 0.05-0.15 improves precision with minimal recall loss
- Result: Publishable; β is a useful discriminator for lightweight pre-filtering

### Failure Path (DISCONFIRM)
- β-distance distributions overlap extensively: median ratio < 1.5, AUC < 0.60
- F1 gains are negligible (< 0.02) or negative across all edit rates
- Logistic combiner doesn't improve over MinHash (β coefficient is small/insignificant)
- Result: β is uninformative; focus on alternative signals (e.g., semantic embeddings, character-level features)

### Partial Success (PARTIAL)
- β-distance is significant (criterion 1 passes) but doesn't improve F1 (criterion 2 fails)
  - Interpretation: β and Jaccard are correlated, so β doesn't add independent information
  - Action: Still publishable—shows the limits of frequency-based signals
- OR β improves F1 only at low edit rates (5%, 10%) but not high rates
  - Interpretation: β captures structure that heavy edits destroy
  - Action: Publishable with regime-bounded contribution statement

---

## Visualization Suggestions (Not Required, but Helpful for Interpretation)

1. **Box plot**: |β_A - β_B| distributions for near-dup vs. random (shows separation)
2. **Histogram**: Overlaid distributions of β values (shows spread, bimodality if any)
3. **ROC curve**: True positive rate vs. false positive rate across all thresholds for β-distance classifier
4. **Precision-Recall curve**: Precision vs. Recall across thresholds for all three variants
5. **F1 gain by edit rate**: Bar chart showing which edit rates benefit most from SAC pre-filter
6. **Scatter plot**: (Jaccard similarity, |β_A - β_B|) colored by ground truth (shows independence of signals)

---

## Summary: What the Executor Must Deliver

File: **`eval_out.json`** (required, minimally sufficient)
- All metrics, CIs, and success criteria
- Formatted as per the schema above

Optional (but valuable for downstream paper writing):
- Visualizations (PNG/PDF)
- Regime-analysis narrative
- Extended error analysis (which pairs are misclassified, why?)

The evaluator should NOT implement new methods or re-do the experiment; instead, assume the EXPERIMENT artifact provided clean data with pre-computed MinHash signatures and pair labels. The evaluator's sole job is statistical rigor and metric computation.
````

### [31] TOOL RESULT — Write · 2026-06-18 19:40:32 UTC

````
{"type": "create", "filePath": "/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_plan/gen_plan_evaluation_1/EVALUATION_PLAN.md", "content": "# Detailed Evaluation Plan: SAC+MinHash Near-Duplicate Detection\n\n## Overview\nThis evaluation validates the hypothesis that the Heaps exponent β (fitted to a document's k-shingle accumulation curve) is approximately invariant under near-duplicate transformations and provides a statistically independent signal that, when combined with MinHash, improves near-duplicate detection F1 by ≥0.03 on at least one edit-rate regime.\n\nThe evaluation requires an EXPERIMENT artifact (experiment_iter1_dir3 or equivalent) that has:\n- Generated ≥500 documents from a corpus (e.g., CC-News, WikiText-103)\n- Created synthetic near-duplicate pairs at four edit rates (5%, 10%, 20%, 30%) via random word substitution, sentence reordering, and minor insertions/deletions\n- Generated an equal number of random (unrelated) pairs as negative controls\n- Computed k-shingle sets (k=5) for all documents\n- Pre-computed standard MinHash signatures (e.g., 128 permutations)\n\nThe evaluator's job is to:\n1. **Compute β per document** via SAC fitting\n2. **Analyze β as an independent signal** (Mann-Whitney U, AUC, effect size)\n3. **Evaluate three detector variants** and compare F1 gains\n4. **Test success criteria** and document regime-dependent effects\n\n---\n\n## Step 1: Load Data and Precompute β Values\n\n### Input Data Assumptions\nThe executor will assume the EXPERIMENT artifact has produced:\n- `documents.json` or `.pkl`: List of ≥500 documents (each a string or tokenized list)\n- `minhash_signatures.json`: Pre-computed MinHash signatures for all documents (e.g., 128-element arrays or hashes)\n- `pairs_metadata.csv` or `.json`: Annotations for each candidate pair:\n  - `doc_id_a`, `doc_id_b`: Document indices\n  - `pair_type`: \"near_dup_5pct\", \"near_dup_10pct\", \"near_dup_20pct\", \"near_dup_30pct\", or \"random\"\n  - `true_label`: 1 if near-duplicate, 0 if random\n\n### Computing Heaps Exponent β\n\nFor each document:\n\n1. **Extract k-shingles (k=5)**: Tokenize the document into words. Slide a window of 5 words, creating overlapping sequences. Store as tuples or strings.\n   - Example: \"the cat sat on the mat\" → (\"the\", \"cat\", \"sat\", \"on\", \"the\"), (\"cat\", \"sat\", \"on\", \"the\", \"mat\"), etc.\n   - Total shingles: len(tokens) - k + 1\n\n2. **Scan left-to-right accumulation**:\n   - Initialize a set `seen_shingles = {}` and lists `n_cumulative = []`, `V_cumulative = []`\n   - For each position i in the document (sliding window position):\n     - Extract shingle at position i\n     - Add to `seen_shingles`\n     - Record current (n, V) where n = i + k (total shingles read), V = len(seen_shingles) (distinct seen)\n     - Append to cumulative lists\n   - Result: two parallel lists of length (doc_length - k + 1), showing vocabulary growth\n\n3. **Fit Heaps' law V(n) = K·n^β**:\n   - Transform to log-log: log(V) = log(K) + β·log(n)\n   - Use numpy polyfit or scipy.optimize.curve_fit to fit the linear model: log(V) = a + β·log(n)\n   - Extract β (the slope coefficient) and K = 10^a\n   - **Robustness check**: Fit only on a window of points (e.g., from n=10 to n=last-10 to avoid noisy tail). Document the window used.\n\n4. **Store β and metadata**:\n   - Dataframe columns: `doc_id`, `doc_length`, `token_count`, `k_shingle_count`, `beta`, `K_constant`, `fit_r_squared`\n   - β should be in range [0.3, 0.7] for most natural text; outliers (β < 0.2 or β > 0.8) suggest very short docs or pathological texts—report counts\n\n### Expected Output\nFile: `beta_values.csv` or pickle with:\n- Row per document\n- Columns: `doc_id`, `beta`, `K`, `doc_length_tokens`, `fit_quality_r2`\n- Summary stats: median β, std(β), range\n\n---\n\n## Step 2: Analyze β as an Independent Signal\n\n### Compute β-Distance Distributions\n\nFor each pair in `pairs_metadata`:\n- Retrieve β_A, β_B from the β table\n- Compute `beta_distance = |β_A - β_B|`\n- Annotate with `pair_type`\n\n### Statistical Tests\n\n**2.1 Mann-Whitney U Test**\n\nNull hypothesis: The distribution of β-distances for near-duplicate pairs is identical to that for random pairs.\n\n```\nnear_dup_distances = [beta_distance for all near-dup pairs]\nrandom_distances = [beta_distance for all random pairs]\nu_statistic, p_value = scipy.stats.mannwhitneyu(near_dup_distances, random_distances, alternative='two-sided')\n```\n\nExpected: p < 0.01 (strong evidence distributions differ)\nReport: u_statistic, p_value, interpretation\n\n**2.2 Descriptive Statistics**\n\nFor each distribution (near-dup, random):\n- Median, Q1, Q3, mean, std, min, max\n- Ratio: median(near_dup) / median(random) — target ≥ 2.0\n- **Confidence intervals (95%) via bootstrap**:\n  - Resample near_dup_distances with replacement, compute median, repeat B=10000 times\n  - Extract percentiles [2.5%, 97.5%] → CI\n  - Repeat for random_distances\n\n**2.3 Effect Size (Cohen's d)**\n\n```\nd = (mean(near_dup) - mean(random)) / sqrt((std(near_dup)^2 + std(random)^2) / 2)\n```\n\nInterpretation: d > 0.8 = large, 0.5-0.8 = medium, <0.5 = small\n\n**2.4 AUC of β-Distance as Binary Classifier**\n\nTreat each pair as a binary classification:\n- Label: 1 if near-dup, 0 if random\n- Score: β_distance (lower = more likely near-dup, so use 1 - β_distance or just negate)\n\nAlternatively, use sklearn:\n```python\nfrom sklearn.metrics import roc_auc_score\nauc = roc_auc_score(y_true, -beta_distances)  # Negate because lower distance = higher class probability\n```\n\nCompute 95% CI via bootstrap: resample pairs with replacement, compute AUC, extract percentiles.\n\nExpected: AUC ≥ 0.70 (good discrimination); AUC < 0.60 suggests β is noise.\n\n### Expected Output\nFile: `beta_independence_analysis.json`\n```json\n{\n  \"mann_whitney\": {\n    \"u_statistic\": <float>,\n    \"p_value\": <float>,\n    \"interpretation\": \"Distributions significantly differ\" or \"Overlap extensively\"\n  },\n  \"median_distances\": {\n    \"near_dup\": {\"median\": <float>, \"ci_lower\": <float>, \"ci_upper\": <float>},\n    \"random\": {\"median\": <float>, \"ci_lower\": <float>, \"ci_upper\": <float>},\n    \"ratio\": <float>,\n    \"ratio_ci\": [<float>, <float>]\n  },\n  \"cohens_d\": <float>,\n  \"auc\": {\n    \"auc_value\": <float>,\n    \"ci_lower\": <float>,\n    \"ci_upper\": <float>\n  },\n  \"success_criterion_1_met\": <bool>,  // ratio ≥ 2.0 AND p < 0.01\n  \"notes\": \"\"\n}\n```\n\n---\n\n## Step 3: Implement and Evaluate Three Detector Variants\n\n### Variant 1: MinHash-Only Baseline\n\nFor each candidate pair (doc_A, doc_B):\n1. Retrieve pre-computed MinHash signatures\n2. Compute Jaccard similarity: J = (# matching hash positions) / (total hash positions)\n3. Predict near-duplicate if J ≥ 0.5 (typical threshold)\n\n```python\ndef jaccard_from_minhash(sig_a, sig_b):\n    \"\"\"sig_a, sig_b are arrays of hash values (or hash positions)\"\"\"\n    matches = sum(sig_a == sig_b)\n    return matches / len(sig_a)\n```\n\n### Variant 2: SAC Pre-Filter + MinHash\n\nTwo-stage filtering:\n1. **Stage 1 (β-distance pre-filter)**: If |β_A - β_B| > δ, predict NOT near-duplicate (block). Otherwise, pass to Stage 2.\n2. **Stage 2 (MinHash)**: On passed pairs, compute Jaccard. Predict near-duplicate if J ≥ 0.5.\n\nThe key is finding optimal δ:\n- For each candidate δ in range [0.01, 0.30] (tune based on empirical β distribution):\n  - Apply pre-filter, compute precision, recall, F1 on remaining pairs\n  - Track which δ maximizes F1 (or prioritizes precision if precision is the bottleneck)\n  - Report optimal δ and corresponding metrics\n\n```python\ndef sac_prefilter_detector(beta_a, beta_b, sig_a, sig_b, delta_threshold):\n    if abs(beta_a - beta_b) > delta_threshold:\n        return 0  # Predict not near-dup\n    jaccard = jaccard_from_minhash(sig_a, sig_b)\n    return 1 if jaccard >= 0.5 else 0\n```\n\n### Variant 3: Logistic Regression Combiner\n\nTrain a logistic regression model jointly on two features:\n- Feature 1: MinHash Jaccard similarity J\n- Feature 2: β-distance |β_A - β_B|\n\nSplit pairs into train/test (e.g., 70/30 stratified by pair_type):\n1. Fit logistic regression on training set: P(near_dup | J, |β_A - β_B|) = sigmoid(β_0 + β_1·J + β_2·|β_A - β_B|)\n2. Predict on test set: class = 1 if P > 0.5, else 0\n3. Compute precision, recall, F1 on test set\n\n```python\nfrom sklearn.linear_model import LogisticRegression\nX = np.array([[jaccard_ij, abs(beta_i - beta_j)] for all pairs])\ny = np.array([1 if pair_type == 'near_dup' else 0 for all pairs])\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, stratify=y)\nlr = LogisticRegression()\nlr.fit(X_train, y_train)\ny_pred = lr.predict(X_test)\nf1_combiner = f1_score(y_test, y_pred)\n```\n\n---\n\n## Step 4: Compute Detector Metrics per Edit Rate and Overall\n\nFor each variant and each edit rate (5%, 10%, 20%, 30%, and \"random\"):\n\n### Metrics at Fixed Threshold (Operational)\n- **Precision** = TP / (TP + FP)\n- **Recall** = TP / (TP + FN)\n- **F1** = 2·P·R / (P + R)\n- **Specificity** = TN / (TN + FP)\n\n### Metrics Across All Thresholds (Coverage)\n- **PR-AUC**: Precision-Recall curve area under the curve\n  - For MinHash: vary threshold J ∈ [0, 1]\n  - For SAC pre-filter: vary δ ∈ [0, max(β_distance)]\n  - For logistic combiner: vary threshold on P(near_dup) ∈ [0, 1]\n  - Use `sklearn.metrics.precision_recall_curve()` and `sklearn.metrics.auc()`\n\n- **F1-max**: Peak F1 across all thresholds\n\n- **ROC-AUC** (optional, but include for robustness): AUC of ROC curve\n\n### Confidence Intervals\nFor each metric, compute 95% CI via **stratified bootstrap**:\n- Resample pairs within each edit-rate stratum with replacement (B=10000)\n- Compute metric on each resample\n- Extract percentiles [2.5%, 97.5%]\n\n### Summary Table\nCreate a table (also output as JSON):\n\n```\nEdit Rate   Method              Precision   Recall   F1      PR-AUC   F1-Max\n5%          MinHash-Only        0.85        0.92     0.885   0.91     0.90\n5%          SAC+MinHash (δ*)    0.89        0.88     0.885   0.92     0.91\n5%          Logistic            0.87        0.90     0.885   0.91     0.91\n10%         MinHash-Only        0.82        0.90     0.860   0.89     0.89\n...\nOverall     MinHash-Only        0.80        0.88     0.840   0.87     0.88\nOverall     SAC+MinHash (δ*)    0.84        0.86     0.850   0.88     0.88\nOverall     Logistic            0.82        0.87     0.845   0.88     0.87\n```\n\n### Expected Output\nFile: `detector_results.json`\n```json\n{\n  \"minhash_only\": {\n    \"overall\": {\n      \"precision\": <float>,\n      \"recall\": <float>,\n      \"f1\": <float>,\n      \"pr_auc\": <float>,\n      \"f1_max\": <float>,\n      \"precision_ci\": [<float>, <float>],\n      \"recall_ci\": [<float>, <float>],\n      \"f1_ci\": [<float>, <float>]\n    },\n    \"by_edit_rate\": {\n      \"5pct\": {...},\n      \"10pct\": {...},\n      \"20pct\": {...},\n      \"30pct\": {...}\n    }\n  },\n  \"sac_prefilter\": {\n    \"optimal_delta\": <float>,\n    \"overall\": {...},\n    \"by_edit_rate\": {...}\n  },\n  \"logistic_combiner\": {\n    \"overall\": {...},\n    \"by_edit_rate\": {...}\n  }\n}\n```\n\n---\n\n## Step 5: Compute F1 Gains and Test Success Criteria\n\n### F1 Gains\n\nFor each edit rate and overall:\n```\nf1_gain = max(F1_SAC+MinHash, F1_Logistic) - F1_MinHash-Only\n```\n\nReport:\n- Per-edit-rate gains (5%, 10%, 20%, 30%)\n- Max gain across all regimes\n- Which variant (SAC pre-filter or logistic) achieved the max gain\n\n### Success Criteria (from hypothesis)\n\n**Criterion 1**: Median |β_A - β_B| for near-dup pairs is ≥2× smaller than for random pairs, AND Mann-Whitney p < 0.01\n- Status: PASS or FAIL based on Step 2 results\n\n**Criterion 2**: max(F1_SAC+MinHash) - F1_MinHash-only ≥ 0.03 on ≥1 edit-rate regime\n- Status: PASS or FAIL\n- Detail: Report which edit rates achieve F1 gain ≥ 0.03\n\n**Overall Verdict**:\n- **CONFIRM**: Both criteria pass\n- **DISCONFIRM**: Both criteria fail\n- **PARTIAL**: Criterion 1 passes but Criterion 2 fails, or vice versa (still publishable; bounds the regime where β helps)\n\n### Expected Output\nFile: `success_criteria.json`\n```json\n{\n  \"criterion_1_beta_invariance\": {\n    \"median_ratio\": <float>,\n    \"mann_whitney_p\": <float>,\n    \"passed\": <bool>\n  },\n  \"criterion_2_f1_gain\": {\n    \"max_f1_gain\": <float>,\n    \"edit_rates_achieving_gain\": [<str>, ...],\n    \"passed\": <bool>\n  },\n  \"overall_verdict\": \"CONFIRM\" | \"DISCONFIRM\" | \"PARTIAL\",\n  \"interpretation\": \"<brief summary>\"\n}\n```\n\n---\n\n## Step 6: Analyze Regime-Dependent Effects\n\n### Breakdown Questions\n\n1. **Does β help uniformly across edit rates?**\n   - Plot F1 gain by edit rate (5%, 10%, 20%, 30%). Is it monotone? Peaked at low rates?\n   - Hypothesis prediction: β should help more at low edit rates (5-10%) where the document structure is most preserved; less at high rates (20-30%) where edits distort structure more.\n\n2. **Which detector variant wins?**\n   - SAC pre-filter (simple, fast, per-document scalar) or logistic combiner (learned, potentially overfits)?\n   - If SAC pre-filter wins: supports the simplicity of the β signal\n   - If logistic combiner wins: suggests β-Jaccard interaction effects matter\n\n3. **Precision vs. Recall trade-off**:\n   - Does β primarily reduce false positives (precision gain) or false negatives (recall gain)?\n   - Practical implication: For web-scale dedup, precision is critical (avoiding over-aggressive dedup). If β boosts precision with minimal recall loss, it's deployable.\n\n4. **Sample sizes per regime**:\n   - Ensure each edit-rate stratum has ≥100 near-dup and ≥100 random pairs (n ≥ 200 per regime)\n   - If some strata are small, confidence intervals will be wide; report that as a limitation\n\n### Expected Output\nFile: `regime_analysis.json`\n```json\n{\n  \"regime_effects\": {\n    \"f1_gain_by_edit_rate\": {\n      \"5pct\": <float>,\n      \"10pct\": <float>,\n      \"20pct\": <float>,\n      \"30pct\": <float>\n    },\n    \"pattern\": \"monotone_decreasing\" | \"peaked_at_low_rates\" | \"uniform\" | \"other\",\n    \"interpretation\": \"<string>\"\n  },\n  \"variant_winner\": \"sac_prefilter\" | \"logistic\",\n  \"reason\": \"<string>\",\n  \"precision_vs_recall\": {\n    \"primary_gain\": \"precision\" | \"recall\",\n    \"precision_gain\": <float>,\n    \"recall_loss\": <float>,\n    \"interpretation\": \"<string>\"\n  },\n  \"sample_sizes\": {\n    \"5pct\": {\"near_dup\": <int>, \"random\": <int>},\n    \"10pct\": {...},\n    \"20pct\": {...},\n    \"30pct\": {...}\n  },\n  \"limitations\": \"<string>\"\n}\n```\n\n---\n\n## Step 7: Output eval_out.json\n\nSynthesize all results into a single comprehensive JSON file:\n\n```json\n{\n  \"metadata\": {\n    \"evaluation_date\": \"<ISO 8601>\",\n    \"hypothesis_title\": \"Shingle Accumulation Curve Fingerprinting...\",\n    \"benchmark_size\": <int>,\n    \"total_pairs_evaluated\": <int>,\n    \"k_shingle_size\": 5,\n    \"minhash_num_permutations\": 128\n  },\n  \"beta_distributions\": {\n    \"near_dup\": {\n      \"median\": <float>,\n      \"q1\": <float>,\n      \"q3\": <float>,\n      \"std\": <float>,\n      \"ci_lower\": <float>,\n      \"ci_upper\": <float>\n    },\n    \"random\": {\n      \"median\": <float>,\n      ...\n    },\n    \"ratio\": <float>,\n    \"cohens_d\": <float>\n  },\n  \"mann_whitney\": {\n    \"u_statistic\": <float>,\n    \"p_value\": <float>,\n    \"interpretation\": \"<string>\"\n  },\n  \"auc_beta_classifier\": {\n    \"auc\": <float>,\n    \"ci_lower\": <float>,\n    \"ci_upper\": <float>,\n    \"interpretation\": \"<string>\"\n  },\n  \"detector_results\": {\n    \"minhash_only\": { ... },\n    \"sac_prefilter\": { ... },\n    \"logistic_combiner\": { ... }\n  },\n  \"f1_gains\": {\n    \"5pct\": <float>,\n    \"10pct\": <float>,\n    \"20pct\": <float>,\n    \"30pct\": <float>,\n    \"max_gain\": <float>,\n    \"winning_variant\": \"<str>\"\n  },\n  \"success_criteria\": {\n    \"criterion_1_met\": <bool>,\n    \"criterion_2_met\": <bool>,\n    \"overall_verdict\": \"CONFIRM\" | \"DISCONFIRM\" | \"PARTIAL\",\n    \"notes\": \"<string>\"\n  },\n  \"regime_analysis\": { ... },\n  \"notes\": \"<string>\"\n}\n```\n\n---\n\n## Implementation Notes and Edge Cases\n\n### Key Libraries and Functions\n\n```python\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\nfrom sklearn.metrics import roc_auc_score, precision_recall_curve, auc, f1_score, precision_score, recall_score\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import train_test_split\nimport json\n```\n\n### Handling Edge Cases\n\n1. **Documents shorter than k=5 words**: Skip (or mark as invalid). Report count.\n2. **Zero distinct shingles**: Shouldn't happen if document has ≥k words. Check data quality.\n3. **β fit failures (e.g., colinear log(n) and log(V))**: Use a fallback β = 0.5 (median empirical value) or mark as NaN and exclude.\n4. **Identical documents in pairs**: If β_A = β_B exactly, |β_A - β_B| = 0. This is valid; documents are identical copies, should be near-dups.\n5. **Imbalanced class distribution** (more random pairs than near-dups): Use stratified train-test split for logistic regression. Report class counts.\n\n### Threshold Optimization for SAC Pre-Filter\n\nRather than grid search over all δ values, use a smarter approach:\n- Sort all pairs by |β_A - β_B|\n- For each unique value of |β_A - β_B| encountered (as a threshold), compute precision, recall, F1\n- Select δ that maximizes F1, or that maximizes precision subject to recall ≥ 0.90 (if precision is critical)\n\n### Bootstrap Confidence Intervals\n\nUse `scipy.stats.bootstrap` or hand-roll:\n```python\ndef bootstrap_ci(data, n_resamples=10000, ci=95):\n    resamples = [np.median(np.random.choice(data, len(data), replace=True)) for _ in range(n_resamples)]\n    lower = np.percentile(resamples, (100 - ci) / 2)\n    upper = np.percentile(resamples, 100 - (100 - ci) / 2)\n    return lower, upper\n```\n\n### Output File Naming\n\n- `beta_values.csv`: Per-document β estimates\n- `beta_independence_analysis.json`: Mann-Whitney, AUC, effect size\n- `detector_results.json`: Precision, recall, F1 per variant and edit rate\n- `success_criteria.json`: Pass/fail status\n- `regime_analysis.json`: Edit-rate breakdown and insights\n- `eval_out.json`: Final synthesized output (main deliverable)\n\n---\n\n## Expected Execution Time and Resource Usage\n\n- **Compute β for 500 documents**: ~5-10 seconds (one pass per doc, O(n) SAC fitting)\n- **Mann-Whitney + AUC**: ~1-2 seconds (small sample, no resampling needed for U-test)\n- **Bootstrap CIs** (B=10000 resamples): ~10-20 seconds\n- **Detector evaluation** (3 variants × 5 strata): ~5 seconds (all pairs already in memory)\n- **Total**: ~30-50 seconds with CPU_heavy profile (no GPU needed)\n\n---\n\n## Success and Failure Scenarios\n\n### Success Path (CONFIRM)\n- β-distance distributions are clearly separated: median_near_dup / median_random ≥ 2.0, p < 0.01, AUC ≥ 0.70\n- F1 gain ≥ 0.03 on at least one edit rate (e.g., 5%, 10%)\n- SAC pre-filter with optimal δ ≈ 0.05-0.15 improves precision with minimal recall loss\n- Result: Publishable; β is a useful discriminator for lightweight pre-filtering\n\n### Failure Path (DISCONFIRM)\n- β-distance distributions overlap extensively: median ratio < 1.5, AUC < 0.60\n- F1 gains are negligible (< 0.02) or negative across all edit rates\n- Logistic combiner doesn't improve over MinHash (β coefficient is small/insignificant)\n- Result: β is uninformative; focus on alternative signals (e.g., semantic embeddings, character-level features)\n\n### Partial Success (PARTIAL)\n- β-distance is significant (criterion 1 passes) but doesn't improve F1 (criterion 2 fails)\n  - Interpretation: β and Jaccard are correlated, so β doesn't add independent information\n  - Action: Still publishable—shows the limits of frequency-based signals\n- OR β improves F1 only at low edit rates (5%, 10%) but not high rates\n  - Interpretation: β captures structure that heavy edits destroy\n  - Action: Publishable with regime-bounded contribution statement\n\n---\n\n## Visualization Suggestions (Not Required, but Helpful for Interpretation)\n\n1. **Box plot**: |β_A - β_B| distributions for near-dup vs. random (shows separation)\n2. **Histogram**: Overlaid distributions of β values (shows spread, bimodality if any)\n3. **ROC curve**: True positive rate vs. false positive rate across all thresholds for β-distance classifier\n4. **Precision-Recall curve**: Precision vs. Recall across thresholds for all three variants\n5. **F1 gain by edit rate**: Bar chart showing which edit rates benefit most from SAC pre-filter\n6. **Scatter plot**: (Jaccard similarity, |β_A - β_B|) colored by ground truth (shows independence of signals)\n\n---\n\n## Summary: What the Executor Must Deliver\n\nFile: **`eval_out.json`** (required, minimally sufficient)\n- All metrics, CIs, and success criteria\n- Formatted as per the schema above\n\nOptional (but valuable for downstream paper writing):\n- Visualizations (PNG/PDF)\n- Regime-analysis narrative\n- Extended error analysis (which pairs are misclassified, why?)\n\nThe evaluator should NOT implement new methods or re-do the experiment; instead, assume the EXPERIMENT artifact provided clean data with pre-computed MinHash signatures and pair labels. The evaluator's sole job is statistical rigor and metric computation.\n", "structuredPatch": [], "originalFile": null, "userModified": false}
````

### [32] ASSISTANT · 2026-06-18 19:40:40 UTC

```
Perfect! I've created a comprehensive evaluation plan. Let me verify the output file is complete and well-formed.
```

### [33] TOOL CALL — Read · 2026-06-18 19:40:40 UTC

```
/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_plan/gen_plan_evaluation_1
```

### [34] TOOL RESULT — Read [ERROR] · 2026-06-18 19:40:40 UTC

```
Error: EISDIR: illegal operation on a directory, read '/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_plan/gen_plan_evaluation_1'
```

### [35] TOOL CALL — Glob · 2026-06-18 19:40:40 UTC

```
Pattern: "/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_plan/gen_plan_evaluation_1/*"
```

### [36] TOOL RESULT — Glob · 2026-06-18 19:40:40 UTC

```
{"filenames": [".terminal_claude_agent_struct_out.json", "EVALUATION_PLAN.md", ".repl_agent.ptylog"], "durationMs": 18, "numFiles": 3, "truncated": false}
```

### [37] ASSISTANT · 2026-06-18 19:40:44 UTC

```
Excellent! Both required files are in place. Let me verify the JSON is valid and complete:
```

### [38] TOOL CALL — Read · 2026-06-18 19:40:44 UTC

```
/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_plan/gen_plan_evaluation_1/.terminal_claude_agent_struct_out.json
```

### [39] TOOL RESULT — Read · 2026-06-18 19:40:44 UTC

```
{"type": "file_unchanged", "file": {"filePath": "/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_plan/gen_plan_evaluation_1/.terminal_claude_agent_struct_out.json"}}
```

### [40] ASSISTANT · 2026-06-18 19:41:00 UTC

```
Perfect! The evaluation plan is complete. Let me create a summary of what has been delivered:

## Plan Generation Complete

I have successfully created a **detailed, actionable evaluation plan** for the SAC+MinHash hypothesis. Here's what was delivered:

### Deliverable 1: `.terminal_claude_agent_struct_out.json` (Required Schema Output)

This JSON file contains:
- **Title**: "Evaluation Plan: SAC+MinHash Near-Duplicate Detection"
- **Summary**: Executive overview of the evaluation's scope and success criteria
- **Compute Profile**: `cpu_heavy` (appropriate for 500+ documents, ~250k pair comparisons)
- **Metrics Descriptions** (comprehensive): 
  - β-distribution analysis (Mann-Whitney U, AUC, median ratios, CIs)
  - Detector performance metrics per edit rate (precision, recall, F1, PR-AUC)
  - Comparative metrics (F1 gains, threshold optimization)
  - Validity checks (Cohen's d, bootstrap CIs, sample counts)
- **Metrics Justification**: Explains WHY each metric matters for the two core hypothesis claims:
  1. β is invariant under near-duplicate edits (structural)
  2. β improves MinHash's F1 (practical)

### Deliverable 2: `EVALUATION_PLAN.md` (Detailed Executor Guide)

A 500+ line markdown document with step-by-step instructions:

**Step 1**: Load data and compute β per document via SAC fitting
- Extract k-shingles (k=5)
- Accumulate distinct shingles left-to-right
- Fit Heaps law V(n) = K·n^β via log-linear regression
- Extract β with robustness checks

**Step 2**: Analyze β as an independent signal
- Compute |β_A - β_B| for near-dup and random pairs
- Mann-Whitney U test (target p < 0.01)
- Median ratio (target ≥ 2.0)
- AUC of β as binary classifier (target ≥ 0.70)
- Bootstrap 95% CIs and Cohen's d

**Step 3**: Implement three detector variants
- **MinHash-only baseline**: Jaccard ≥ 0.5
- **SAC pre-filter + MinHash**: Block pairs if |β_A - β_B| > δ, then apply MinHash; tune δ for optimal F1
- **Logistic combiner**: Train logistic regression on (Jaccard, |β_A - β_B|) jointly

**Step 4-5**: Compute metrics per edit rate (5%, 10%, 20%, 30%) and overall
- Precision, Recall, F1 at fixed threshold
- PR-AUC across all thresholds
- F1-max by threshold sweep
- Bootstrap CIs on all metrics

**Step 6**: Analyze regime-dependent effects
- Does β help uniformly across edit rates?
- Which detector variant wins?
- Precision vs. recall trade-off?

**Step 7**: Output final `eval_out.json` synthesizing all results

The plan also includes:
- **Implementation notes**: Python libraries (scipy.stats, sklearn), edge cases (short docs, β fit failures), threshold optimization strategy
- **Success/failure scenarios**: CONFIRM (both criteria pass), DISCONFIRM (both fail), PARTIAL (one passes—still publishable)
- **Visualization suggestions**: Box plots, ROC/PR curves, F1-by-edit-rate bar charts
- **Resource estimates**: ~30-50 seconds total runtime with CPU_heavy profile

### Key Plan Features

1. **Highly Specific**: Not "compute metrics"—instead, "for each pair, retrieve β_A, β_B from the β table, compute |β_A - β_B|, stratify by pair_type, then apply Mann-Whitney U test from scipy.stats.mannwhitneyu()"

2. **Builds on the Hypothesis**: The plan directly addresses the two claims in the hypothesis (β invariance + F1 gain) rather than generic evaluation

3. **Rigorous Statistics**: Bootstrap CIs, effect sizes (Cohen's d), stratified sampling, multiple testing of both structural and practical claims

4. **Handles Uncertainty**: Regime-dependent effects, partial success scenarios, sample-size checks, confidence intervals on all key results

5. **Executor-Ready**: Code snippets (Python), JSON output schemas, expected file naming, edge case handling, dependency assumptions

The executor can now follow this plan step-by-step without ambiguity, and will produce a comprehensive `eval_out.json` that either confirms, refutes, or partially supports the hypothesis with statistical rigor.
```
