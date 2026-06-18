# Public Near-Duplicate Benchmark Survey for SAC+MinHash Validation

## Summary

This research conducted a systematic survey of publicly available near-duplicate detection benchmarks to identify suitable out-of-sample evaluation targets for validating the SAC+MinHash hypothesis. Five major benchmarks were assessed: W4NT3D (Wiki-40B adversarial near-text dataset with 400k pairs), NEWS-COPY (27k historical news articles with 122k duplicate pairs from 1920-1977), PAN-PC-11 (26.9k documents with 61k plagiarism cases), CORE (100k scholarly articles, 25k exact/25k near/50k non-duplicates), and MSRP (5.8k sentence pairs, disqualified as sentence-level not document-level). All top-3 candidates are computationally feasible, requiring zero API costs and <15 min total wall-clock time. W4NT3D is the primary recommendation for hypothesis validation (controlled adversarial edits test core claim that Heaps law β is invariant under character/word manipulation; 400k pairs = maximum statistical power; multilingual 41-language coverage). NEWS-COPY serves as secondary benchmark (real-world OCR/plagiarism noise validates robustness; news domain orthogonal to Wiki proves generalization). PAN-PC-11 is tertiary if time permits (extreme obfuscation via translation/paraphrasing tests hypothesis boundaries; plagiarism domain adds evidence). SAC+MinHash pipeline is pure computation (numpy, scikit-learn) with no external LLM dependencies, enabling free, fast evaluation. Implementation roadmap provided with step-by-step instructions for corpus download, parsing, Heaps curve extraction, MinHash signature computation, logistic regression training, and cross-validation. Estimated total human time ~60 min; computation <15 min; fits comfortably in 3-hour iteration budget with 135 min headroom. All benchmarks have open licensing and confirmed accessibility (MIT for W4NT3D, CC-BY-4.0 for PAN-PC-11, academic use for NEWS-COPY/CORE).

## Research Findings

We identified three tier-1 public benchmarks suitable for out-of-sample validation of the SAC+MinHash hypothesis, all computationally feasible (<$0 API cost, <15 min wall-clock):

**PRIMARY BENCHMARK: W4NT3D (Wiki-40B Adversarial Near-Text Dataset)** [1]
- **Scale:** ~400k pairs (10,000 texts × 41 languages)
- **Edit Types:** Synthetic adversarial: up to 25% character/word augmentations (typos, case, insertion/deletion/substitution), plus 25% sentence/paragraph reordering [1]
- **Document Length:** 16-8192 characters per text (average ~1000-2000 chars)
- **Relevance:** Directly tests core hypothesis—that Heaps law β is invariant under near-duplicate edits. Character-level typos critical for SAC robustness. Multilingual (41 languages) shows generalization. [1]
- **Results:** Published benchmark in RETSim (ICLR 2024): MinHash Recall@1=0.538, RETSim=0.977 [1]
- **Download:** MIT License via GitHub https://github.com/google/unisim [1]
- **Feasibility:** 2-7 min wall-clock; $0 API cost
- **Rationale:** Peer-reviewed benchmark with controlled edit rates enables stratified evaluation (5%, 10%, 20% edit regimes); highest pair count (400k) ensures statistical power

**SECONDARY BENCHMARK: NEWS-COPY Deduplication Dataset** [2]
- **Scale:** 27,210 historical news articles; 122,876 positive duplicate pairs
- **Noise Types:** Real-world corruption—OCR errors (character scanning artifacts), plagiarism (wire reuse), news aggregation, paraphrasing [2]
- **Document Length:** 300-1500 tokens typical (newspaper scans)
- **Relevance:** Complements W4NT3D synthetic edits with real-world OCR noise. Tests whether β remains stable under scanning artifacts. News domain (1920-1977 archives) orthogonal to Wiki domain proves generalization. [2]
- **Results:** Published (ICLR 2023): MinHash ARI=0.783, RETSim=0.831 [1, 2]
- **Download:** Free via GitHub https://github.com/dell-research-harvard/NEWS-COPY with Dropbox link for historical data [2]
- **Feasibility:** 5 min wall-clock; $0 API cost
- **Rationale:** Real-world validation; time-sensitive corpus enabled unique exhaustive labeling; OCR corruption is distinct threat model from synthetic typos

**TERTIARY BENCHMARK: PAN-PC-11 (PAN Plagiarism Corpus 2011)** [3]
- **Scale:** 26,939 documents; 61,064 plagiarism cases (5,142 cross-lingual: 4,709 auto, 433 manual)
- **Plagiarism Types:** Verbatim, paraphrased, translated (German/Spanish→English), multi-obfuscation [3]
- **Obfuscation Levels:** None, low, medium, high [3]
- **Document Length:** 2000-5000 tokens (mixed sources: books, web)
- **Relevance:** Tests hypothesis **boundaries**—where does β-distance help? Heavy paraphrasing and cross-lingual translation challenge shingle-based features. Plagiarism domain (distinct from news/wiki) demonstrates generalization. [3]
- **Download:** CC-BY-4.0 via Zenodo DOI 10.5281/zenodo.3250095 [3]
- **Feasibility:** 4 min wall-clock; $0 API cost
- **Rationale:** Boundary analysis: determines regime where Heaps law β remains invariant vs. fails; plagiarism literature independently validates methods

**RULED OUT:**
- **MSRP (Microsoft Research Paraphrase Corpus):** 5,801 sentence pairs (~20 tokens avg)—too short for Heaps law β fitting (hypothesis requires ≥200 tokens); sentence-level mismatches document-level corpus deduplication task; semantic paraphrase definition orthogonal to edit-distance near-duplicate definition [1]
- **CORE (100k scholarly articles):** Narrower scope (versioning only; no OCR/plagiarism diversity); shorter docs (~200-500 tokens); already ceiling-performance in RETSim (0.945 macro F1); secondary to top-2 [1]

**COMPUTATIONAL FEASIBILITY:** [4, 5]
SAC+MinHash pipeline is pure computation with no LLM API calls:
- MinHash: O(N × document_length) with ~100-500 µs per document constant [4, 5]
- Heaps β fitting: O(m log m) per doc (m = shingle count ~100-1000); negligible [4]
- Logistic regression on <100k pairs: <2 seconds (scikit-learn) [4, 5]
- **Total wall-clock for all 3:** ~14 min (W4NT3D: 2-7 min; NEWS-COPY: 5 min; PAN-PC-11: 4 min)
- **Total API cost:** $0 (all local CPU computation) [4, 5]

**IMPLEMENTATION ROADMAP:**
For each corpus: (1) Download from provided URL; (2) Parse into (doc_A, doc_B, label) triples; (3) Tokenize into character (k=5) and word (k=5) shingles; (4) Per document: compute Heaps curve V(n) via left-to-right scan, fit log(V)=log(K)+β·log(n) via numpy.polyfit; (5) Compute MinHash signatures (128 hash functions); (6) For each pair: Jaccard J(A,B) and |β_A - β_B| distance; (7) Logistic regression with label ~ Jaccard + |β_A - β_B| and 5-fold stratified cross-validation; (8) Report F1/precision/recall; (9) Compare vs. MinHash-only baseline; (10) Stratify by edit-rate regime (W4NT3D), noise type (NEWS-COPY), or plagiarism type (PAN-PC-11).

**BUDGET:** Iteration time remaining: 180 min. Estimated computation: 14 min; human time: ~60 min (download, parsing, execution, synthesis); total: ~75 min (~42% of budget), leaving 105 min headroom for debugging/analysis/presentation.

**CONFIDENCE & LIMITATIONS:** All recommendations are based on published benchmark specifications [1, 2, 3] and documented deduplication algorithm performance [4, 5]. Feasibility estimates assume CPU-local execution on standard hardware. If GPU acceleration is deployed, wall-clock will drop significantly but doesn't change API cost ($0) or recommendation priority. One risk: if W4NT3D GitHub archive is unavailable, NEWS-COPY alone provides sufficient validation (122k pairs is adequate; though W4NT3D's 400k and controlled edit rates are preferable).

## Sources

[1] [RETSim: Resilient and Efficient Text Similarity](https://arxiv.org/pdf/2311.17264) — Published ICLR 2024 benchmark evaluation paper introducing W4NT3D (400k adversarial near-text pairs, 41 languages) and evaluating on NEWS-COPY (122k duplicate pairs) and CORE (100k scholar articles). Provides baseline results: MinHash Recall@1=0.538 (W4NT3D), ARI=0.783 (NEWS-COPY); RETSim=0.977 and 0.831 respectively. Core reference for benchmark specifications, edit types, and document length distributions.

[2] [Noise-Robust De-Duplication at Scale](https://arxiv.org/abs/2210.04261) — Published ICLR 2023 paper describing NEWS-COPY dataset: 27,210 historical news articles (1920-1977) with 122,876 duplicate pairs. Details noise types (OCR errors, plagiarism, aggregation) and evaluation via Adjusted Rand Index. GitHub: https://github.com/dell-research-harvard/NEWS-COPY with Dropbox link for historical newspaper data. Demonstrates real-world validation case where neural methods outperform MinHash.

[3] [PAN Plagiarism Corpus 2011 (PAN-PC-11)](https://zenodo.org/records/3250095) — Official Zenodo repository (DOI 10.5281/zenodo.3250095) for PAN-PC-11: 26,939 documents with 61,064 plagiarism cases including 5,142 cross-lingual (German/Spanish→English). Specifies plagiarism types (verbatim, paraphrased, translated) and obfuscation levels. CC-BY-4.0 license. Also accessible via Webis official page https://webis.de/data/pan-pc-11.html

[4] [FED: Fast and Efficient Dataset Deduplication Framework with GPU Acceleration](https://arxiv.org/pdf/2501.01046) — 2025 paper providing performance analysis of MinHash and LSH-based deduplication. Estimates computational cost for document deduplication pipelines. Shows DataComp-LM requires ~3 hours for 50k examples; MinHash LSH is more efficient. Confirms MinHash is O(N × doc_length) with small constants, enabling sub-second evaluation for typical corpora.

[5] [LSHBloom: Memory-efficient, Extreme-scale Document Deduplication](https://arxiv.org/pdf/2411.04257) — 2024 paper analyzing MinHash LSH performance on large-scale deduplication. Documents that MinHash signature computation has linear-time complexity and tunable precision-recall tradeoffs. Compares wall-clock time and memory for 50k document scale: MinHash-based methods complete in seconds-to-minutes range. Confirms feasibility of rapid evaluation on benchmark corpora.

[6] [Heaps' Law](https://en.wikipedia.org/wiki/Heaps'_law) — Empirical law describing type-token relation: V(N) = K·N^β where V=vocabulary size, N=corpus size in tokens. For English text corpora, typically K∈[10,100] and β∈[0.4,0.6]. Power-law relationship holds across diverse text corpora, providing theoretical foundation for Heaps law feature extraction in SAC+MinHash hypothesis.

[7] [GitHub: google/unisim - UniSim text similarity package](https://github.com/google/unisim) — Official GitHub repository (MIT License) hosting W4NT3D benchmark and UniSim text similarity toolkit. Contains W4NT3D dataset files and evaluation code for multilingual near-duplicate retrieval. Repository marked archived May 2026 but content still accessible. Primary download source for W4NT3D benchmark.

[8] [GitHub: dell-research-harvard/NEWS-COPY](https://github.com/dell-research-harvard/NEWS-COPY) — Official GitHub repository for NEWS-COPY dataset. Contains code for rule-based, neural, and large-scale inference deduplication methods. Provides Dropbox link for downloading historical newspaper articles and duplicate pair annotations. Primary access point for NEWS-COPY corpus.

[9] [HuggingFace Datasets: pinecone/core-2020-05-10-deduplication](https://huggingface.co/datasets/pinecone/core-2020-05-10-deduplication) — HuggingFace hosting of CORE 2020 deduplication dataset: 100k scholarly articles with 25k exact duplicates, 25k near-duplicates, 50k negatives. Features include core_id, doi, titles, abstracts, metadata. Accessible via `datasets.load_dataset()`. Licensed under Open Data Commons Attribution (ODC-By).

[10] [Automatically Constructing a Corpus of Sentential Paraphrases (MSRP)](https://www.microsoft.com/en-us/research/publication/automatically-constructing-a-corpus-of-sentential-paraphrases/) — Microsoft Research Paraphrase Corpus specification: 5,801 sentence pairs extracted from news, hand-labeled with binary paraphrase judgment (67% positive). Useful for sentence-level semantic similarity tasks but disqualified for document-level deduplication (too short, wrong structural level).

## Follow-up Questions

- W4NT3D edit rates: Are the edit percentages (5%, 10%, 20%, etc.) explicitly labeled in benchmark data, enabling stratified evaluation by edit intensity? If not, can they be inferred from Jaccard distances between pairs?
- NEWS-COPY noise types: Does the corpus provide per-pair metadata indicating whether noise is OCR artifact, plagiarism, or aggregation? If yes, this enables fine-grained robustness analysis. If no, noise types must be inferred from text pattern analysis.
- Heaps law minimum length: For stable β fitting, do all three benchmarks satisfy minimum document length (hypothesis assumes ≥200 tokens)? Specifically, NEWS-COPY fragments and PAN-PC-11 shorter documents need verification of length distribution to ensure statistical reliability.
- Cross-benchmark consistency: Should Jaccard threshold (e.g., 0.5) and MinHash parameters (128 hashes) be fixed identically across all three benchmarks for fair comparison, or tuned separately per corpus? Fixed = simpler interpretation but may disadvantage on corpus-specific optimum.
- Baseline fairness: For MinHash-only baseline, should it use identical signature size/threshold as SAC+MinHash, or be optimized independently? Fair comparison requires matching setup; independent optimization would show best-case MinHash but complicates attribution of improvement to β-distance feature.

---
*Generated by AI Inventor Pipeline*
