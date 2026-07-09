# gen_plan_dataset_1 — test_idea

> Phase: `invention_loop` · round 1 · `gen_plan`
> Run: `run_Td31rGbJC_HF` — Minhash Duplicate Finder
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_plan_dataset_1` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-06-18 19:38:26 UTC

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
You are expanding an artifact direction of type: DATASET

DATASET
Collect, prepare, and merge datasets for experiments and analysis.
Runtime: Python 3.12, UV, isolated workspace.
Tools: Full shell/Python/filesystem access, the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text), and other skills.
Skills: aii-hf-datasets (HuggingFace Hub — ML datasets, many UCI/OpenML/Kaggle mirrors), aii-owid-datasets (Our World in Data — global statistics), aii-json (schema validation). Also any Python source (sklearn.datasets, openml, direct URLs, APIs) — must verify within 300MB limit.
Capabilities: Search, acquire, transform, combine, and standardize data from any available source.
Deps: REQUIRED none | OPTIONAL RESEARCH for guidance on what data to collect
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

The dataset executor has 6h total (including writing code, debugging, testing, and fixing errors).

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

id: dataset_iter1_dir1
type: dataset
objective: >-
  Create a reproducible 500+ document pair benchmark with real news articles and controlled synthetic near-duplicates at multiple
  edit rates
approach: >-
  Acquire 200-300 real news articles (≥200 tokens each) from CC-News or WikiText-103. For each article, generate 2-3 synthetic
  near-duplicate variants via: random word substitution at 5%, 10%, 20%, 30% rates, sentence reordering, and paragraph insertion/deletion.
  Create equal-size set of random non-duplicate pairs (unrelated articles of similar length). Standardize to JSON schema with
  fields: doc_a, doc_b, label (dup/random), edit_type, edit_rate, len_a_tokens, len_b_tokens, pair_id, fold. Validate: ≥500
  total pairs, ≥200 tokens per doc, balanced dup/random split. Produce data_out.json with full dataset and data_preview.json
  with sample pairs.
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

DATASET executor scope:
  Output: data_out.json with rows of {input, output, metadata_fold, ...} — raw data only, no derived computations
  DOES: Download/generate datasets, analyze candidates to pick the best ones, standardize to JSON schema (features, labels, folds, metadata), validate schema, split into full/mini/preview
  DOES NOT: Run experiments, train models, compute derived statistics (PID/MI/correlations/synergy matrices) as final output
  If you need to COMPUTE something from data (synergy matrices, MI scores, timing benchmarks), use an EXPERIMENT artifact instead
</artifact_executor_scope>

<artifact_planning_rules>
DATASET:
- Plan for REAL third-party datasets (HuggingFace, Kaggle, direct-download URLs) — downloadable within time and size constraints
- Describe dataset criteria (domain, size, format) — executors find exact sources, but you can suggest candidates or search directions
- ALWAYS prefer real datasets over synthetic. Synthetic is a LAST RESORT only when no suitable real data exists
</artifact_planning_rules>

<compute_profiles>
Choose the compute profile this artifact needs for execution.
Available profiles for dataset artifacts:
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
  "description": "Plan for a DATASET artifact.",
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
    "ideal_dataset_criteria": {
      "description": "What makes an ideal dataset for this purpose - size, format, content requirements",
      "title": "Ideal Dataset Criteria",
      "type": "string"
    },
    "dataset_search_plan": {
      "description": "Step-by-step plan for finding/creating this dataset - sources to check, fallback options",
      "title": "Dataset Search Plan",
      "type": "string"
    },
    "target_num_datasets": {
      "description": "How many individual datasets should be delivered. Count each dataset separately, not collections \u2014 a benchmark suite of N datasets counts as N. This controls how broadly the executor searches, so setting it too low will under-collect.",
      "title": "Target Num Datasets",
      "type": "integer"
    }
  },
  "required": [
    "title",
    "ideal_dataset_criteria",
    "dataset_search_plan",
    "target_num_datasets"
  ],
  "title": "DatasetPlan",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `./.terminal_claude_agent_struct_out.json`.
````

### [2] HUMAN-USER prompt · 2026-06-18 19:38:26 UTC

```
Develop a lightweight MinHash-based near-duplicate text detector and evaluate precision/recall on a small benchmark.
```

### [3] SKILL-INPUT — aii-web-tools · 2026-06-18 19:38:38 UTC

The agent loaded the **aii-web-tools** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-web-tools
description: "Web research toolkit: web search (Serper/Google), web page fetch as markdown (HTML and PDF), and regex grep over full page/PDF text. Use whenever a task needs to search the web, read a page, mine a paper/PDF, verify citations, or extract exact quotes, numbers, or methodology from a URL."
---

## Web tools

You have three web capabilities: **search**, **fetch**, and **grep** (exact
regex extraction over a full page or PDF).

**Pick where they come from, in this order:**

1. **If you have built-in `WebSearch` / `WebFetch` tools, PREFER those over the
   scripts below.** They may be **deferred tools** (listed by name but with
   schemas not yet loaded) — if so, call `ToolSearch("select:WebSearch,WebFetch")`
   ONCE to load them, then use them normally. Do not skip them just because they
   need that one extra load step; they are the preferred path. Pair them with the
   `aii_web_tools__fetch_grep` script below when you need exact text / numbers /
   methodology that a summary would miss, or when reading a PDF.
2. **Only if you have NO built-in `WebSearch` / `WebFetch`** (e.g. the OpenHands
   backend), use the scripts in this skill (below). They are our own
   implementations — Serper.dev for search, html2text + PyMuPDF for fetch, and
   regex grep over the full document text. They work without any built-in web
   tools.

Workflow either way: **search** (discover) → **fetch** (read for the gist) →
**grep** (pull exact details / read PDFs).

---

## Running the scripts

Run every script with the skill's pre-provisioned interpreter (it already has
`requests`, `html2text`, `pymupdf`, `python-dotenv`). Set `PY` once:

```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

### 1. Search the web (Serper.dev / Google)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_search.py" --query "neuro-symbolic FOL translation LLM" --max-results 10
```

Returns ranked title / URL / snippet lines. Use it first to scan the
landscape; snippets are for discovery only — fetch a page before judging it.

### 2. Fetch a page as markdown (HTML or PDF)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_fetch.py" fetch --url "https://arxiv.org/abs/2303.11366" --max-chars 10000
```

`--max-chars` caps output (default 10000); `--char-offset N` pages further in.
Handles PDFs transparently via PyMuPDF.

### 3. Grep a page or PDF (exact regex extraction)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_fetch.py" grep --url "https://arxiv.org/pdf/2303.11366" --pattern "verbal reinforcement" --max-matches 20 --context-chars 200
```

Returns only the matching sections with surrounding context — the right tool
for exact numbers, table values, methodology, or long PDFs where a summary
would lose the detail. `-i` for case-insensitive.

**Parallelize** independent searches/fetches in one turn; only sequence a
fetch after the search that produced its URL.

---

## Notes

- The scripts call our ability server. If a script prints
  `Ability service not available`, the server is down — say so rather than
  silently improvising a different search method.
- Do **not** hand-roll your own `requests`/scraping for search when these
  tools are available: Serper returns clean Google results and the fetch/grep
  scripts already handle HTML, PDFs, and encoding.
````
