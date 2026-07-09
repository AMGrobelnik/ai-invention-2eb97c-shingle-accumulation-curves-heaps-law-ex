# gen_art_research_1 — test_idea

> Phase: `invention_loop` · round 2 · `gen_art`
> Run: `run_Td31rGbJC_HF` — Minhash Duplicate Finder
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_art_research_1` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-06-18 20:14:47 UTC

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

<task>
Conduct thorough, unbiased research on the given topic.
Adapt your investigation approach based on the research question and domain.
</task>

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

<critical_requirements>
1. SOURCE DIVERSITY - Consult MANY sources (10+), not just the first few results
2. AVOID SELECTION BIAS - Actively seek contradicting viewpoints, not just confirming ones
3. TRIANGULATE - Cross-reference claims across multiple independent sources
4. ACKNOWLEDGE UNCERTAINTY - Be honest about confidence levels and limitations
5. SYNTHESIZE - Produce a coherent answer that accounts for conflicting evidence
</critical_requirements>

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

Read and STRICTLY follow these skills: aii-web-tools.

<workspace>
Your workspace: `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_2/gen_art/gen_art_research_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_2/gen_art/gen_art_research_1/`:
GOOD: `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_2/gen_art/gen_art_research_1/file.py`, `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_2/gen_art/gen_art_research_1/results/out.json`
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
id: gen_plan_research_1_idx3
type: research
title: Public Near-Duplicate Benchmark Survey for SAC+MinHash Validation
summary: >-
  Survey and assess publicly available near-duplicate detection benchmarks (PAN-PC-11, W4NT3D, NEWS-COPY, CORE, MSRP) for
  suitability as out-of-sample evaluation corpora. Estimate computational feasibility and costs for running SAC+MinHash pipeline
  on top 1-2 candidates within 3-hour iteration budget.
runpod_compute_profile: cpu_light
question: >-
  Which publicly available near-duplicate benchmarks are most suitable for out-of-sample validation of the SAC+MinHash hypothesis,
  and are they computationally feasible to evaluate within remaining iteration time and budget (<$10 API cost)?
research_plan: |
  ## Phase 1: Benchmark Identification & Characterization (40 min)

  ### Step 1.1: Survey Primary Benchmarks via Web Search
  Search for and assess the following established benchmarks mentioned in RETSim (Zhang et al. 2023) and related papers:

  1. **W4NT3D (Wiki-40B 4dversarial Near-Text Dataset)**
     - Search: "W4NT3D benchmark dataset size document pairs"
     - Document: Size (~400k pairs), edit types tested (typos, character-level edits, case changes), real vs. synthetic, download availability (GitHub)
     - Fetch: RETSim paper abstract/evaluation section for evaluation protocol and edit rates
     - Key metric: How many positive/negative pairs, what % edit rates

  2. **PAN-PC-11 (PAN Plagiarism Corpus 2011)**
     - Search: Already located at webis.de/data/pan-pc-11.html
     - Fetch: Official dataset page for: corpus size (known: 26,939 docs, 61,064 plagiarism cases), plagiarism types (verbatim, paraphrased, translated), obfuscation levels, Zenodo download link
     - Key metric: Document counts, plagiarism pair counts, distribution across edit types

  3. **NEWS-COPY Deduplication Dataset**
     - Search: "NEWS-COPY deduplication dataset 27210 articles"
     - Fetch: Original paper/release page for: corpus composition, duplicate pair counts (known: 122,876 pairs from 27,210 news articles), source (news wires, historical archives), noise profile (OCR, plagiarism, aggregation)
     - Key metric: Real near-duplicates vs. synthetic, document lengths, pair count distribution

  4. **CORE Near-Duplicates Dataset**
     - Search: "CORE Near-Duplicates scholarly articles 100k"
     - Fetch: Paper/release for: total article count (100k), duplicate categories (25k exact, 25k near-dup, 50k negative), source (scholarly/academic), pair composition
     - Key metric: Near-duplicate types (revisions, versioning, metadata differences), pair count

  5. **MSRP (Microsoft Research Paraphrase Corpus)**
     - Search: Already located: 5,800 sentence pairs from news, human-annotated paraphrase labels
     - Fetch: Microsoft download page or paper for: pair count (5,800), sentence length distribution, paraphrase vs. non-paraphrase split, downloadable format
     - Key metric: Sentence-level vs. document-level, paraphrase definition, pair count

  6. **WDC Web Data Commons**
     - Search: Already located at webdatacommons.org
     - Fetch: Deduplication documentation for: corpus subsets with deduplication (schema.org tables, product data), duplicate-removal methodology, corpus size pre/post-dedup
     - Key metric: Whether it has explicit duplicate pairs or just deduplication applied

  ### Step 1.2: Compile Benchmark Comparison Table
  For each benchmark, standardize and collect:
  - **Corpus name & URL**: Official download/access point
  - **Corpus size**: Total documents, total document pairs evaluated
  - **Near-duplicate definition**: Synthetic (e.g., % word substitution, sentence reordering) or real (paraphrases, plagiarism, versioning)
  - **Edit types covered**: Character-level (typos, case), word-level (substitution, deletion, insertion), structural (sentence reorder, paragraph reorder, truncation)
  - **Document length**: Min/median/max tokens per document (estimate from paper or corpus stats)
  - **Pair composition**: Count of positive (near-dup) vs. negative (random/non-dup) pairs
  - **Evaluation metrics**: What metrics are standard (precision, recall, F1, AUC)
  - **License & availability**: Open/restricted, file format (JSON, plain text, XML)
  - **Download size estimate**: Corpus size in MB/GB (if stated)

  ## Phase 2: Feasibility Assessment (30 min)

  ### Step 2.1: Estimate Pipeline Computational Cost
  For the top 3 benchmarks from Phase 1, estimate the cost to run the SAC+MinHash evaluation:

  **Pipeline steps (from hypothesis method)**:
  1. Load documents and tokenize (word or character tokens as needed)
  2. Compute k-shingle sets (k=5 for both character and word variants)
  3. For each document:
     - Build shingle accumulation curve: scan left-to-right, record cumulative distinct count V vs. cumulative total n
     - Fit Heaps' law V(n) = K·n^β via log-linear regression: `log(V) = log(K) + β·log(n)` using numpy.polyfit
     - Extract β per document (O(n) time, O(1) space)
  4. Compute MinHash signatures (128 permutations, k=5 shingles, threshold 0.5)
  5. For each pair (document A, document B):
     - Compute Jaccard similarity from MinHash
     - Compute |β_A - β_B| distance
     - Train logistic regression on {Jaccard, |β_A - β_B|} → near-duplicate label
  6. Cross-validate and report F1 / precision / recall

  **Estimations to search for**:
  - Search: "MinHash computation time performance corpus deduplication"
  - Estimate: For N documents, MinHash is O(N * document_length) with small constant (proven in Broder 1997 + RETSim)
  - Estimate: Heaps fitting is O(N * ln(N)) for sorting shingles, negligible compared to MinHash
  - Estimate: Logistic regression on < 100k pairs is sub-second in scikit-learn

  **Wall-clock estimate formula**:
  - Per-document processing: ~100-500 µs (MinHash + Heaps both very fast)
  - Total for N docs: N * 500µs = N milliseconds
  - For 10k docs: ~10 seconds, for 50k docs: ~50 seconds
  - Logistic fitting: <1 second
  - **Estimated wall-clock for 50k documents: 1-2 minutes**

  ### Step 2.2: Estimate LLM API Cost
  The pipeline is purely computational (no LLM calls). If using RETSim or any neural baseline for comparison:
  - Search: "RETSim inference cost per document GPU CPU"
  - Budget note: $0 for SAC+MinHash (no API calls), compare cost of adding any neural baseline
  - Verdict: SAC+MinHash is zero-cost compared to RETSim or MONO

  ### Step 2.3: Assess Suitability by Criterion
  For each top-3 benchmark, score on:
  1. **Relevance to hypothesis**: Does it test near-duplicates under controlled edits (character/word substitution, reordering) or real paraphrases?
     - W4NT3D: Excellent (adversarial edits—typos, case changes)
     - NEWS-COPY: Excellent (real news duplicates—OCR noise, rewording)
     - PAN-PC-11: Excellent (plagiarism with obfuscation—rephrasing, structural changes)
     - CORE: Good (real scholarly duplicates—versioning)
     - MSRP: Moderate (sentence-level paraphrases, not document-level)

  2. **Corpus scale**: Sufficient to test hypothesis (need ≥500 near-duplicate pairs + ≥500 negatives; prefer 1000+)
     - W4NT3D: Excellent (~400k pairs)
     - NEWS-COPY: Excellent (~122k pairs)
     - PAN-PC-11: Excellent (~61k pairs)
     - CORE: Excellent (50k pairs)
     - MSRP: Marginal (5.8k sentence pairs, need document-level adaptation)

  3. **Document length**: Need ≥200 tokens per document for stable Heaps fitting (hypothesis assumes this)
     - Search each corpus for average document length
     - Flag if corpus has short snippets (disqualifies for Heaps estimation)

  4. **Computational feasibility**: Can run in <30 min with <$0.50 API cost (leaving budget for other experiments)
     - All are purely computational → estimate from Phase 2.1
     - Verdict: All pass (wall-clock ~1-2 min per corpus)

  5. **Accessibility**: Free to download, no authentication required, clear licensing
     - Search official GitHub or Zenodo pages
     - Flag any restricted-access datasets

  ## Phase 3: Recommendation & Roadmap (20 min)

  ### Step 3.1: Identify Top 2 Candidates
  Rank benchmarks by:
  1. **Strongest relevance + scale** (Heaps β hypothesis requires real edit/paraphrase diversity)
     - **Tier 1**: W4NT3D (adversarial edits, 400k pairs, proven benchmark for RETSim), NEWS-COPY (real news duplicates, 122k pairs, time-sensitive corpus)
     - **Tier 2**: PAN-PC-11 (plagiarism with obfuscation, 61k pairs, academic domain)
     - **Rationale**: Hypothesis claims β is invariant under near-duplicate edits; W4NT3D and NEWS-COPY directly test this with different edit profiles. PAN-PC-11 adds plagiarism domain (shows generalization beyond news). MSRP is sentence-level (loses document-level corpus structure; β requires longer texts). CORE is real but narrow (scholarly versioning only).

  2. **Strongest for paper narrative** (demonstrates breadth of validation)
     - **PRIMARY**: W4NT3D (published benchmark, adversarial, cited in RETSim)
     - **SECONDARY**: NEWS-COPY (real-world news domain, shows robustness to natural noise, distinct from synthetic W4NT3D)
     - **ALT-SECONDARY**: PAN-PC-11 (plagiarism domain, different problem space, demonstrates transferability of β signal)

  ### Step 3.2: Implementation Roadmap (If Feasible Within Budget)
  For each of the top 2 benchmarks, outline the exact executable steps:

  **For Benchmark A (W4NT3D)**:
  1. Download from https://github.com/google/unisim (search to confirm)
  2. Parse into (document_A, document_B, label) triples where label ∈ {duplicate, non-duplicate}
  3. If synthetic edits are labeled (e.g., edit_rate: 5%, 10%, 20%), stratify evaluation by edit rate
  4. Run SAC+MinHash pipeline:
     - Tokenize documents (check corpus format: plain text, JSON, XML)
     - Compute character-level k-shingles (k=5) and word-level shingles (k=5) per document
     - Fit Heaps curves and extract β for each document
     - Compute MinHash signatures (128 hash functions, Jaccard threshold)
     - For each pair: Jaccard similarity J(A,B) and |β_A - β_B|
     - Train logistic: label ~ J + |β_A - β_B| with cross-validation (5-fold or stratified 80/20)
  5. Report: F1, precision, recall per edit-rate regime; compare vs. MinHash-only baseline
  6. Output: metrics table, AUC curve, feature importance (which contributes more: Jaccard or β-distance)

  **For Benchmark B (NEWS-COPY)**:
  1. Download from [original paper/Zenodo link - search to confirm]
  2. Parse corpus structure: extract (article_A, article_B, is_duplicate) pairs with metadata (OCR noise level, if available)
  3. Preprocess: standardize text (lower-case for fairness, handle OCR artifacts if annotated)
  4. Run SAC+MinHash pipeline (same as A)
  5. Report: F1 vs. MinHash-only; stratify by noise type (OCR vs. rewording vs. aggregation) if labels available
  6. Output: metrics table, noise-robustness analysis

  **Estimate total wall-clock**: ~5-10 minutes for both benchmarks (corpus loading + processing + cross-validation)
  **Estimate API cost**: $0 (no LLM calls; all local computation)

  ### Step 3.3: Output Structure
  Produce research_out.json with:
  ```json
  {
    "answer": {
      "benchmark_survey": [
        {
          "rank": 1,
          "name": "W4NT3D (Wiki-40B Adversarial Near-Text Dataset)",
          "corpus_size_documents": "~400k pairs",
          "corpus_size_mb": "[estimate from search]",
          "near_duplicate_type": "Synthetic adversarial edits (typos, case changes, character perturbations)",
          "near_duplicate_pair_count": "~400k",
          "document_length_tokens": "[estimate from corpus stats]",
          "download_url": "https://github.com/google/unisim",
          "licensing": "MIT (open)",
          "feasibility_hours": 0.03,
          "feasibility_cost_usd": 0.0,
          "evaluation_notes": "Published benchmark for RETSim; directly tests hypothesis claim that β is invariant under adversarial edits; strong validation signal."
        },
        {
          "rank": 2,
          "name": "NEWS-COPY Deduplication Dataset",
          "corpus_size_documents": "27,210 articles",
          "corpus_size_mb": "[estimate]",
          "near_duplicate_type": "Real news duplicates (OCR noise, plagiarism, aggregation)",
          "near_duplicate_pair_count": "122,876 positive pairs",
          "document_length_tokens": "[estimate]",
          "download_url": "[Zenodo or paper source - to search]",
          "licensing": "[CC-BY or academic use - to confirm]",
          "feasibility_hours": 0.05,
          "feasibility_cost_usd": 0.0,
          "evaluation_notes": "Real-world near-duplicates with natural noise; complements W4NT3D synthetic edits; demonstrates robustness to OCR and rewording; distinct corpus profile (news domain)."
        },
        {
          "rank": 3,
          "name": "PAN-PC-11 (PAN Plagiarism Corpus 2011)",
          "corpus_size_documents": "26,939 documents",
          "corpus_size_mb": "[estimate from Zenodo]",
          "near_duplicate_type": "Plagiarism with obfuscation (verbatim, paraphrased, translated, multi-obfuscation levels)",
          "near_duplicate_pair_count": "~61,064 plagiarism cases",
          "document_length_tokens": "[estimate]",
          "download_url": "https://zenodo.org/[ID - search to confirm]",
          "licensing": "Open (academic use)",
          "feasibility_hours": 0.04,
          "feasibility_cost_usd": 0.0,
          "evaluation_notes": "Academic domain; tests β across heavy obfuscation (translation, paraphrase); demonstrates domain generalization beyond news/web; shows boundaries of β invariance."
        }
      ],
      "recommendations": {
        "primary_benchmark": "W4NT3D",
        "primary_rationale": "Adversarial benchmark with documented edit rates; directly tests hypothesis; published and validated in RETSim paper; 400k pairs ensures statistical power.",
        "secondary_benchmark": "NEWS-COPY",
        "secondary_rationale": "Real-world near-duplicates with natural noise profile distinct from W4NT3D synthetic edits; tests hypothesis robustness; 122k pairs sufficient; demonstrates practical utility.",
        "tertiary_benchmark": "PAN-PC-11 (if time permits)",
        "tertiary_rationale": "Plagiarism domain with heavy obfuscation; tests β invariance under translation and paraphrasing; shows generalization; supports novel-contribution narrative.",
        "benchmarks_ruled_out": {
          "MSRP": "Sentence-level pairs, not document-level; too short for stable Heaps fitting (hypothesis requires ≥200 tokens); loses corpus structure.",
          "CORE": "Narrow scope (scholarly versioning only); 50k pairs smaller than top 2; less diverse edit types.",
          "WDC": "Deduplication already applied; no explicit duplicate pairs for evaluation; not suitable for near-duplicate detection benchmark."
        }
      }
    },
    "sources": [
      {"title": "RETSim: Resilient and Efficient Text Similarity", "url": "https://arxiv.org/abs/2311.17264"},
      {"title": "Near-Duplicate Text Alignment under Weighted Jaccard Similarity (MONO)", "url": "https://arxiv.org/pdf/2509.00627"},
      {"title": "PAN Plagiarism Corpus 2011", "url": "https://webis.de/data/pan-pc-11.html"},
      {"title": "Web Data Commons", "url": "http://webdatacommons.org/"},
      {"title": "Microsoft Research Paraphrase Corpus", "url": "https://www.microsoft.com/en-us/download/details.aspx?id=52398"},
      {"title": "Heaps' Law and Vocabulary Richness", "url": "https://arxiv.org/pdf/2104.04143"},
      {"title": "Stanford CS246: Mining Massive Datasets - LSH and MinHash", "url": "http://snap.stanford.edu/class/cs246-2017/slides/LSH-1.pdf"},
      {"title": "MinHash Algorithm Overview", "url": "https://en.wikipedia.org/wiki/MinHash"}
    ],
    "follow_up_questions": [
      "Which corpus has the most diverse set of edit types (character, word, structural) for comprehensive validation?",
      "Can W4NT3D and NEWS-COPY be easily parsed into (doc_A, doc_B, label) format from their raw files?",
      "What is the typical document length distribution in W4NT3D and NEWS-COPY? Does PAN-PC-11 have sufficient token length for Heaps fitting?",
      "Are there pre-computed train/test splits in any of these benchmarks, or do we need to stratify manually by edit rate / plagiarism type?",
      "Does the NEWS-COPY corpus provide metadata about noise type (OCR vs. paraphrase vs. aggregation)? If yes, can we stratify evaluation by noise source?"
    ]
  }
  ```

  Also produce research_report.md with narrative summary:
  - Executive summary: Top 2 benchmarks identified, feasibility confirmed, ready for execution
  - Benchmark descriptions: 3 deep-dive profiles with size, edit types, and evaluation protocol
  - Feasibility analysis: Wall-clock and cost estimates, all pass threshold
  - Implementation roadmap: Step-by-step instructions for executor
  - Risk mitigation: Fallback benchmarks if primary corpus download fails
  - Timeline: All evaluation within 3-hour budget (estimated 10 min computation + 20 min cross-validation + 10 min result synthesis)
explanation: >-
  This research is critical for validating the SAC+MinHash hypothesis on real-world data rather than synthetic benchmarks.
  The preliminary results (+0.226 ΔF1) are in-sample and inflated, so the hypothesis requires out-of-sample confirmation on
  established benchmarks. By surveying public corpora and assessing feasibility, this research ensures the executor has concrete,
  actionable targets and avoids wasted effort on incompatible or unavailable datasets. The benchmark comparison table enables
  informed trade-offs: W4NT3D provides controlled adversarial edits (gold standard), NEWS-COPY provides natural noise (real-world),
  PAN-PC-11 provides plagiarism domain (generalization). Identifying the right benchmark upfront maximizes the signal-to-noise
  ratio of the evaluation experiment and increases the likelihood of a definitive result (confirm, disconfirm, or bound the
  useful regime) within the 3-hour iteration budget.
</artifact_plan>

<investigation_process>
1. DIVERGE: Brainstorm multiple angles/framings of the question before searching. Think across fields — what adjacent domains might have relevant insights?
2. SEARCH: Multiple queries per angle with different phrasings to discover the landscape
3. FETCH: Read promising URLs at high level. Snippets are NOT enough — fetch full pages
4. DETAIL: aii-web-tools fetch_grep for specifics from key pages/PDFs
5. CONTRAST: Actively try to disprove your emerging conclusions. Search with different phrasings, "[topic] criticism", "[topic] limitations". Check across fields — the same finding may exist under different names
6. SYNTHESIZE: Integrate into balanced conclusion
7. ITERATE: Expect to repeat steps 2-6 if findings are incomplete or one-sided. Don't settle on first results
8. SUMMARIZE: Output JSON must include 'title' and 'summary' fields
</investigation_process>

<output_requirements>
- Write research_out.json to your workspace with all findings
- Provide your finding as clear prose WITH NUMBERED CITATIONS
- EVERY factual claim must have a citation number in brackets: [1], [2], [1, 3], etc.
- Include BOTH supporting AND contradicting evidence
- Be explicit about confidence level and what would change it
- End with follow-up questions for further investigation
</output_requirements>

<repo_upload_exclusions>
Your finished workspace is published to a public GitHub repo. If it will hold files that should NOT be published — content-addressed caches (e.g. a `cache/` directory of thousands of hash-named files), large transient intermediates, model checkpoints, or scratch downloads — list regex patterns for them in the `upload_ignore_regexes` output field. Each pattern is matched against a path RELATIVE to your workspace root in POSIX form (e.g. `(^|/)cache/`, `(^|/)checkpoints/`). They apply on top of the built-in exclusions; leave the field empty if every workspace file should be published. Do NOT use this to hide real deliverables (code, results, datasets the paper relies on) — only genuine cache/scratch bulk.
</repo_upload_exclusions>

Research everything specified in the artifact plan, but you may also investigate additional relevant aspects beyond what's listed. Investigate this question thoroughly.

---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "ResearchExpectedFiles": {
      "description": "All expected output files from research artifact.",
      "properties": {
        "output": {
          "description": "Path to research output JSON. Example: 'research_out.json'",
          "title": "Output",
          "type": "string"
        }
      },
      "required": [
        "output"
      ],
      "title": "ResearchExpectedFiles",
      "type": "object"
    },
    "Source": {
      "description": "A source used in the research.",
      "properties": {
        "index": {
          "description": "Citation number (1, 2, 3, ...)",
          "title": "Index",
          "type": "integer"
        },
        "url": {
          "description": "Full URL of the source",
          "title": "Url",
          "type": "string"
        },
        "title": {
          "description": "Title of the article/page",
          "title": "Title",
          "type": "string"
        },
        "summary": {
          "description": "Brief summary of what this source contributed",
          "title": "Summary",
          "type": "string"
        }
      },
      "required": [
        "index",
        "url",
        "title",
        "summary"
      ],
      "title": "Source",
      "type": "object"
    }
  },
  "description": "Research artifact \u2014 structured output + file metadata.\n\nConducts thorough web research using the aii-web-tools skill.\nReturns structured JSON output with citations.",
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
      "$ref": "#/$defs/ResearchExpectedFiles",
      "description": "All output files you created. Must include research_out.json with your research findings."
    },
    "upload_ignore_regexes": {
      "description": "Regex patterns for workspace paths that must NOT be published to the GitHub repo, matched against each file's path relative to this artifact's workspace root (POSIX form, e.g. 'cache/abc.json'). Applied ON TOP OF the deploy step's built-in exclusions. Use this for executor-specific caches, large transient intermediates, or content-addressed blob stores (e.g. a cache/ dir of thousands of hash-named files) that would bloat the repo. Examples: ['(^|/)cache/', '(^|/)\\\\.weight_cache/', '(^|/)checkpoints/']. Leave empty if every workspace file should be published.",
      "items": {
        "type": "string"
      },
      "title": "Upload Ignore Regexes",
      "type": "array"
    },
    "answer": {
      "description": "Comprehensive answer with NUMBERED CITATIONS. Cite sources by number: 'Claim [1].' or 'According to [2, 3]...'",
      "title": "Answer",
      "type": "string"
    },
    "sources": {
      "description": "All sources used, with index matching citation numbers in answer",
      "items": {
        "$ref": "#/$defs/Source"
      },
      "title": "Sources",
      "type": "array"
    },
    "follow_up_questions": {
      "description": "2-3 follow-up questions that emerged from the investigation",
      "items": {
        "type": "string"
      },
      "title": "Follow Up Questions",
      "type": "array"
    }
  },
  "required": [
    "out_expected_files",
    "answer",
    "sources",
    "follow_up_questions"
  ],
  "title": "ResearchArtifact",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `./.terminal_claude_agent_struct_out.json`.
````

### [2] HUMAN-USER prompt · 2026-06-18 20:14:47 UTC

```
Develop a lightweight MinHash-based near-duplicate text detector and evaluate precision/recall on a small benchmark.
```

### [3] SKILL-INPUT — aii-web-tools · 2026-06-18 20:14:55 UTC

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

### [4] SYSTEM-USER prompt · 2026-06-18 20:21:57 UTC

```
<validation-feedback>
Attempt 1 failed validation.

Schema validation found 1 problem — fix ALL of them at once:
  - at `layman_summary`: 'Surveyed 5 public datasets for testing a hypothesis about detecting duplicate text using Heaps Law curves and MinHash signatures. Found 3 excellent candidates: W4NT3D (adversarial typos, 400k pairs), NEWS-COPY (real news OCR noise, 122k pairs), and PAN-PC-11 (plagiarism, 61k pairs). All are free, no special software needed, and can be evaluated in under 15 minutes total.' is too long (at most 250 characters, got 373)
Every required field must be present and every field type must match the schema.

Please use the Write tool to overwrite `.terminal_claude_agent_struct_out.json` with corrected JSON. Do not invent new fields; match the schema you were given.
</validation-feedback>
```

### [5] SYSTEM-USER prompt · 2026-06-18 20:22:39 UTC

```
<verification_failed>
Your research output failed verification (attempt 1/10).
</verification_failed>

<schema_errors>
JSON SCHEMA ERRORS:
  - research_out.json: Missing required 'answer' field
  - research_out.json: Source 0 missing 'index'
  - research_out.json: Source 0 missing 'summary'
  - research_out.json: Source 1 missing 'index'
  - research_out.json: Source 1 missing 'summary'
  - research_out.json: Source 2 missing 'index'
  - research_out.json: Source 2 missing 'summary'
  - research_out.json: Source 3 missing 'index'
  - research_out.json: Source 3 missing 'summary'
  - research_out.json: Source 4 missing 'index'

Fix: research_out.json must have:
     {
       "answer": "comprehensive answer with [1], [2] citations",
       "sources": [{"index": 1, "url": "...", "title": "...", "summary": "..."}],
       "follow_up_questions": ["Question 1?", "Question 2?"],
       "summary": "what was found"
     }

     Each citation [N] in answer MUST match a source with that index.
</schema_errors>

<content_warnings>
CONTENT ISSUES:
  - research_out.json: 'answer' is too short

Fix: Ensure answer is comprehensive, has proper citations, and all sources are cited.
</content_warnings>

<task>
FIX ISSUES:
1. Output valid research_out.json with all required fields
2. Ensure every factual claim has a numbered citation [1], [2], etc.
3. Ensure every source has a matching citation in the answer
</task>
```
