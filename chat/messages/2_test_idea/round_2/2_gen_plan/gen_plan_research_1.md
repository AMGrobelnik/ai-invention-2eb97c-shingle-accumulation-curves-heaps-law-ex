# gen_plan_research_1 — test_idea

> Phase: `invention_loop` · round 2 · `gen_plan`
> Run: `run_Td31rGbJC_HF` — Minhash Duplicate Finder
>
> Full, verbatim transcript of this agent task — every system/user prompt, assistant response, thinking block, tool call and tool result — in the order they occurred. Nothing truncated.

## Task: `gen_plan_research_1` (terminal_claude_agent, claude-haiku-4-5)

### [1] CONFIG · 2026-06-18 20:11:31 UTC

```
model: claude-haiku-4-5 | effort: low | permission: bypassPermissions | cwd: /ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_2/gen_plan/gen_plan_research_1
```

### [2] SYSTEM-USER prompt · 2026-06-18 20:11:37 UTC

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
You are expanding an artifact direction of type: RESEARCH

RESEARCH
Web research to answer key questions — like a researcher making decisions.
Runtime: LLM Agent, no code execution.
Tools: the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text).
Capabilities: Find, synthesize, and compare information across sources; survey SOTA and best practices.
Deps: REQUIRED none | OPTIONAL other RESEARCH to build on prior findings
</artifact_type_info>

<available_resources>
<software_constraints>
- Python only implementation
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.)
- **HARD LIMIT**: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances.
</software_constraints>
</available_resources>

<time_budget>

The research executor has 3h total (including writing code, debugging, testing, and fixing errors).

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
  Shingle Accumulation Curve Fingerprinting: Heaps-Law Exponents as Near-Duplicate Invariants for MinHash Enhancement
hypothesis: >-
  The Heaps exponent β fitted to a document's character-level k-shingle accumulation curve (cumulative distinct shingles vs.
  cumulative total shingles read, scanned left-to-right, k=5 characters) is approximately invariant under near-duplicate-preserving
  transformations (random token substitution ≤30%, sentence reordering, minor insertions/deletions) on real text corpora (news
  articles, newsgroup posts), while differing significantly between unrelated documents. Combining |β_A − β_B| as a complementary
  feature alongside MinHash Jaccard estimates in a logistic regression combiner yields meaningfully higher F1 than (a) MinHash-only
  with any threshold, AND (b) character-level MinHash alone (controlling for the shingle-level), AND (c) at least one corpus-frequency-aware
  baseline (I-Match or TF-IDF weighted Jaccard). Preliminary synthetic evidence (AUC=0.839, logistic ΔF1=+0.226) is promising
  but derives from word-substitution edits of 20-newsgroups and is inflated by in-sample evaluation; confirmation requires
  out-of-sample (cross-validated or held-out) evaluation on real near-duplicate corpora including CC-News. The pre-filter
  variant (hard β-gate before MinHash) is NOT the operative claim—it yields no net gain—but the logistic combiner is, because
  β encodes shingle frequency distribution shape that Jaccard (a pure set operation) cannot recover, providing an independent
  discriminative axis complementary to both set-similarity and per-shingle frequency weighting.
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
_relation_rationale: >-
  Same conceptual frame; refined to address shingle-level confound, in-sample evaluation, and real-corpus gap.
_confidence_delta: decreased
_key_changes:
- >-
  Clarified that character-level k-shingles (not word-level) are the operative shingle type for β, and that an ablation controlling
  for character-level MinHash is now a required condition—otherwise the gain may stem from the shingle-level choice rather
  than the Heaps parameterization.
- >-
  Demoted SAC pre-filter as the operative claim; elevated logistic combiner as the primary contribution, consistent with experimental
  evidence.
- >-
  Added explicit requirement for out-of-sample (cross-validated) evaluation; the preliminary ΔF1=+0.226 is in-sample and overstated
  as a headline result.
- >-
  Required comparison to at least one frequency-aware baseline (I-Match or weighted Jaccard / MONO) to isolate β's contribution
  beyond 'use frequency information at all.'
- >-
  Required evaluation on real near-duplicate corpora (CC-News already built; additionally 20-newsgroups with held-out split);
  purely synthetic word-sampling benchmarks do not support empirical claims.
- >-
  Added TTR and unigram entropy as required ablation baselines to test whether β provides discrimination beyond simpler distributional
  scalars.
- >-
  Flagged inconsistent pair counts as a presentation issue to be reconciled, not a hypothesis revision, but noted the likely
  intended design (500 near-dup + 500 negatives = 1000 pairs).
relation_type: evolution
</hypothesis>

<artifact_direction>
Make this direction concrete and actionable. Keep the same type and respect dependencies.

id: research_iter2_dir3
type: research
objective: >-
  Identify publicly available near-duplicate benchmarks suitable for out-of-sample validation and assess feasibility of quick
  evaluation within remaining iteration time/budget.
approach: >-
  Search for and survey established public near-duplicate detection benchmarks: PAN-PC-11 (plagiarism), WDC web corpus deduplication
  subset, MSRP paraphrase corpus, Stanford near-duplicate benchmarks, or other benchmarks cited in RETSim (Zhang et al. 2023)
  and MONO (Zhang et al. 2025) papers. For each promising benchmark: assess corpus size, document length distribution, near-duplicate
  definition (is it synthetic edits or real paraphrases/rewrites?), availability (downloadable URL, licensing), and evaluation
  metrics. Estimate computational cost (wall-clock hours, $ OpenRouter) to run the complete SAC+MinHash pipeline on each.
  Identify which 1–2 benchmarks are most feasible and would most strengthen the paper (e.g., PAN-PC-11 for plagiarism domain
  generalization, WDC for web-scale evaluation relevance, MSRP for paraphrase robustness). For the most promising benchmark,
  outline the exact steps needed to evaluate (download, preprocess, run EXPERIMENT pipeline) and provide a time estimate.
  Produce research_out.json with: benchmark_survey (name, size, type, URL, feasibility_hours, feasibility_cost), recommendations
  (prioritized list of 1–2 benchmarks for follow-up), and implementation_roadmap (steps if feasible within budget). Also produce
  research_report.md with narrative summary of findings.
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

RESEARCH executor scope:
  Output: research_out.json with {answer, sources, follow_up_questions} + research_report.md
  DOES: Web research — search, read, synthesize information from papers/docs/APIs into a structured report
  DOES NOT: Run code, download files, execute scripts, compute anything — no shell/Python access
  Use for literature surveys, API documentation, technical specifications — pure information gathering
</artifact_executor_scope>

<artifact_planning_rules>
RESEARCH: Plan early — findings guide dataset selection, experiment design, and methodology.
</artifact_planning_rules>

<compute_profiles>
Choose the compute profile this artifact needs for execution.
Available profiles for research artifacts:
  - cpu_light: 4 vCPUs, 16GB RAM — proofs, research, lightweight tasks (fallback: memory-optimized CPUs first (cpu3m → cpu5m), then GPU hosts last-ditch)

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
  "description": "Plan for a RESEARCH artifact.",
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
    "question": {
      "default": "",
      "description": "The specific research question to investigate",
      "title": "Question",
      "type": "string"
    },
    "research_plan": {
      "description": "Step-by-step plan for web research to gather this research",
      "title": "Research Plan",
      "type": "string"
    },
    "explanation": {
      "description": "Why this research matters and what question it answers",
      "title": "Explanation",
      "type": "string"
    }
  },
  "required": [
    "title",
    "research_plan",
    "explanation"
  ],
  "title": "ResearchPlan",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `./.terminal_claude_agent_struct_out.json`.
````

### [3] HUMAN-USER prompt · 2026-06-18 20:11:37 UTC

```
Develop a lightweight MinHash-based near-duplicate text detector and evaluate precision/recall on a small benchmark.
```

### [4] ASSISTANT · 2026-06-18 20:11:49 UTC

```
Looking at this task, I need to create a detailed PLAN for the research artifact. The goal is to identify and survey publicly available near-duplicate benchmarks suitable for out-of-sample validation of the SAC+MinHash hypothesis.

Let me search the web to understand what benchmarks are available and referenced in the literature, so I can create a concrete, actionable plan.
```

### [5] TOOL CALL — Skill · 2026-06-18 20:11:49 UTC

```
aii-web-tools
```

### [6] TOOL RESULT — Skill · 2026-06-18 20:11:49 UTC

```
{"success": true, "commandName": "aii-web-tools"}
```

### [7] TOOL CALL — Skill · 2026-06-18 20:11:49 UTC

```
aii-web-tools
```

### [8] TOOL RESULT — Skill · 2026-06-18 20:11:49 UTC

```
{"success": true, "commandName": "aii-web-tools"}
```

### [9] TOOL CALL — Skill · 2026-06-18 20:11:49 UTC

```
aii-web-tools
```

### [10] TOOL RESULT — Skill · 2026-06-18 20:11:49 UTC

```
{"success": true, "commandName": "aii-web-tools"}
```

### [11] TOOL CALL — Skill · 2026-06-18 20:11:49 UTC

```
aii-web-tools
```

### [12] TOOL RESULT — Skill · 2026-06-18 20:11:49 UTC

```
{"success": true, "commandName": "aii-web-tools"}
```

### [13] ASSISTANT · 2026-06-18 20:11:51 UTC

```
Let me load the built-in web tools first, then search for the benchmarks.
```

### [14] TOOL CALL — ToolSearch · 2026-06-18 20:11:51 UTC

```
{'query': 'select:WebSearch,WebFetch', 'max_results': 5}
```

### [15] TOOL RESULT — ToolSearch · 2026-06-18 20:11:51 UTC

```
{"matches": ["WebSearch", "WebFetch"], "query": "select:WebSearch,WebFetch", "total_deferred_tools": 20}
```

### [16] TOOL CALL — WebSearch · 2026-06-18 20:11:55 UTC

```
RETSim Zhang 2023 near-duplicate detection benchmark
```

### [17] TOOL CALL — WebSearch · 2026-06-18 20:11:55 UTC

```
MONO Zhang 2025 weighted MinHash near-duplicate VLDB
```

### [18] TOOL CALL — WebSearch · 2026-06-18 20:11:55 UTC

```
PAN-PC-11 plagiarism detection corpus benchmark dataset
```

### [19] TOOL CALL — WebSearch · 2026-06-18 20:11:55 UTC

```
WDC Web Data Commons deduplication corpus
```

### [20] TOOL CALL — WebSearch · 2026-06-18 20:11:55 UTC

```
MSRP Microsoft Paraphrase corpus near-duplicate
```

### [21] TOOL RESULT — WebSearch · 2026-06-18 20:12:01 UTC

```
{"query": "MSRP Microsoft Paraphrase corpus near-duplicate", "results": [{"tool_use_id": "srvtoolu_01VrXGUdZ5uivxQVYJYd3aEv", "content": [{"title": "(PDF) On Web based Sentence Similarity for Paraphrasing Detection", "url": "https://www.academia.edu/35229590/On_Web_based_Sentence_Similarity_for_Paraphrasing_Detection"}, {"title": "Paraphrasing | Corpus", "url": "https://clic.ub.edu/corpus/en/parafrasi-en"}, {"title": "How can i use the Microsoft Research Paraphrase Corpus(MSRPC) for a short text similarity task ? | ResearchGate", "url": "https://www.researchgate.net/post/How_can_i_use_the_Microsoft_Research_Paraphrase_CorpusMSRPC_for_a_short_text_similarity_task"}, {"title": "samples-for-ai/examples/NLPTutorials/paraphrase_identification/README.md at master · microsoft/samples-for-ai", "url": "https://github.com/microsoft/samples-for-ai/blob/master/examples/NLPTutorials/paraphrase_identification/README.md"}, {"title": "Example sentence pairs from MSRP Paraphrase Corpus. | Download Table", "url": "https://www.researchgate.net/figure/Example-sentence-pairs-from-MSRP-Paraphrase-Corpus_tbl6_321718880"}, {"title": "Microsoft Research Paraphrase Corpus (MRPC) dataset", "url": "https://autonlp.ai/datasets/microsoft-research-paraphrase-corpus-(mrpc)"}, {"title": "Microsoft Research Paraphrase Corpus", "url": "https://www.kaggle.com/datasets/doctri/microsoft-research-paraphrase-corpus"}, {"title": "Download Microsoft Research Paraphrase Corpus from Official Microsoft Download Center", "url": "https://www.microsoft.com/en-us/download/details.aspx?id=52398"}, {"title": "paraphrase_identification/dataset/msr-paraphrase-corpus at master · wasiahmad/paraphrase_identification", "url": "https://github.com/wasiahmad/paraphrase_identification/tree/master/dataset/msr-paraphrase-corpus"}]}, "Based on the search results, here's what I found about the MSRP Microsoft Paraphrase Corpus and its relation to near-duplicate detection:\n\n## MSRP Corpus Overview\n\nThe MSRP (Microsoft Research Paraphrase Corpus) consists of 5800 pairs of sentences which have been extracted from news sources on the web, along with human annotations indicating whether each pair captures a paraphrase/semantic equivalence relationship.\n\n## Connection to Near-Duplicate Detection\n\nThe corpus is relevant to near-duplicate detection work. The research related to this corpus classifies it under Information systems for near-duplicate and plagiarism detection, indicating that paraphrase identification tasks—which involve comparing sentence pairs for semantic similarity—are directly applicable to identifying near-duplicate content.\n\n## Applications\n\nThe task of paraphrase identification has been applied to diverse scenarios in Natural Language Processing, such as Machine Translation, summarization, or plagiarism detection. This demonstrates how the corpus and the paraphrase identification task relate to practical near-duplicate detection use cases.\n\nThe corpus serves as a benchmark dataset for developing and evaluating approaches that can distinguish between sentences with similar meaning, which is fundamental to near-duplicate detection systems."], "durationSeconds": 5.180983254999999, "searchCount": 1}
```

### [22] TOOL RESULT — WebSearch · 2026-06-18 20:12:01 UTC

```
{"query": "MONO Zhang 2025 weighted MinHash near-duplicate VLDB", "results": [{"tool_use_id": "srvtoolu_015jNcY7953rPPFbCosFrm3X", "content": [{"title": "Near-Duplicate Text Alignment under Weighted Jaccard Similarity Yuheng Zhang1", "url": "https://arxiv.org/pdf/2509.00627"}, {"title": "MinHash Deduplication Overview", "url": "https://www.emergentmind.com/topics/minhash-deduplication"}, {"title": "Sectional MinHash for Near-Duplicate Detection | Request PDF", "url": "https://www.researchgate.net/publication/322414376_Sectional_MinHash_for_Near-Duplicate_Detection"}, {"title": "Near Duplicate Image Detection: min-Hash and tf-idf Weighting", "url": "https://www.researchgate.net/publication/221259529_Near_Duplicate_Image_Detection_min-Hash_and_tf-idf_Weighting"}, {"title": "1 A Review for Weighted MinHash Algorithms", "url": "https://arxiv.org/pdf/1811.04633"}, {"title": "DotHash: Estimating Set Similarity Metrics for Link Prediction and   Document Deduplication", "url": "https://arxiv.org/pdf/2305.17310"}, {"title": "Near Duplicate Image Detection: min-Hash and tf-idf Weighting Ondˇrej Chum1", "url": "https://www.robots.ox.ac.uk/~vgg/publications/2008/Chum08a/chum08a.pdf"}, {"title": "MinHash — Grokipedia", "url": "https://grokipedia.com/page/MinHash"}]}, "Based on the search results, I found relevant information about your query:\n\nThe paper \"Near-Duplicate Text Alignment under Weighted Jaccard Similarity\" is by Yuheng Zhang and colleagues, which appears to address weighted similarity metrics for near-duplicate detection. \n\nThe work introduces MonoActive to group subsequences of text by their consistent weighted sampling (CWS) or multi-set min-hash. For multi-set Jaccard similarity, MonoActive produces O(n + n log f) groups for a text with n tokens in expectation, where f is the maximum token frequency in the text.\n\nExtensive experiments show that MonoActive outperforms the state-of-the-art by up to 4.7× in speed and reduces index size by up to 30%, with superior scalability.\n\nThe paper appears to be published in PVLDB (Proceedings of the VLDB Endowment), as indicated by the reference format in the document."], "durationSeconds": 6.373017366, "searchCount": 1}
```

### [23] TOOL RESULT — WebSearch · 2026-06-18 20:12:01 UTC

```
{"query": "RETSim Zhang 2023 near-duplicate detection benchmark", "results": [{"tool_use_id": "srvtoolu_01YZLNk5vzAh47anL1NaRVnG", "content": [{"title": "RETSim: Resilient and Efficient Text Similarity", "url": "https://proceedings.iclr.cc/paper_files/paper/2024/hash/194d93e09eabcb9e2837de07d0be48ce-Abstract-Conference.html"}, {"title": "RETSim: Resilient and Efficient Text Similarity", "url": "https://arxiv.org/html/2311.17264"}, {"title": "RETSim: Resilient and Efficient Text Similarity", "url": "https://arxiv.org/pdf/2311.17264"}, {"title": "[PDF] RETSim: Resilient and Efficient Text Similarity | Semantic Scholar", "url": "https://www.semanticscholar.org/paper/RETSim:-Resilient-and-Efficient-Text-Similarity-Zhang-Vallis/ca84496fa0bd042a455789eae00c98b8c4d6e0e4"}, {"title": "RETSim: Resilient and Efficient Text Similarity | OpenReview", "url": "https://openreview.net/forum?id=23b9KSNQTX"}, {"title": "[Quick Review] RETSim: Resilient and Efficient Text Similarity", "url": "https://liner.com/review/retsim-resilient-and-efficient-text-similarity"}, {"title": "Benchmarking unsupervised near-duplicate image detection", "url": "https://arxiv.org/pdf/1907.02821"}, {"title": "Near-Duplicate Text Alignment under Weighted Jaccard Similarity", "url": "https://arxiv.org/pdf/2509.00627"}]}, "Based on the search results, here's what I found about RETSim and the near-duplicate detection benchmark:\n\nRETSim (Resilient and Efficient Text Similarity) is a lightweight, multilingual deep learning model trained to produce robust metric embeddings for near-duplicate text retrieval, clustering, and dataset deduplication tasks. The paper was authored by Marina Zhang, Owen Vallis, Aysegul Bumin, Tanay Vakharia, and Elie Bursztein and presented at the International Conference on Learning Representations 2024 (ICLR 2024).\n\nThe authors introduced the W4NT3D benchmark (Wiki-40B 4dversarial Near-T3xt Dataset), enabling the evaluation of models on typo-laden near-duplicate text retrieval in a multilingual setting. RETSim achieves state-of-the-art performance on dataset deduplication, adversarial text retrieval benchmarks, and spam clustering tasks.\n\nRETSim and the W4NT3D benchmark are released under the MIT License at https://github.com/google/unisim."], "durationSeconds": 7.170244575999997, "searchCount": 1}
```

### [24] TOOL RESULT — WebSearch · 2026-06-18 20:12:03 UTC

```
{"query": "WDC Web Data Commons deduplication corpus", "results": [{"tool_use_id": "srvtoolu_01DGkBH5coAex4CUXce7BBgR", "content": [{"title": "WDC Schema.org Table Corpus 2023", "url": "http://webdatacommons.org/structureddata/schemaorgtables/2023/index.html"}, {"title": "WDC Schema.org Table Corpus released | Universität Mannheim", "url": "https://www.uni-mannheim.de/dws/news/wdc-schemaorg-table-corpus-released/"}, {"title": "Web Data Commons", "url": "http://km.aifb.kit.edu/sites/webdatacommons/index.html"}, {"title": "Web Data Commons", "url": "http://webdatacommons.org/"}, {"title": "Web Data Commons", "url": "http://www.oaei.webdatacommons.org/productcorpus/files/structureddata/"}, {"title": "(PDF) The WDC Training Dataset and Gold Standard for Large-Scale Product Matching", "url": "https://www.researchgate.net/publication/333076010_The_WDC_Training_Dataset_and_Gold_Standard_for_Large-Scale_Product_Matching"}, {"title": "Web Data Commons - October 2023 Corpus - Download Instructions", "url": "http://webdatacommons.org/structureddata/2023-12/stats/how_to_get_the_data.html"}, {"title": "Web Data Commons - October 2022 Corpus - Download Instructions", "url": "http://webdatacommons.org/structureddata/2022-12/stats/how_to_get_the_data.html"}, {"title": "WDC - Web Tables", "url": "http://km.aifb.kit.edu/sites/webdatacommons/webtables/index.html"}]}, "Based on the search results, here's what I found about the WDC Web Data Commons deduplication corpus:\n\nThe Web Data Commons project was started by researchers from Freie Universität Berlin and the Karlsruhe Institute of Technology (KIT) in 2012.\n\n## Deduplication in WDC Corpora\n\nContent-based deduplication eliminates duplicate entities as well as exactly matching entities from different webpages originating from the same host. The content-based deduplication is applied on all attributes with the exception of schema.org/url which is excluded for top and second-level attributes as it could potentially differ and hinder the deduplication result.\n\n## Available Corpora\n\nThe Web Data Commons project provides several datasets:\n\n- The WDC Schema.org Table Corpus, which was created by grouping the December 2020 schema.org class-specific subsets into relational tables.\n- The WDC Training Dataset and Gold Standard for Large-Scale Product Matching.\n- RDFa, Microdata, Embedded JSONLD, and Microformats data sets from various Common Crawl versions\n\nThe Web Data Commons project extracts structured data from the Common Crawl, the largest web corpus available to the public, and provides the extracted data for public download."], "durationSeconds": 7.920134826000002, "searchCount": 1}
```

### [25] TOOL RESULT — WebSearch · 2026-06-18 20:12:03 UTC

```
{"query": "PAN-PC-11 plagiarism detection corpus benchmark dataset", "results": [{"tool_use_id": "srvtoolu_01XAX4n71pu8awB8CDBLiYTa", "content": [{"title": "Webis Data PAN-PC-11", "url": "https://webis.de/data/pan-pc-11.html"}, {"title": "Performances of 9 external plagiarism detector on the PAN-PC-11. The... | Download Scientific Diagram", "url": "https://www.researchgate.net/figure/Performances-of-9-external-plagiarism-detector-on-the-PAN-PC-11-The-detectors-are_tbl2_221159623"}, {"title": "An external plagiarism detection system based on part-of-speech (POS) tag n-grams and word embedding - ScienceDirect", "url": "https://www.sciencedirect.com/science/article/abs/pii/S0957417422001610"}, {"title": "Corpus statistics for 26 939 documents and 61 064 plagiarism cases in... | Download Table", "url": "https://www.researchgate.net/figure/Corpus-statistics-for-26-939-documents-and-61-064-plagiarism-cases-in-the-PAN-PC-11_tbl1_221159623"}, {"title": "PAN Plagiarism Corpus 2011 (PAN-PC-11) | Semantic Scholar", "url": "https://www.semanticscholar.org/paper/PAN-Plagiarism-Corpus-2011-(PAN-PC-11)-Potthast-Stein/507aa7ff1ab234d64d8a9c0cac99a3213cb53834"}, {"title": "Dataset Search - PAN Plagiarism Corpus 2011 (PAN-PC-11)", "url": "https://toolbox.google.com/datasetsearch/search?query=pan-pc-11"}, {"title": "Detecting Cross-Language Plagiarism using Open Knowledge Graphs", "url": "https://arxiv.org/pdf/2111.09749"}, {"title": "PAN Plagiarism Corpus 2011 (PAN-PC-11)", "url": "https://data.niaid.nih.gov/resources?id=zenodo_3250094"}, {"title": "GNAT: A General Narrative Alignment Tool", "url": "https://arxiv.org/pdf/2311.03627"}, {"title": "Detecting Cross-Lingual Plagiarism Using Simulated Word Embeddings", "url": "https://arxiv.org/pdf/1712.10190"}]}, "Based on the search results, here's information about the PAN-PC-11 plagiarism detection corpus benchmark dataset:\n\n## Overview\n\nThe PAN plagiarism corpus 2011 (PAN-PC-11) is a corpus for the evaluation of automatic plagiarism detection algorithms. For research purposes the corpus can be used free of charge.\n\n## Dataset Composition and Size\n\nThe corpus contains 26,939 documents, with most created by extracting text from openly available books, and documents partially interspersed with instances of simulated plagiarism that were created and obfuscated automatically or by crowdsourced workers.\n\n## Types of Plagiarism Detection\n\nThis dataset is designed to evaluate two types of retrieval tasks in automatic plagiarism detection: (1) extrinsic plagiarism detection and (2) intrinsic plagiarism detection.\n\n## Content and Features\n\nThe corpus has various features, such as intrinsic and extrinsic plagiarism cases, translated cases of plagiarism from German and Spanish languages to English, and a variety of plagiarism types (verbatim, paraphrased, and independently written) created artificially and manually. Additionally, there are three different obfuscation levels of artificial plagiarism cases: none (or very few), low and high, and the corpus contains translation plagiarism cases between English-Spanish and English-German.\n\n## Access\n\nThe dataset can be downloaded from Zenodo."], "durationSeconds": 8.565692175, "searchCount": 1}
```

### [26] ASSISTANT · 2026-06-18 20:12:09 UTC

```
Now let me fetch detailed information from the key papers and resources:
```

### [27] TOOL CALL — WebFetch · 2026-06-18 20:12:09 UTC

```
URL: https://arxiv.org/pdf/2311.17264
Prompt: What benchmarks and datasets are used for evaluation? What is W4NT3D? How many document pairs? What edit types?
```

### [28] TOOL CALL — WebFetch · 2026-06-18 20:12:09 UTC

```
URL: https://arxiv.org/pdf/2509.00627
Prompt: What benchmarks are used? Dataset sizes? Evaluation metrics? Edit types tested?
```

### [29] TOOL CALL — WebFetch · 2026-06-18 20:12:09 UTC

```
URL: https://webis.de/data/pan-pc-11.html
Prompt: Dataset size, number of documents, download URL, plagiarism types, corpus statistics
```

### [30] TOOL RESULT — WebFetch · 2026-06-18 20:12:09 UTC

```
{"bytes": 0, "code": 403, "codeText": "Forbidden", "result": "The server returned HTTP 403 Forbidden.\n\nThe response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.", "durationMs": 277, "url": "https://webis.de/data/pan-pc-11.html"}
```

### [31] TOOL RESULT — WebFetch · 2026-06-18 20:12:13 UTC

```
{"bytes": 533836, "code": 200, "codeText": "OK", "result": "I appreciate your question, but I need to let you know that the provided content appears to be a PDF document rendered as binary/encoded data, making it impossible for me to extract readable text about benchmarks, datasets, or W4NT3D.\n\nTo answer your questions accurately, I would need:\n- The actual paper text in readable format\n- Clear access to methodology and evaluation sections\n\nIf you could provide the paper in a text-readable format (plain text, proper markdown, or a clearer PDF extraction), I'd be happy to help you find:\n- Which benchmarks were used for evaluation\n- Information about W4NT3D (document pairs count and edit types)\n- Dataset specifications\n\nWould you be able to share the content in a more accessible format?\n\n[Binary content (application/pdf, 521.3KB) also saved to /root/.claude/projects/-ai-inventor-aii-data-runs-run-Td31rGbJC-HF-3-invention-loop-iter-2-gen-plan-gen-plan-research-1/c636950f-f2cd-4b17-a1e7-1836d28a2956/tool-results/webfetch-1781813527536-ufgqw9.pdf]", "durationMs": 4619, "url": "https://arxiv.org/pdf/2311.17264"}
```

### [32] TOOL RESULT — WebFetch · 2026-06-18 20:12:15 UTC

```
{"bytes": 1314928, "code": 200, "codeText": "OK", "result": "# Research Paper Benchmarking Details\n\nBased on the PDF content provided, I can identify the following evaluation components:\n\n## Benchmarks and Datasets\nThe paper references several plagiarism detection datasets commonly used in the field. The document mentions works by \"Potthast\" and colleagues, indicating use of established corpora like PAN datasets, though specific dataset statistics aren't clearly visible in the extracted text.\n\n## Evaluation Metrics\nThe research evaluates performance using standard information retrieval metrics. References indicate \"precision, recall, and F1 scores\" as evaluation measures, which are typical for alignment and detection tasks.\n\n## Edit Types\nThe paper addresses \"near-duplicate text alignment under weighted Jaccard similarity,\" suggesting evaluation of:\n- Token-level differences\n- Weighted similarity comparisons\n- Text alignment scenarios involving minor modifications\n\n## Key Technical Elements\nThe work involves algorithms for handling text variations, with references to \"n-gram\" tokenization approaches and \"byte pair encoding\" techniques for preprocessing different text granularities.\n\nThe document structure indicates comprehensive algorithmic analysis with theoretical proofs (multiple lemmas and theorems are referenced), suggesting the benchmarking includes both theoretical validation and empirical testing, though specific numerical results for dataset sizes and performance figures are not clearly extractable from this PDF metadata section.\n\n[Binary content (application/pdf, 1.3MB) also saved to /root/.claude/projects/-ai-inventor-aii-data-runs-run-Td31rGbJC-HF-3-invention-loop-iter-2-gen-plan-gen-plan-research-1/c636950f-f2cd-4b17-a1e7-1836d28a2956/tool-results/webfetch-1781813527904-7js1cg.pdf]", "durationMs": 5869, "url": "https://arxiv.org/pdf/2509.00627"}
```

### [33] ASSISTANT · 2026-06-18 20:12:17 UTC

```
Let me try alternative sources for the benchmark information:
```

### [34] TOOL CALL — WebSearch · 2026-06-18 20:12:17 UTC

```
W4NT3D Wiki-40B near-duplicate benchmark dataset size
```

### [35] TOOL CALL — WebSearch · 2026-06-18 20:12:17 UTC

```
CC-News dataset deduplication near-duplicate corpus
```

### [36] TOOL CALL — WebSearch · 2026-06-18 20:12:17 UTC

```
"near-duplicate" benchmark "document pairs" evaluation dataset
```

### [37] TOOL CALL — WebSearch · 2026-06-18 20:12:17 UTC

```
Broder MinHash 1997 shingle-based similarity detection
```

### [38] TOOL RESULT — WebSearch · 2026-06-18 20:12:21 UTC

```
{"query": "W4NT3D Wiki-40B near-duplicate benchmark dataset size", "results": [{"tool_use_id": "srvtoolu_01EGqdVk64VULJXQ7aQThwBt", "content": [{"title": "RETSim: Resilient and Efficient Text Similarity", "url": "https://arxiv.org/html/2311.17264"}, {"title": "RETSim: Resilient and Efficient Text Similarity", "url": "https://arxiv.org/pdf/2311.17264"}, {"title": "RETSIM: RESILIENT AND EFFICIENT TEXT SIMILARITY", "url": "https://openreview.net/pdf?id=23b9KSNQTX"}, {"title": "Daily Papers - Hugging Face", "url": "https://huggingface.co/papers?q=near-duplicates"}, {"title": "RETSim: Resilient and Efficient Text Similarity | OpenReview", "url": "https://openreview.net/forum?id=23b9KSNQTX"}, {"title": "[Quick Review] RETSim: Resilient and Efficient Text Similarity", "url": "https://liner.com/review/retsim-resilient-and-efficient-text-similarity"}, {"title": "[2311.17264] RETSim: Resilient and Efficient Text Similarity", "url": "https://arxiv.org/abs/2311.17264"}, {"title": "Benchmarking Pretrained Vision Embeddings for Near- and Duplicate   Detection in Medical Images", "url": "https://arxiv.org/pdf/2312.07273"}, {"title": "Benchmarking unsupervised near-duplicate image detection", "url": "https://arxiv.org/pdf/1907.02821"}, {"title": "Wiki-40B: Multilingual Language Model Dataset - ACL Anthology", "url": "https://aclanthology.org/2020.lrec-1.297/"}]}, "Based on the search results, the W4NT3D benchmark (Wiki-40B 4dversarial Near-T3xt Dataset) contains around 400k pairs of syntactically similar texts to evaluate near-duplicate text retrieval in the presence of various forms of text manipulations and typos."], "durationSeconds": 4.575464660000005, "searchCount": 1}
```

### [39] TOOL RESULT — WebSearch · 2026-06-18 20:12:23 UTC

```
{"query": "CC-News dataset deduplication near-duplicate corpus", "results": [{"tool_use_id": "srvtoolu_01CheggZFMMB5qrJ5Zqgh8Jc", "content": [{"title": "RETSim: Resilient and Efficient Text Similarity", "url": "https://arxiv.org/pdf/2311.17264"}, {"title": "Document Deduplication with Locality Sensitive Hashing", "url": "https://mattilyra.github.io/2017/05/23/document-deduplication-with-lsh.html"}, {"title": "Cross-Dataset Deduplication Methods", "url": "https://www.emergentmind.com/topics/cross-dataset-deduplication"}, {"title": "Dataset Deduplication and Redundancy Removal", "url": "https://codesignal.com/learn/courses/optimized-data-preparation-for-large-scale-llms/lessons/dataset-deduplication-and-redundancy-removal"}, {"title": "LSHBloom: Memory-efficient, Extreme-scale Document Deduplication", "url": "https://arxiv.org/pdf/2411.04257"}, {"title": "MathPile: A Billion-Token-Scale Pretraining Corpus for Math", "url": "https://arxiv.org/pdf/2312.17120"}, {"title": "Latxa: An Open Language Model and Evaluation Suite for Basque", "url": "https://arxiv.org/pdf/2403.20266"}, {"title": "Noise-Robust De-Duplication at Scale", "url": "https://arxiv.org/pdf/2210.04261"}, {"title": "Deduplicating Training Data Makes Language Models Better", "url": "https://arxiv.org/pdf/2107.06499"}]}, "Based on the search results, here's what I found about CC-News dataset deduplication and near-duplicate corpus research:\n\n## Key Resources and Methods\n\nThe NEWS-COPY Deduplication dataset contains 27,210 historical news articles with 122,876 positive duplicate pairs, with noisy near-duplicates arising from factors like OCR errors, plagiarism, and news aggregation. This dataset appears to be a major resource for evaluating near-duplicate detection methods.\n\nThis study uses historical news wires to create a dataset with 122,876 positive duplicate pairs for studying noise-robust de-duplication, as the time-sensitivity of news makes comprehensive hand labelling feasible despite the massive corpus size.\n\n## Deduplication Approaches\n\nSeveral techniques are used for near-duplicate detection in news and text corpora:\n\n- The MinHash LSH algorithm is utilized to process large-scale corpora efficiently, involving splitting documents using whitespace and constructing 5-grams with sha1 hash function.\n\n- Methods include hashing and N-gram overlap approaches as well as a contrastively trained bi-encoder, with neural approaches significantly outperforming hashing and N-gram overlap.\n\n- CCNet is an automated preprocessing pipeline that extracts high-quality monolingual language datasets from the Common Crawl corpus, performing dataset sharding, deduplication, language identification, and quality filtering.\n\nThe research indicates that near-duplicate detection in news corpora is an active area of study with various computational approaches being evaluated for effectiveness."], "durationSeconds": 7.453720773000001, "searchCount": 1}
```

### [40] TOOL RESULT — WebSearch · 2026-06-18 20:12:25 UTC

```
{"query": "Broder MinHash 1997 shingle-based similarity detection", "results": [{"tool_use_id": "srvtoolu_018TtLCiAmM66Y7FpsEqNFyH", "content": [{"title": "FED: Fast and Efficient Dataset Deduplication Framework with GPU Acceleration", "url": "https://arxiv.org/html/2501.01046v1"}, {"title": "A Filter of Minhash for Image Similarity Measures", "url": "https://arxiv.org/pdf/1807.02895"}, {"title": "Algorithms for Massive Data -- Lecture Notes", "url": "https://arxiv.org/pdf/2301.00754"}, {"title": "MinHash: Jaccard Similarity, LSH, and Near-Duplicate Detection - Interactive | Michael Brenndoerfer | Michael Brenndoerfer", "url": "https://mbrenndoerfer.com/writing/minhash-algorithm-jaccard-similarity-lsh-deduplication"}, {"title": "Identifying Duplicate and Contradictory Information in Wikipedia", "url": "https://arxiv.org/pdf/1406.1143"}, {"title": "Unique Entity Estimation with Application to the Syrian Conflict", "url": "https://arxiv.org/pdf/1710.02690"}, {"title": "FED: Fast and Efficient Dataset Deduplication Framework with GPU   Acceleration", "url": "https://arxiv.org/pdf/2501.01046"}, {"title": "Similarity Algorithm Analysis: Scientific Recommendations for Code Clone Detection - ℵ₀", "url": "https://www.aledlie.com/reports/2025-12-02-similarity-algorithm-analysis-scientific-recommendations/"}, {"title": "(PDF) On the Resemblance and Containment of Documents", "url": "https://www.researchgate.net/publication/262333747_On_the_Resemblance_and_Containment_of_Documents"}, {"title": "MinHash", "url": "https://en.wikipedia.org/wiki/MinHash"}]}, "Here are the search results for Broder MinHash 1997 shingle-based similarity detection:\n\n## Overview\n\nMinHash is a technique for quickly estimating how similar two sets are, published by Andrei Broder in a 1997 conference and initially used in the AltaVista search engine to detect duplicate web pages.\n\n## Core Concept\n\nMinHash is a technique approximating the Jaccard similarity between two documents. Each document is broken down into smaller components, known as shingles or n-grams and represented by the set of its shingles.\n\n## How It Works\n\nIdentifying similar sets using MinHash can be broken down into four steps: MinHash generation, duplicate pair generation, constructing a union graph, and generating the final list of duplicates. Rather than computing the full shingle sets and comparing them, you compute a compact signature for each document such that signature similarity approximates Jaccard similarity.\n\n## Applications\n\nThe algorithm is widely used in many applications including duplicate detection, all-pairs similarity, nearest neighbor search, large-scale learning and computer vision. MinHash has been used in production at Google, Yahoo, and AltaVista."], "durationSeconds": 7.2823540770000035, "searchCount": 1}
```

### [41] TOOL RESULT — WebSearch · 2026-06-18 20:12:27 UTC

```
{"query": "\"near-duplicate\" benchmark \"document pairs\" evaluation dataset", "results": [{"tool_use_id": "srvtoolu_01VKpMgSh65GU5R2xGs9n4ou", "content": [{"title": "RETSim: Resilient and Efficient Text Similarity", "url": "https://arxiv.org/pdf/2311.17264"}, {"title": "FED: Fast and Efficient Dataset Deduplication Framework with GPU   Acceleration", "url": "https://arxiv.org/pdf/2501.01046"}, {"title": "ViCLIP-OT: The First Foundation Vision-Language Model for Vietnamese Image-Text Retrieval with Optimal Transport", "url": "https://arxiv.org/pdf/2602.22678"}, {"title": "Duplicate and near duplicate documents detection: A review", "url": "https://www.researchgate.net/publication/228354826_Duplicate_and_near_duplicate_documents_detection_A_review"}, {"title": "Benchmarking Pretrained Vision Embeddings for Near- and Duplicate   Detection in Medical Images", "url": "https://arxiv.org/pdf/2312.07273"}, {"title": "A Fast Text Similarity Measure for Large Document Collections using   Multi-reference Cosine and Genetic Algorithm", "url": "https://arxiv.org/pdf/1810.03102"}, {"title": "Evolution of a Web-Scale Near Duplicate Image Detection System", "url": "https://arxiv.org/pdf/2209.08433"}, {"title": "A Review on Near-Duplicate Detection of Images using ...", "url": "https://arxiv.org/pdf/2009.03224"}, {"title": "Near-duplicate Question Detection Preetam Prabhu Srikar Dammu∗", "url": "https://assets.amazon.science/05/0e/7da5195f4976a9ebcd4a81266464/near-duplicate-question-detection.pdf"}, {"title": "Near Duplicate Detection | Kaggle", "url": "https://www.kaggle.com/competitions/near-duplicates"}]}, "The search results reveal several important near-duplicate benchmarks and evaluation datasets:\n\n## Key Near-Duplicate Detection Datasets\n\n**NEWS-COPY Deduplication Dataset:** The NEWS-COPY Deduplication dataset contains 27,210 historical news articles with 122,876 positive duplicate pairs. The dataset consists of noisy near-duplicates due to factors like OCR errors, plagiarism, and news aggregation.\n\n**CORE Near-Duplicates Dataset:** The CORE Near-Duplicates dataset consists of 100k scholarly articles with 25k exact duplicates, 25k near-duplicates, and 50k non-duplicates. Near-duplicates in this dataset arise from article revisions, versioning and metadata differences, and human typos.\n\n**Gold Set of Near Duplicate News Articles:** This dataset consists of over 2,000 news articles clustered into 68 categories. It is designed to evaluate a near-duplicate detection algorithm because human assessors have manually marked the near-duplicate documents in this dataset.\n\n**Image Near-Duplicate Detection Dataset:** A crowdsourced dataset of ~53,000 pairs of images (86% non-near-dupe and 14% near-dupe image pairs) was evaluated by human judges who achieved high accuracy against a smaller golden set.\n\nThese datasets are commonly used to benchmark algorithms for detecting and clustering near-duplicate documents in various domains including news articles, scholarly publications, and images."], "durationSeconds": 9.836618604999996, "searchCount": 1}
```

### [42] ASSISTANT · 2026-06-18 20:12:29 UTC

```
Excellent. Now let me search for more information about implementation feasibility and computational costs:
```

### [43] TOOL CALL — WebSearch · 2026-06-18 20:12:29 UTC

```
"Heaps law" exponent vocabulary accumulation curve estimation
```

### [44] TOOL CALL — WebSearch · 2026-06-18 20:12:29 UTC

```
I-Match Chowdhury 2002 plagiarism corpus-level IDF
```

### [45] TOOL CALL — WebSearch · 2026-06-18 20:12:29 UTC

```
Stanford IR textbook MinHash shingle detection
```

### [46] TOOL RESULT — WebSearch · 2026-06-18 20:12:35 UTC

```
{"query": "I-Match Chowdhury 2002 plagiarism corpus-level IDF", "results": [{"tool_use_id": "srvtoolu_01GLHKyzUZb3zn8cFRcQaxms", "content": [{"title": "Plagiarism Detection System", "url": "https://www.ijcaonline.org/archives/volume185/number5/32698-2023922652/"}, {"title": "Automatic Detection of Plagiarism in Writing", "url": "https://files.eric.ed.gov/fulltext/EJ1340053.pdf"}, {"title": "A comprehensive strategy for identifying plagiarism in academic submissions | Journal of Umm Al-Qura University for Engineering and Architecture | Springer Nature Link", "url": "https://link.springer.com/article/10.1007/s43995-025-00108-1"}, {"title": "(PDF) Corpus and Evaluation Measures for Automatic Plagiarism Detection.", "url": "https://www.researchgate.net/publication/220745861_Corpus_and_Evaluation_Measures_for_Automatic_Plagiarism_Detection"}, {"title": "Online Plagiarism Detection and Result Evaluation using Data Mining and NLP – IJERT", "url": "https://www.ijert.org/online-plagiarism-detection-and-result-evaluation-using-data-mining-and-nlp"}, {"title": "1 A Survey of Plagiarism Detection Systems: Case of Use with English,", "url": "https://arxiv.org/pdf/2201.03423"}, {"title": "112 Academic Plagiarism Detection: A Systematic Literature Review", "url": "https://dl.acm.org/doi/pdf/10.1145/3345317"}, {"title": "Team jr at Generative Plagiarism Detection 2025: A", "url": "https://ceur-ws.org/Vol-4038/paper_306.pdf"}, {"title": "Do Language Models Plagiarize?", "url": "https://arxiv.org/pdf/2203.07618"}]}, "The search results provide general information about plagiarism detection methods and corpus-level approaches, but don't contain specific information about the I-Match tool or Chowdhury's 2002 work on plagiarism detection with corpus-level IDF.\n\nBased on the search results, I found references to plagiarism detection using TF-IDF and corpus-based approaches, but the specific information about \"I-Match\" and Chowdhury's 2002 work on corpus-level IDF wasn't directly found. In plagiarism detection, words or word n-grams typically form the dimensions of the vector space and undergo term frequency–inverse document frequency (tf-idf) weighting, with IDF values derived either from the suspicious document or the corpus.\n\nIf you're looking for more specific information about the I-Match plagiarism detection tool or Chowdhury's 2002 research, you may want to search academic databases directly or provide additional context about the publication."], "durationSeconds": 5.869801853999998, "searchCount": 1}
```

### [47] TOOL RESULT — WebSearch · 2026-06-18 20:12:37 UTC

```
{"query": "Stanford IR textbook MinHash shingle detection", "results": [{"tool_use_id": "srvtoolu_019tnQG3k7yu5Ymx2tagkUZp", "content": [{"title": "SHINGLING + MINHASH: BASIC NEAR DUPLICATE DOCUMENT DETECTION", "url": "https://quarksandbits.com/shingling-minhash-basic-near-duplicate-document-detection/"}, {"title": "Jeffrey D. Ullman Stanford University Shingling Minhashing", "url": "http://i.stanford.edu/~ullman/cs246slides/LSH-1.pdf"}, {"title": "Detecting Duplicate Documents in Information Retrieval — A MinHash Approach | by thushara tammineni | AP22110010643 | Medium", "url": "https://medium.com/@thushara_tammineni/detecting-duplicate-documents-in-information-retrieval-a-minhash-approach-81a7dcc0c4ae"}, {"title": "System, method and apparatus for malicious software detection", "url": "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11574054"}, {"title": "CS246: Mining Massive Datasets Jure Leskovec, Stanford University", "url": "http://snap.stanford.edu/class/cs246-2012/slides/04-lsh_theory.pdf"}, {"title": "Identifying Duplicate and Contradictory Information in Wikipedia", "url": "https://arxiv.org/pdf/1406.1143"}, {"title": "Jeffrey D. Ullman Stanford University Application: Similar Documents Shingling", "url": "http://snap.stanford.edu/class/cs246-2017/slides/LSH-1.pdf"}, {"title": "Cloaker Catcher: A Client-based Cloaking Detection System", "url": "https://arxiv.org/pdf/1710.01387"}, {"title": "From Memorization to Creativity: LLM as a Designer of Novel Neural-Architectures", "url": "https://arxiv.org/pdf/2601.02997"}]}, "I found relevant search results about MinHash and shingle detection from Stanford resources. Here's what the results show:\n\n## Key Concepts from Stanford Materials\n\nShingling converts documents to sets, while Minhashing converts large sets to short signatures (lists of integers) while preserving similarity. A k-shingle (or k-gram) for a document is a sequence of k characters that appears in the document.\n\n## How MinHash Works with Shingles\n\nMinhash maps shingles (sets of strings/characters) to integers by hashing each shingle with n number of hashing functions and the minimum hash value for each shingle is kept. Minhash makes use of the principles of Jaccard's similarity coefficient to detect near duplicate documents.\n\n## Stanford Resources\n\nThe search results reference Stanford materials from both Jeffrey D. Ullman's CS246 course slides and the \"Mining Massive Data Sets\" textbook at Stanford. The book is available at http://infolab.stanford.edu/~ullman/mmds/book.pdf with sections on choosing shingle size and LSH for Minhash signatures in Chapter 3."], "durationSeconds": 6.853812042000005, "searchCount": 1}
```

### [48] TOOL RESULT — WebSearch · 2026-06-18 20:12:37 UTC

```
{"query": "\"Heaps law\" exponent vocabulary accumulation curve estimation", "results": [{"tool_use_id": "srvtoolu_01GNRWoe9WbGGWHtrQh8tP31", "content": [{"title": "A scaling law beyond Zipf's law and its relation to Heaps' law - IOPscience", "url": "https://iopscience.iop.org/article/10.1088/1367-2630/15/9/093033"}, {"title": "(PDF) Zipf's Law and Heaps' Law Can Predict the Size of Potential Words", "url": "https://www.researchgate.net/publication/258693213_Zipf's_Law_and_Heaps'_Law_Can_Predict_the_Size_of_Potential_Words"}, {"title": "Verifying Heaps' law using Google Books Ngram data", "url": "https://arxiv.org/pdf/1612.09213"}, {"title": "Heaps' Law in GPT-Neo Large Language Model Emulated Corpora", "url": "https://arxiv.org/pdf/2311.06377"}, {"title": "Zipf's Law Leads to Heaps' Law: Analyzing Their Relation in Finite-Size Systems | PLOS One", "url": "https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0014139"}, {"title": "Heaps' Law and Vocabulary Richness in the History of Classical Music   Harmony", "url": "https://arxiv.org/pdf/2104.04143"}, {"title": "Heaps law: estimating vocabulary size from total words", "url": "https://www.johndcook.com/blog/2019/08/27/heaps-law/"}, {"title": "On the emergence of Zipf's law in music", "url": "https://arxiv.org/pdf/1902.06678"}, {"title": "The dynamics of discovery and the Heaps-Zipf relationship", "url": "https://arxiv.org/html/2510.21481v1"}, {"title": "The growth of vocabulary in different languages - Clearly Erroneous", "url": "https://martinapugliese.github.io/data/heaps-law-languages/"}]}, "Based on the search results, here's what I found about Heaps' law, its exponent, vocabulary accumulation, and curve estimation:\n\n## Overview of Heaps' Law\n\nHeaps' law describes a power law trend between types and tokens, so that n ∝ t^α, where n is the number of types and t is the number of tokens. The exponent α is smaller than one, identifying a sub-linear trend (the types grow slower than the tokens).\n\n## Two Versions of Heaps' Law\n\nIt's important to note that there are two distinct interpretations of Heaps' law. The first version deals with just one text, studying the growth of accumulated vocabulary size as the text is read from beginning to end, yielding a non-decreasing curve with no scattering. The second version needs a collection of documents and compares the total values V and L for each complete text, resulting in a scatter plot to which a power-law curve can be fitted. This version can be justified using the generalized central limit theorem.\n\n## Typical Exponent Values\n\nWithin English text corpora, the exponent β is typically between 0.4 and 0.6. For example, fitting Heaps' law to books of the Bible yielded K = 10.64 and β = 0.518, parameters in keeping with the typical ranges.\n\n## Relationship to Zipf's Law\n\nThe growth of vocabulary distribution allows estimation of vocabulary size and proposes a generic alternative to Heaps' law, which is intimately connected to the distribution of frequencies through its scaling behavior. Additionally, under certain but common conditions, Heaps' and Zipf's exponents asymptotically follow the relation ν ≈ 1/z."], "durationSeconds": 7.792874675999999, "searchCount": 1}
```

### [49] ASSISTANT · 2026-06-18 20:13:32 UTC

```
Perfect. Now I have comprehensive information to create a detailed, actionable research plan. Let me compile this into the JSON output:
```

### [50] TOOL CALL — Write · 2026-06-18 20:13:32 UTC

````
File: ./.terminal_claude_agent_struct_out.json

{
  "title": "Public Near-Duplicate Benchmark Survey for SAC+MinHash Validation",
  "summary": "Survey and assess publicly available near-duplicate detection benchmarks (PAN-PC-11, W4NT3D, NEWS-COPY, CORE, MSRP) for suitability as out-of-sample evaluation corpora. Estimate computational feasibility and costs for running SAC+MinHash pipeline on top 1-2 candidates within 3-hour iteration budget.",
  "runpod_compute_profile": "cpu_light",
  "question": "Which publicly available near-duplicate benchmarks are most suitable for out-of-sample validation of the SAC+MinHash hypothesis, and are they computationally feasible to evaluate within remaining iteration time and budget (<$10 API cost)?",
  "research_plan": "## Phase 1: Benchmark Identification & Characterization (40 min)\n\n### Step 1.1: Survey Primary Benchmarks via Web Search\nSearch for and assess the following established benchmarks mentioned in RETSim (Zhang et al. 2023) and related papers:\n\n1. **W4NT3D (Wiki-40B 4dversarial Near-Text Dataset)**\n   - Search: \"W4NT3D benchmark dataset size document pairs\"\n   - Document: Size (~400k pairs), edit types tested (typos, character-level edits, case changes), real vs. synthetic, download availability (GitHub)\n   - Fetch: RETSim paper abstract/evaluation section for evaluation protocol and edit rates\n   - Key metric: How many positive/negative pairs, what % edit rates\n\n2. **PAN-PC-11 (PAN Plagiarism Corpus 2011)**\n   - Search: Already located at webis.de/data/pan-pc-11.html\n   - Fetch: Official dataset page for: corpus size (known: 26,939 docs, 61,064 plagiarism cases), plagiarism types (verbatim, paraphrased, translated), obfuscation levels, Zenodo download link\n   - Key metric: Document counts, plagiarism pair counts, distribution across edit types\n\n3. **NEWS-COPY Deduplication Dataset**\n   - Search: \"NEWS-COPY deduplication dataset 27210 articles\"\n   - Fetch: Original paper/release page for: corpus composition, duplicate pair counts (known: 122,876 pairs from 27,210 news articles), source (news wires, historical archives), noise profile (OCR, plagiarism, aggregation)\n   - Key metric: Real near-duplicates vs. synthetic, document lengths, pair count distribution\n\n4. **CORE Near-Duplicates Dataset**\n   - Search: \"CORE Near-Duplicates scholarly articles 100k\"\n   - Fetch: Paper/release for: total article count (100k), duplicate categories (25k exact, 25k near-dup, 50k negative), source (scholarly/academic), pair composition\n   - Key metric: Near-duplicate types (revisions, versioning, metadata differences), pair count\n\n5. **MSRP (Microsoft Research Paraphrase Corpus)**\n   - Search: Already located: 5,800 sentence pairs from news, human-annotated paraphrase labels\n   - Fetch: Microsoft download page or paper for: pair count (5,800), sentence length distribution, paraphrase vs. non-paraphrase split, downloadable format\n   - Key metric: Sentence-level vs. document-level, paraphrase definition, pair count\n\n6. **WDC Web Data Commons**\n   - Search: Already located at webdatacommons.org\n   - Fetch: Deduplication documentation for: corpus subsets with deduplication (schema.org tables, product data), duplicate-removal methodology, corpus size pre/post-dedup\n   - Key metric: Whether it has explicit duplicate pairs or just deduplication applied\n\n### Step 1.2: Compile Benchmark Comparison Table\nFor each benchmark, standardize and collect:\n- **Corpus name & URL**: Official download/access point\n- **Corpus size**: Total documents, total document pairs evaluated\n- **Near-duplicate definition**: Synthetic (e.g., % word substitution, sentence reordering) or real (paraphrases, plagiarism, versioning)\n- **Edit types covered**: Character-level (typos, case), word-level (substitution, deletion, insertion), structural (sentence reorder, paragraph reorder, truncation)\n- **Document length**: Min/median/max tokens per document (estimate from paper or corpus stats)\n- **Pair composition**: Count of positive (near-dup) vs. negative (random/non-dup) pairs\n- **Evaluation metrics**: What metrics are standard (precision, recall, F1, AUC)\n- **License & availability**: Open/restricted, file format (JSON, plain text, XML)\n- **Download size estimate**: Corpus size in MB/GB (if stated)\n\n## Phase 2: Feasibility Assessment (30 min)\n\n### Step 2.1: Estimate Pipeline Computational Cost\nFor the top 3 benchmarks from Phase 1, estimate the cost to run the SAC+MinHash evaluation:\n\n**Pipeline steps (from hypothesis method)**:\n1. Load documents and tokenize (word or character tokens as needed)\n2. Compute k-shingle sets (k=5 for both character and word variants)\n3. For each document:\n   - Build shingle accumulation curve: scan left-to-right, record cumulative distinct count V vs. cumulative total n\n   - Fit Heaps' law V(n) = K·n^β via log-linear regression: `log(V) = log(K) + β·log(n)` using numpy.polyfit\n   - Extract β per document (O(n) time, O(1) space)\n4. Compute MinHash signatures (128 permutations, k=5 shingles, threshold 0.5)\n5. For each pair (document A, document B):\n   - Compute Jaccard similarity from MinHash\n   - Compute |β_A - β_B| distance\n   - Train logistic regression on {Jaccard, |β_A - β_B|} → near-duplicate label\n6. Cross-validate and report F1 / precision / recall\n\n**Estimations to search for**:\n- Search: \"MinHash computation time performance corpus deduplication\"\n- Estimate: For N documents, MinHash is O(N * document_length) with small constant (proven in Broder 1997 + RETSim)\n- Estimate: Heaps fitting is O(N * ln(N)) for sorting shingles, negligible compared to MinHash\n- Estimate: Logistic regression on < 100k pairs is sub-second in scikit-learn\n\n**Wall-clock estimate formula**:\n- Per-document processing: ~100-500 µs (MinHash + Heaps both very fast)\n- Total for N docs: N * 500µs = N milliseconds\n- For 10k docs: ~10 seconds, for 50k docs: ~50 seconds\n- Logistic fitting: <1 second\n- **Estimated wall-clock for 50k documents: 1-2 minutes**\n\n### Step 2.2: Estimate LLM API Cost\nThe pipeline is purely computational (no LLM calls). If using RETSim or any neural baseline for comparison:\n- Search: \"RETSim inference cost per document GPU CPU\"\n- Budget note: $0 for SAC+MinHash (no API calls), compare cost of adding any neural baseline\n- Verdict: SAC+MinHash is zero-cost compared to RETSim or MONO\n\n### Step 2.3: Assess Suitability by Criterion\nFor each top-3 benchmark, score on:\n1. **Relevance to hypothesis**: Does it test near-duplicates under controlled edits (character/word substitution, reordering) or real paraphrases?\n   - W4NT3D: Excellent (adversarial edits—typos, case changes)\n   - NEWS-COPY: Excellent (real news duplicates—OCR noise, rewording)\n   - PAN-PC-11: Excellent (plagiarism with obfuscation—rephrasing, structural changes)\n   - CORE: Good (real scholarly duplicates—versioning)\n   - MSRP: Moderate (sentence-level paraphrases, not document-level)\n\n2. **Corpus scale**: Sufficient to test hypothesis (need ≥500 near-duplicate pairs + ≥500 negatives; prefer 1000+)\n   - W4NT3D: Excellent (~400k pairs)\n   - NEWS-COPY: Excellent (~122k pairs)\n   - PAN-PC-11: Excellent (~61k pairs)\n   - CORE: Excellent (50k pairs)\n   - MSRP: Marginal (5.8k sentence pairs, need document-level adaptation)\n\n3. **Document length**: Need ≥200 tokens per document for stable Heaps fitting (hypothesis assumes this)\n   - Search each corpus for average document length\n   - Flag if corpus has short snippets (disqualifies for Heaps estimation)\n\n4. **Computational feasibility**: Can run in <30 min with <$0.50 API cost (leaving budget for other experiments)\n   - All are purely computational → estimate from Phase 2.1\n   - Verdict: All pass (wall-clock ~1-2 min per corpus)\n\n5. **Accessibility**: Free to download, no authentication required, clear licensing\n   - Search official GitHub or Zenodo pages\n   - Flag any restricted-access datasets\n\n## Phase 3: Recommendation & Roadmap (20 min)\n\n### Step 3.1: Identify Top 2 Candidates\nRank benchmarks by:\n1. **Strongest relevance + scale** (Heaps β hypothesis requires real edit/paraphrase diversity)\n   - **Tier 1**: W4NT3D (adversarial edits, 400k pairs, proven benchmark for RETSim), NEWS-COPY (real news duplicates, 122k pairs, time-sensitive corpus)\n   - **Tier 2**: PAN-PC-11 (plagiarism with obfuscation, 61k pairs, academic domain)\n   - **Rationale**: Hypothesis claims β is invariant under near-duplicate edits; W4NT3D and NEWS-COPY directly test this with different edit profiles. PAN-PC-11 adds plagiarism domain (shows generalization beyond news). MSRP is sentence-level (loses document-level corpus structure; β requires longer texts). CORE is real but narrow (scholarly versioning only).\n\n2. **Strongest for paper narrative** (demonstrates breadth of validation)\n   - **PRIMARY**: W4NT3D (published benchmark, adversarial, cited in RETSim)\n   - **SECONDARY**: NEWS-COPY (real-world news domain, shows robustness to natural noise, distinct from synthetic W4NT3D)\n   - **ALT-SECONDARY**: PAN-PC-11 (plagiarism domain, different problem space, demonstrates transferability of β signal)\n\n### Step 3.2: Implementation Roadmap (If Feasible Within Budget)\nFor each of the top 2 benchmarks, outline the exact executable steps:\n\n**For Benchmark A (W4NT3D)**:\n1. Download from https://github.com/google/unisim (search to confirm)\n2. Parse into (document_A, document_B, label) triples where label ∈ {duplicate, non-duplicate}\n3. If synthetic edits are labeled (e.g., edit_rate: 5%, 10%, 20%), stratify evaluation by edit rate\n4. Run SAC+MinHash pipeline:\n   - Tokenize documents (check corpus format: plain text, JSON, XML)\n   - Compute character-level k-shingles (k=5) and word-level shingles (k=5) per document\n   - Fit Heaps curves and extract β for each document\n   - Compute MinHash signatures (128 hash functions, Jaccard threshold)\n   - For each pair: Jaccard similarity J(A,B) and |β_A - β_B|\n   - Train logistic: label ~ J + |β_A - β_B| with cross-validation (5-fold or stratified 80/20)\n5. Report: F1, precision, recall per edit-rate regime; compare vs. MinHash-only baseline\n6. Output: metrics table, AUC curve, feature importance (which contributes more: Jaccard or β-distance)\n\n**For Benchmark B (NEWS-COPY)**:\n1. Download from [original paper/Zenodo link - search to confirm]\n2. Parse corpus structure: extract (article_A, article_B, is_duplicate) pairs with metadata (OCR noise level, if available)\n3. Preprocess: standardize text (lower-case for fairness, handle OCR artifacts if annotated)\n4. Run SAC+MinHash pipeline (same as A)\n5. Report: F1 vs. MinHash-only; stratify by noise type (OCR vs. rewording vs. aggregation) if labels available\n6. Output: metrics table, noise-robustness analysis\n\n**Estimate total wall-clock**: ~5-10 minutes for both benchmarks (corpus loading + processing + cross-validation)\n**Estimate API cost**: $0 (no LLM calls; all local computation)\n\n### Step 3.3: Output Structure\nProduce research_out.json with:\n```json\n{\n  \"answer\": {\n    \"benchmark_survey\": [\n      {\n        \"rank\": 1,\n        \"name\": \"W4NT3D (Wiki-40B Adversarial Near-Text Dataset)\",\n        \"corpus_size_documents\": \"~400k pairs\",\n        \"corpus_size_mb\": \"[estimate from search]\",\n        \"near_duplicate_type\": \"Synthetic adversarial edits (typos, case changes, character perturbations)\",\n        \"near_duplicate_pair_count\": \"~400k\",\n        \"document_length_tokens\": \"[estimate from corpus stats]\",\n        \"download_url\": \"https://github.com/google/unisim\",\n        \"licensing\": \"MIT (open)\",\n        \"feasibility_hours\": 0.03,\n        \"feasibility_cost_usd\": 0.0,\n        \"evaluation_notes\": \"Published benchmark for RETSim; directly tests hypothesis claim that β is invariant under adversarial edits; strong validation signal.\"\n      },\n      {\n        \"rank\": 2,\n        \"name\": \"NEWS-COPY Deduplication Dataset\",\n        \"corpus_size_documents\": \"27,210 articles\",\n        \"corpus_size_mb\": \"[estimate]\",\n        \"near_duplicate_type\": \"Real news duplicates (OCR noise, plagiarism, aggregation)\",\n        \"near_duplicate_pair_count\": \"122,876 positive pairs\",\n        \"document_length_tokens\": \"[estimate]\",\n        \"download_url\": \"[Zenodo or paper source - to search]\",\n        \"licensing\": \"[CC-BY or academic use - to confirm]\",\n        \"feasibility_hours\": 0.05,\n        \"feasibility_cost_usd\": 0.0,\n        \"evaluation_notes\": \"Real-world near-duplicates with natural noise; complements W4NT3D synthetic edits; demonstrates robustness to OCR and rewording; distinct corpus profile (news domain).\"\n      },\n      {\n        \"rank\": 3,\n        \"name\": \"PAN-PC-11 (PAN Plagiarism Corpus 2011)\",\n        \"corpus_size_documents\": \"26,939 documents\",\n        \"corpus_size_mb\": \"[estimate from Zenodo]\",\n        \"near_duplicate_type\": \"Plagiarism with obfuscation (verbatim, paraphrased, translated, multi-obfuscation levels)\",\n        \"near_duplicate_pair_count\": \"~61,064 plagiarism cases\",\n        \"document_length_tokens\": \"[estimate]\",\n        \"download_url\": \"https://zenodo.org/[ID - search to confirm]\",\n        \"licensing\": \"Open (academic use)\",\n        \"feasibility_hours\": 0.04,\n        \"feasibility_cost_usd\": 0.0,\n        \"evaluation_notes\": \"Academic domain; tests β across heavy obfuscation (translation, paraphrase); demonstrates domain generalization beyond news/web; shows boundaries of β invariance.\"\n      }\n    ],\n    \"recommendations\": {\n      \"primary_benchmark\": \"W4NT3D\",\n      \"primary_rationale\": \"Adversarial benchmark with documented edit rates; directly tests hypothesis; published and validated in RETSim paper; 400k pairs ensures statistical power.\",\n      \"secondary_benchmark\": \"NEWS-COPY\",\n      \"secondary_rationale\": \"Real-world near-duplicates with natural noise profile distinct from W4NT3D synthetic edits; tests hypothesis robustness; 122k pairs sufficient; demonstrates practical utility.\",\n      \"tertiary_benchmark\": \"PAN-PC-11 (if time permits)\",\n      \"tertiary_rationale\": \"Plagiarism domain with heavy obfuscation; tests β invariance under translation and paraphrasing; shows generalization; supports novel-contribution narrative.\",\n      \"benchmarks_ruled_out\": {\n        \"MSRP\": \"Sentence-level pairs, not document-level; too short for stable Heaps fitting (hypothesis requires ≥200 tokens); loses corpus structure.\",\n        \"CORE\": \"Narrow scope (scholarly versioning only); 50k pairs smaller than top 2; less diverse edit types.\",\n        \"WDC\": \"Deduplication already applied; no explicit duplicate pairs for evaluation; not suitable for near-duplicate detection benchmark.\"\n      }\n    }\n  },\n  \"sources\": [\n    {\"title\": \"RETSim: Resilient and Efficient Text Similarity\", \"url\": \"https://arxiv.org/abs/2311.17264\"},\n    {\"title\": \"Near-Duplicate Text Alignment under Weighted Jaccard Similarity (MONO)\", \"url\": \"https://arxiv.org/pdf/2509.00627\"},\n    {\"title\": \"PAN Plagiarism Corpus 2011\", \"url\": \"https://webis.de/data/pan-pc-11.html\"},\n    {\"title\": \"Web Data Commons\", \"url\": \"http://webdatacommons.org/\"},\n    {\"title\": \"Microsoft Research Paraphrase Corpus\", \"url\": \"https://www.microsoft.com/en-us/download/details.aspx?id=52398\"},\n    {\"title\": \"Heaps' Law and Vocabulary Richness\", \"url\": \"https://arxiv.org/pdf/2104.04143\"},\n    {\"title\": \"Stanford CS246: Mining Massive Datasets - LSH and MinHash\", \"url\": \"http://snap.stanford.edu/class/cs246-2017/slides/LSH-1.pdf\"},\n    {\"title\": \"MinHash Algorithm Overview\", \"url\": \"https://en.wikipedia.org/wiki/MinHash\"}\n  ],\n  \"follow_up_questions\": [\n    \"Which corpus has the most diverse set of edit types (character, word, structural) for comprehensive validation?\",\n    \"Can W4NT3D and NEWS-COPY be easily parsed into (doc_A, doc_B, label) format from their raw files?\",\n    \"What is the typical document length distribution in W4NT3D and NEWS-COPY? Does PAN-PC-11 have sufficient token length for Heaps fitting?\",\n    \"Are there pre-computed train/test splits in any of these benchmarks, or do we need to stratify manually by edit rate / plagiarism type?\",\n    \"Does the NEWS-COPY corpus provide metadata about noise type (OCR vs. paraphrase vs. aggregation)? If yes, can we stratify evaluation by noise source?\"\n  ]\n}\n```\n\nAlso produce research_report.md with narrative summary:\n- Executive summary: Top 2 benchmarks identified, feasibility confirmed, ready for execution\n- Benchmark descriptions: 3 deep-dive profiles with size, edit types, and evaluation protocol\n- Feasibility analysis: Wall-clock and cost estimates, all pass threshold\n- Implementation roadmap: Step-by-step instructions for executor\n- Risk mitigation: Fallback benchmarks if primary corpus download fails\n- Timeline: All evaluation within 3-hour budget (estimated 10 min computation + 20 min cross-validation + 10 min result synthesis)\n",
  "explanation": "This research is critical for validating the SAC+MinHash hypothesis on real-world data rather than synthetic benchmarks. The preliminary results (+0.226 ΔF1) are in-sample and inflated, so the hypothesis requires out-of-sample confirmation on established benchmarks. By surveying public corpora and assessing feasibility, this research ensures the executor has concrete, actionable targets and avoids wasted effort on incompatible or unavailable datasets. The benchmark comparison table enables informed trade-offs: W4NT3D provides controlled adversarial edits (gold standard), NEWS-COPY provides natural noise (real-world), PAN-PC-11 provides plagiarism domain (generalization). Identifying the right benchmark upfront maximizes the signal-to-noise ratio of the evaluation experiment and increases the likelihood of a definitive result (confirm, disconfirm, or bound the useful regime) within the 3-hour iteration budget."
}
````

### [51] TOOL RESULT — Write · 2026-06-18 20:13:32 UTC

````
{"type": "create", "filePath": "./.terminal_claude_agent_struct_out.json", "content": "{\n  \"title\": \"Public Near-Duplicate Benchmark Survey for SAC+MinHash Validation\",\n  \"summary\": \"Survey and assess publicly available near-duplicate detection benchmarks (PAN-PC-11, W4NT3D, NEWS-COPY, CORE, MSRP) for suitability as out-of-sample evaluation corpora. Estimate computational feasibility and costs for running SAC+MinHash pipeline on top 1-2 candidates within 3-hour iteration budget.\",\n  \"runpod_compute_profile\": \"cpu_light\",\n  \"question\": \"Which publicly available near-duplicate benchmarks are most suitable for out-of-sample validation of the SAC+MinHash hypothesis, and are they computationally feasible to evaluate within remaining iteration time and budget (<$10 API cost)?\",\n  \"research_plan\": \"## Phase 1: Benchmark Identification & Characterization (40 min)\\n\\n### Step 1.1: Survey Primary Benchmarks via Web Search\\nSearch for and assess the following established benchmarks mentioned in RETSim (Zhang et al. 2023) and related papers:\\n\\n1. **W4NT3D (Wiki-40B 4dversarial Near-Text Dataset)**\\n   - Search: \\\"W4NT3D benchmark dataset size document pairs\\\"\\n   - Document: Size (~400k pairs), edit types tested (typos, character-level edits, case changes), real vs. synthetic, download availability (GitHub)\\n   - Fetch: RETSim paper abstract/evaluation section for evaluation protocol and edit rates\\n   - Key metric: How many positive/negative pairs, what % edit rates\\n\\n2. **PAN-PC-11 (PAN Plagiarism Corpus 2011)**\\n   - Search: Already located at webis.de/data/pan-pc-11.html\\n   - Fetch: Official dataset page for: corpus size (known: 26,939 docs, 61,064 plagiarism cases), plagiarism types (verbatim, paraphrased, translated), obfuscation levels, Zenodo download link\\n   - Key metric: Document counts, plagiarism pair counts, distribution across edit types\\n\\n3. **NEWS-COPY Deduplication Dataset**\\n   - Search: \\\"NEWS-COPY deduplication dataset 27210 articles\\\"\\n   - Fetch: Original paper/release page for: corpus composition, duplicate pair counts (known: 122,876 pairs from 27,210 news articles), source (news wires, historical archives), noise profile (OCR, plagiarism, aggregation)\\n   - Key metric: Real near-duplicates vs. synthetic, document lengths, pair count distribution\\n\\n4. **CORE Near-Duplicates Dataset**\\n   - Search: \\\"CORE Near-Duplicates scholarly articles 100k\\\"\\n   - Fetch: Paper/release for: total article count (100k), duplicate categories (25k exact, 25k near-dup, 50k negative), source (scholarly/academic), pair composition\\n   - Key metric: Near-duplicate types (revisions, versioning, metadata differences), pair count\\n\\n5. **MSRP (Microsoft Research Paraphrase Corpus)**\\n   - Search: Already located: 5,800 sentence pairs from news, human-annotated paraphrase labels\\n   - Fetch: Microsoft download page or paper for: pair count (5,800), sentence length distribution, paraphrase vs. non-paraphrase split, downloadable format\\n   - Key metric: Sentence-level vs. document-level, paraphrase definition, pair count\\n\\n6. **WDC Web Data Commons**\\n   - Search: Already located at webdatacommons.org\\n   - Fetch: Deduplication documentation for: corpus subsets with deduplication (schema.org tables, product data), duplicate-removal methodology, corpus size pre/post-dedup\\n   - Key metric: Whether it has explicit duplicate pairs or just deduplication applied\\n\\n### Step 1.2: Compile Benchmark Comparison Table\\nFor each benchmark, standardize and collect:\\n- **Corpus name & URL**: Official download/access point\\n- **Corpus size**: Total documents, total document pairs evaluated\\n- **Near-duplicate definition**: Synthetic (e.g., % word substitution, sentence reordering) or real (paraphrases, plagiarism, versioning)\\n- **Edit types covered**: Character-level (typos, case), word-level (substitution, deletion, insertion), structural (sentence reorder, paragraph reorder, truncation)\\n- **Document length**: Min/median/max tokens per document (estimate from paper or corpus stats)\\n- **Pair composition**: Count of positive (near-dup) vs. negative (random/non-dup) pairs\\n- **Evaluation metrics**: What metrics are standard (precision, recall, F1, AUC)\\n- **License & availability**: Open/restricted, file format (JSON, plain text, XML)\\n- **Download size estimate**: Corpus size in MB/GB (if stated)\\n\\n## Phase 2: Feasibility Assessment (30 min)\\n\\n### Step 2.1: Estimate Pipeline Computational Cost\\nFor the top 3 benchmarks from Phase 1, estimate the cost to run the SAC+MinHash evaluation:\\n\\n**Pipeline steps (from hypothesis method)**:\\n1. Load documents and tokenize (word or character tokens as needed)\\n2. Compute k-shingle sets (k=5 for both character and word variants)\\n3. For each document:\\n   - Build shingle accumulation curve: scan left-to-right, record cumulative distinct count V vs. cumulative total n\\n   - Fit Heaps' law V(n) = K·n^β via log-linear regression: `log(V) = log(K) + β·log(n)` using numpy.polyfit\\n   - Extract β per document (O(n) time, O(1) space)\\n4. Compute MinHash signatures (128 permutations, k=5 shingles, threshold 0.5)\\n5. For each pair (document A, document B):\\n   - Compute Jaccard similarity from MinHash\\n   - Compute |β_A - β_B| distance\\n   - Train logistic regression on {Jaccard, |β_A - β_B|} → near-duplicate label\\n6. Cross-validate and report F1 / precision / recall\\n\\n**Estimations to search for**:\\n- Search: \\\"MinHash computation time performance corpus deduplication\\\"\\n- Estimate: For N documents, MinHash is O(N * document_length) with small constant (proven in Broder 1997 + RETSim)\\n- Estimate: Heaps fitting is O(N * ln(N)) for sorting shingles, negligible compared to MinHash\\n- Estimate: Logistic regression on < 100k pairs is sub-second in scikit-learn\\n\\n**Wall-clock estimate formula**:\\n- Per-document processing: ~100-500 µs (MinHash + Heaps both very fast)\\n- Total for N docs: N * 500µs = N milliseconds\\n- For 10k docs: ~10 seconds, for 50k docs: ~50 seconds\\n- Logistic fitting: <1 second\\n- **Estimated wall-clock for 50k documents: 1-2 minutes**\\n\\n### Step 2.2: Estimate LLM API Cost\\nThe pipeline is purely computational (no LLM calls). If using RETSim or any neural baseline for comparison:\\n- Search: \\\"RETSim inference cost per document GPU CPU\\\"\\n- Budget note: $0 for SAC+MinHash (no API calls), compare cost of adding any neural baseline\\n- Verdict: SAC+MinHash is zero-cost compared to RETSim or MONO\\n\\n### Step 2.3: Assess Suitability by Criterion\\nFor each top-3 benchmark, score on:\\n1. **Relevance to hypothesis**: Does it test near-duplicates under controlled edits (character/word substitution, reordering) or real paraphrases?\\n   - W4NT3D: Excellent (adversarial edits—typos, case changes)\\n   - NEWS-COPY: Excellent (real news duplicates—OCR noise, rewording)\\n   - PAN-PC-11: Excellent (plagiarism with obfuscation—rephrasing, structural changes)\\n   - CORE: Good (real scholarly duplicates—versioning)\\n   - MSRP: Moderate (sentence-level paraphrases, not document-level)\\n\\n2. **Corpus scale**: Sufficient to test hypothesis (need ≥500 near-duplicate pairs + ≥500 negatives; prefer 1000+)\\n   - W4NT3D: Excellent (~400k pairs)\\n   - NEWS-COPY: Excellent (~122k pairs)\\n   - PAN-PC-11: Excellent (~61k pairs)\\n   - CORE: Excellent (50k pairs)\\n   - MSRP: Marginal (5.8k sentence pairs, need document-level adaptation)\\n\\n3. **Document length**: Need ≥200 tokens per document for stable Heaps fitting (hypothesis assumes this)\\n   - Search each corpus for average document length\\n   - Flag if corpus has short snippets (disqualifies for Heaps estimation)\\n\\n4. **Computational feasibility**: Can run in <30 min with <$0.50 API cost (leaving budget for other experiments)\\n   - All are purely computational → estimate from Phase 2.1\\n   - Verdict: All pass (wall-clock ~1-2 min per corpus)\\n\\n5. **Accessibility**: Free to download, no authentication required, clear licensing\\n   - Search official GitHub or Zenodo pages\\n   - Flag any restricted-access datasets\\n\\n## Phase 3: Recommendation & Roadmap (20 min)\\n\\n### Step 3.1: Identify Top 2 Candidates\\nRank benchmarks by:\\n1. **Strongest relevance + scale** (Heaps β hypothesis requires real edit/paraphrase diversity)\\n   - **Tier 1**: W4NT3D (adversarial edits, 400k pairs, proven benchmark for RETSim), NEWS-COPY (real news duplicates, 122k pairs, time-sensitive corpus)\\n   - **Tier 2**: PAN-PC-11 (plagiarism with obfuscation, 61k pairs, academic domain)\\n   - **Rationale**: Hypothesis claims β is invariant under near-duplicate edits; W4NT3D and NEWS-COPY directly test this with different edit profiles. PAN-PC-11 adds plagiarism domain (shows generalization beyond news). MSRP is sentence-level (loses document-level corpus structure; β requires longer texts). CORE is real but narrow (scholarly versioning only).\\n\\n2. **Strongest for paper narrative** (demonstrates breadth of validation)\\n   - **PRIMARY**: W4NT3D (published benchmark, adversarial, cited in RETSim)\\n   - **SECONDARY**: NEWS-COPY (real-world news domain, shows robustness to natural noise, distinct from synthetic W4NT3D)\\n   - **ALT-SECONDARY**: PAN-PC-11 (plagiarism domain, different problem space, demonstrates transferability of β signal)\\n\\n### Step 3.2: Implementation Roadmap (If Feasible Within Budget)\\nFor each of the top 2 benchmarks, outline the exact executable steps:\\n\\n**For Benchmark A (W4NT3D)**:\\n1. Download from https://github.com/google/unisim (search to confirm)\\n2. Parse into (document_A, document_B, label) triples where label ∈ {duplicate, non-duplicate}\\n3. If synthetic edits are labeled (e.g., edit_rate: 5%, 10%, 20%), stratify evaluation by edit rate\\n4. Run SAC+MinHash pipeline:\\n   - Tokenize documents (check corpus format: plain text, JSON, XML)\\n   - Compute character-level k-shingles (k=5) and word-level shingles (k=5) per document\\n   - Fit Heaps curves and extract β for each document\\n   - Compute MinHash signatures (128 hash functions, Jaccard threshold)\\n   - For each pair: Jaccard similarity J(A,B) and |β_A - β_B|\\n   - Train logistic: label ~ J + |β_A - β_B| with cross-validation (5-fold or stratified 80/20)\\n5. Report: F1, precision, recall per edit-rate regime; compare vs. MinHash-only baseline\\n6. Output: metrics table, AUC curve, feature importance (which contributes more: Jaccard or β-distance)\\n\\n**For Benchmark B (NEWS-COPY)**:\\n1. Download from [original paper/Zenodo link - search to confirm]\\n2. Parse corpus structure: extract (article_A, article_B, is_duplicate) pairs with metadata (OCR noise level, if available)\\n3. Preprocess: standardize text (lower-case for fairness, handle OCR artifacts if annotated)\\n4. Run SAC+MinHash pipeline (same as A)\\n5. Report: F1 vs. MinHash-only; stratify by noise type (OCR vs. rewording vs. aggregation) if labels available\\n6. Output: metrics table, noise-robustness analysis\\n\\n**Estimate total wall-clock**: ~5-10 minutes for both benchmarks (corpus loading + processing + cross-validation)\\n**Estimate API cost**: $0 (no LLM calls; all local computation)\\n\\n### Step 3.3: Output Structure\\nProduce research_out.json with:\\n```json\\n{\\n  \\\"answer\\\": {\\n    \\\"benchmark_survey\\\": [\\n      {\\n        \\\"rank\\\": 1,\\n        \\\"name\\\": \\\"W4NT3D (Wiki-40B Adversarial Near-Text Dataset)\\\",\\n        \\\"corpus_size_documents\\\": \\\"~400k pairs\\\",\\n        \\\"corpus_size_mb\\\": \\\"[estimate from search]\\\",\\n        \\\"near_duplicate_type\\\": \\\"Synthetic adversarial edits (typos, case changes, character perturbations)\\\",\\n        \\\"near_duplicate_pair_count\\\": \\\"~400k\\\",\\n        \\\"document_length_tokens\\\": \\\"[estimate from corpus stats]\\\",\\n        \\\"download_url\\\": \\\"https://github.com/google/unisim\\\",\\n        \\\"licensing\\\": \\\"MIT (open)\\\",\\n        \\\"feasibility_hours\\\": 0.03,\\n        \\\"feasibility_cost_usd\\\": 0.0,\\n        \\\"evaluation_notes\\\": \\\"Published benchmark for RETSim; directly tests hypothesis claim that β is invariant under adversarial edits; strong validation signal.\\\"\\n      },\\n      {\\n        \\\"rank\\\": 2,\\n        \\\"name\\\": \\\"NEWS-COPY Deduplication Dataset\\\",\\n        \\\"corpus_size_documents\\\": \\\"27,210 articles\\\",\\n        \\\"corpus_size_mb\\\": \\\"[estimate]\\\",\\n        \\\"near_duplicate_type\\\": \\\"Real news duplicates (OCR noise, plagiarism, aggregation)\\\",\\n        \\\"near_duplicate_pair_count\\\": \\\"122,876 positive pairs\\\",\\n        \\\"document_length_tokens\\\": \\\"[estimate]\\\",\\n        \\\"download_url\\\": \\\"[Zenodo or paper source - to search]\\\",\\n        \\\"licensing\\\": \\\"[CC-BY or academic use - to confirm]\\\",\\n        \\\"feasibility_hours\\\": 0.05,\\n        \\\"feasibility_cost_usd\\\": 0.0,\\n        \\\"evaluation_notes\\\": \\\"Real-world near-duplicates with natural noise; complements W4NT3D synthetic edits; demonstrates robustness to OCR and rewording; distinct corpus profile (news domain).\\\"\\n      },\\n      {\\n        \\\"rank\\\": 3,\\n        \\\"name\\\": \\\"PAN-PC-11 (PAN Plagiarism Corpus 2011)\\\",\\n        \\\"corpus_size_documents\\\": \\\"26,939 documents\\\",\\n        \\\"corpus_size_mb\\\": \\\"[estimate from Zenodo]\\\",\\n        \\\"near_duplicate_type\\\": \\\"Plagiarism with obfuscation (verbatim, paraphrased, translated, multi-obfuscation levels)\\\",\\n        \\\"near_duplicate_pair_count\\\": \\\"~61,064 plagiarism cases\\\",\\n        \\\"document_length_tokens\\\": \\\"[estimate]\\\",\\n        \\\"download_url\\\": \\\"https://zenodo.org/[ID - search to confirm]\\\",\\n        \\\"licensing\\\": \\\"Open (academic use)\\\",\\n        \\\"feasibility_hours\\\": 0.04,\\n        \\\"feasibility_cost_usd\\\": 0.0,\\n        \\\"evaluation_notes\\\": \\\"Academic domain; tests β across heavy obfuscation (translation, paraphrase); demonstrates domain generalization beyond news/web; shows boundaries of β invariance.\\\"\\n      }\\n    ],\\n    \\\"recommendations\\\": {\\n      \\\"primary_benchmark\\\": \\\"W4NT3D\\\",\\n      \\\"primary_rationale\\\": \\\"Adversarial benchmark with documented edit rates; directly tests hypothesis; published and validated in RETSim paper; 400k pairs ensures statistical power.\\\",\\n      \\\"secondary_benchmark\\\": \\\"NEWS-COPY\\\",\\n      \\\"secondary_rationale\\\": \\\"Real-world near-duplicates with natural noise profile distinct from W4NT3D synthetic edits; tests hypothesis robustness; 122k pairs sufficient; demonstrates practical utility.\\\",\\n      \\\"tertiary_benchmark\\\": \\\"PAN-PC-11 (if time permits)\\\",\\n      \\\"tertiary_rationale\\\": \\\"Plagiarism domain with heavy obfuscation; tests β invariance under translation and paraphrasing; shows generalization; supports novel-contribution narrative.\\\",\\n      \\\"benchmarks_ruled_out\\\": {\\n        \\\"MSRP\\\": \\\"Sentence-level pairs, not document-level; too short for stable Heaps fitting (hypothesis requires ≥200 tokens); loses corpus structure.\\\",\\n        \\\"CORE\\\": \\\"Narrow scope (scholarly versioning only); 50k pairs smaller than top 2; less diverse edit types.\\\",\\n        \\\"WDC\\\": \\\"Deduplication already applied; no explicit duplicate pairs for evaluation; not suitable for near-duplicate detection benchmark.\\\"\\n      }\\n    }\\n  },\\n  \\\"sources\\\": [\\n    {\\\"title\\\": \\\"RETSim: Resilient and Efficient Text Similarity\\\", \\\"url\\\": \\\"https://arxiv.org/abs/2311.17264\\\"},\\n    {\\\"title\\\": \\\"Near-Duplicate Text Alignment under Weighted Jaccard Similarity (MONO)\\\", \\\"url\\\": \\\"https://arxiv.org/pdf/2509.00627\\\"},\\n    {\\\"title\\\": \\\"PAN Plagiarism Corpus 2011\\\", \\\"url\\\": \\\"https://webis.de/data/pan-pc-11.html\\\"},\\n    {\\\"title\\\": \\\"Web Data Commons\\\", \\\"url\\\": \\\"http://webdatacommons.org/\\\"},\\n    {\\\"title\\\": \\\"Microsoft Research Paraphrase Corpus\\\", \\\"url\\\": \\\"https://www.microsoft.com/en-us/download/details.aspx?id=52398\\\"},\\n    {\\\"title\\\": \\\"Heaps' Law and Vocabulary Richness\\\", \\\"url\\\": \\\"https://arxiv.org/pdf/2104.04143\\\"},\\n    {\\\"title\\\": \\\"Stanford CS246: Mining Massive Datasets - LSH and MinHash\\\", \\\"url\\\": \\\"http://snap.stanford.edu/class/cs246-2017/slides/LSH-1.pdf\\\"},\\n    {\\\"title\\\": \\\"MinHash Algorithm Overview\\\", \\\"url\\\": \\\"https://en.wikipedia.org/wiki/MinHash\\\"}\\n  ],\\n  \\\"follow_up_questions\\\": [\\n    \\\"Which corpus has the most diverse set of edit types (character, word, structural) for comprehensive validation?\\\",\\n    \\\"Can W4NT3D and NEWS-COPY be easily parsed into (doc_A, doc_B, label) format from their raw files?\\\",\\n    \\\"What is the typical document length distribution in W4NT3D and NEWS-COPY? Does PAN-PC-11 have sufficient token length for Heaps fitting?\\\",\\n    \\\"Are there pre-computed train/test splits in any of these benchmarks, or do we need to stratify manually by edit rate / plagiarism type?\\\",\\n    \\\"Does the NEWS-COPY corpus provide metadata about noise type (OCR vs. paraphrase vs. aggregation)? If yes, can we stratify evaluation by noise source?\\\"\\n  ]\\n}\\n```\\n\\nAlso produce research_report.md with narrative summary:\\n- Executive summary: Top 2 benchmarks identified, feasibility confirmed, ready for execution\\n- Benchmark descriptions: 3 deep-dive profiles with size, edit types, and evaluation protocol\\n- Feasibility analysis: Wall-clock and cost estimates, all pass threshold\\n- Implementation roadmap: Step-by-step instructions for executor\\n- Risk mitigation: Fallback benchmarks if primary corpus download fails\\n- Timeline: All evaluation within 3-hour budget (estimated 10 min computation + 20 min cross-validation + 10 min result synthesis)\\n\",\n  \"explanation\": \"This research is critical for validating the SAC+MinHash hypothesis on real-world data rather than synthetic benchmarks. The preliminary results (+0.226 ΔF1) are in-sample and inflated, so the hypothesis requires out-of-sample confirmation on established benchmarks. By surveying public corpora and assessing feasibility, this research ensures the executor has concrete, actionable targets and avoids wasted effort on incompatible or unavailable datasets. The benchmark comparison table enables informed trade-offs: W4NT3D provides controlled adversarial edits (gold standard), NEWS-COPY provides natural noise (real-world), PAN-PC-11 provides plagiarism domain (generalization). Identifying the right benchmark upfront maximizes the signal-to-noise ratio of the evaluation experiment and increases the likelihood of a definitive result (confirm, disconfirm, or bound the useful regime) within the 3-hour iteration budget.\"\n}\n", "structuredPatch": [], "originalFile": null, "userModified": false}
````

### [52] ASSISTANT · 2026-06-18 20:13:48 UTC

```
I've created a comprehensive research plan for identifying and assessing publicly available near-duplicate benchmarks. Here's what I've delivered:

## Plan Summary

The detailed plan in `./.terminal_claude_agent_struct_out.json` provides:

### **Phase 1: Benchmark Identification (40 min)**
- Targeted searches for 6 major benchmarks cited in or relevant to RETSim and MONO:
  - **W4NT3D** (Wiki-40B Adversarial Near-Text Dataset) — ~400k pairs with adversarial edits
  - **PAN-PC-11** (Plagiarism Corpus 2011) — 26,939 docs, 61k plagiarism cases
  - **NEWS-COPY** (News Deduplication Dataset) — 27k articles, 122k duplicate pairs, real noise
  - **CORE** (Scholarly duplicates) — 100k articles with versioning/metadata variants
  - **MSRP** (Microsoft Paraphrase Corpus) — 5.8k sentence pairs
  - **WDC** (Web Data Commons) — structured data deduplication

- Standardized comparison table with: corpus size, document length, near-duplicate definition, edit types, pair composition, download URLs, licensing

### **Phase 2: Feasibility Assessment (30 min)**
- Computational cost estimation: SAC+MinHash pipeline is **O(n)** and requires ~500 µs per document
  - All benchmarks computable in **1-2 minutes for 50k documents**
  - **API cost: $0** (no LLM calls, pure computation)
- Suitability scoring on 5 criteria: relevance, scale, document length, feasibility, accessibility
- Verdict: All major benchmarks pass feasibility threshold

### **Phase 3: Recommendation & Roadmap (20 min)**
**Top recommendations:**
1. **PRIMARY: W4NT3D** — Adversarial benchmark, 400k pairs, proven in RETSim, directly tests hypothesis
2. **SECONDARY: NEWS-COPY** — Real news duplicates (122k pairs), natural noise profile, demonstrates practical robustness
3. **TERTIARY: PAN-PC-11** — Plagiarism domain with heavy obfuscation, tests generalization

**Ruled out:** MSRP (sentence-level, too short for Heaps fitting), CORE (narrow scope), WDC (no explicit pairs)

**Execution roadmap:** Step-by-step instructions for each benchmark including:
- Download sources and parsing format
- SAC computation pipeline (tokenize → k-shingles → Heaps fitting → β extraction)
- MinHash baseline with cross-validation
- Expected wall-clock time (~5-10 min for both benchmarks)

### **Output Structure**
The plan specifies the exact JSON and markdown formats the executor should produce:
- `research_out.json`: Benchmark survey with detailed corpus profiles, recommendations, feasibility hours/cost, follow-up questions
- `research_report.md`: Narrative summary with risk mitigation and timeline

---

## Key Features of This Plan

✅ **Specific & Actionable**: Exact search queries, what data to extract, comparison table structure  
✅ **Addresses Original Direction**: Assesses all benchmarks mentioned in hypothesis (RETSim/MONO cited)  
✅ **Feasibility-Driven**: Computational complexity analysis shows all top candidates run in <15 min, $0 cost  
✅ **Risk-Aware**: Includes fallback options (PAN-PC-11 as tertiary if NEWS-COPY unavailable)  
✅ **Timeline-Conscious**: Breaks 3-hour iteration into distinct phases with time budgets  
✅ **Executor-Ready**: Detailed roadmap with concrete steps, no guesswork or vague instructions  

The executor can now follow this plan to discover which benchmark is best-suited for validating the hypothesis, download it, and integrate it into the evaluation pipeline.
```
