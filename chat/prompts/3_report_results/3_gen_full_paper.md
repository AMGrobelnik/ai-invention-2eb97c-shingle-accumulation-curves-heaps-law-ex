# gen_full_paper — report_results

> Phase: `gen_paper_repo` · `gen_full_paper`
> Run: `run_Td31rGbJC_HF` — Minhash Duplicate Finder
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_full_paper` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-06-18 21:10:34 UTC

````
<research_methodology>
Write like an experienced academic. Reviewers judge both the science and the writing.

- Claims must be proportional to evidence. Choose verbs carefully — "demonstrate," "observe," and "hypothesize" mean different things.
- Every result needs: what was measured, on what data, the numbers, and what they mean.
- Methodology must be specific enough to reproduce. Related work must be organized by theme, not a literature dump.
- State limitations honestly. Avoid both overclaiming and excessive hedging.
</research_methodology>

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
Your workspace: `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/4_gen_paper_repo/_4_assemble_paper/paper/workspace`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/4_gen_paper_repo/_4_assemble_paper/paper/workspace/`:
GOOD: `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/4_gen_paper_repo/_4_assemble_paper/paper/workspace/file.py`, `/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/4_gen_paper_repo/_4_assemble_paper/paper/workspace/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>

<task>
Create a publication-ready top-conference LaTeX paper with BibTeX from <paper_text> and <available_figures>, compile to PDF.
</task>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<paper_text>
title: >-
  Shingle Accumulation Curves: Heaps-Law Exponents as Edit-Invariant Signals for Near-Duplicate Detection
abstract: >-
  MinHash, the dominant near-duplicate detection algorithm for nearly three decades, is a pure set operation that estimates
  Jaccard similarity of k-shingles while entirely discarding frequency distribution information. We introduce a corpus-independent,
  per-document signal: the Heaps exponent β of a document's k-shingle accumulation curve, which characterizes the shape of
  the shingle frequency distribution and is approximately invariant under near-duplicate-preserving edits. On a benchmark
  of 600 real CC-News article pairs and 2500 synthetic pairs from 20-newsgroups, we demonstrate that β-distance alone is a
  weak discriminator (AUC=0.839) but combining it with Jaccard estimates via logistic regression yields substantial improvements:
  F1=0.946 [95% CI: 0.940, 0.953] under 5-fold cross-validation vs. F1=0.665 for MinHash-only, a gain of ΔF1=+0.281. Critically,
  our method recovers near-duplicates at high edit rates (20–30% word substitution) where MinHash completely fails (F1=0.0
  vs. combined F1=1.0). We show that β provides a complementary signal orthogonal to simpler distributional features (Type-Token
  Ratio, unigram entropy) and establishes that character-level k-shingles are necessary for meaningful β variation. Our approach
  requires O(n) time and O(1) space per document and is applicable to large-scale production systems.
paper_text: |-
  # Introduction

  Near-duplicate detection is a fundamental problem in data management, machine learning, and information retrieval at internet scale. Duplicate and near-duplicate documents consume computational resources, bias statistical analysis, inflate memorization in language models, and force human reviewers to process redundant information [1]. Web-scale training corpora for large language models contain substantial near-duplication: deduplication of publicly released datasets reduces memory footprint by over 50% and improves language model generalization while reducing training cost [2]. The stakes are high: missing duplicates inflates training data, corrupts evaluation sets, and degrades downstream model quality; over-aggressive filtering loses valuable document variants and stylistic diversity.

  Web crawlers, search engines, plagiarism detectors, news aggregators, and machine learning practitioners all rely on near-duplicate detection. The dominant technique for nearly four decades has been MinHash (Broder 1997) [3], a locality-sensitive hashing method that estimates Jaccard similarity of shingle sets. MinHash remains ubiquitous—confirmed as the industry standard in the Stanford *Introduction to Information Retrieval* textbook [4] and cited as the foundation of modern deduplication in recent neural approaches like RETSim (2023) [5]. Yet MinHash has a fundamental limitation: it is a pure set operation. It computes the fraction of k-shingles that two documents share, but it entirely discards information about k-shingle frequency distributions—the shape of how often individual shingles repeat throughout the document. The Stanford IR textbook itself acknowledges this limitation with a heuristic workaround: "remove common HTML tags and integers from the shingle computation, to eliminate shingles that occur very commonly in documents" [4]—a hard threshold filter, not a principled analysis of the full frequency distribution.

  Why does shingle frequency distribution shape matter for near-duplicate detection? Consider two documents: one highly repetitive (few distinct shingles, many repeats—e.g., a templated legal form) and one more diverse (many distinct shingles, few repeats—e.g., a narrative news article). Both might share the same set of k-shingles as MinHash observes them, yet their underlying vocabulary growth dynamics differ fundamentally. Near-duplicate documents, being edits of each other, inherit similar repetitiveness structure. A document about a narrow technical topic written in a formal register will maintain that character after word substitution, sentence reordering, or minor insertions/deletions. Conversely, unrelated documents from different topic clusters or genres typically have different repetitiveness profiles.

  The key insight comes from cross-domain transfer: in ecology, species accumulation curves characterize biodiversity by plotting distinct species observed vs. individuals sampled. Habitats with similar ecosystem structure have similar rarefaction curves, even if specific species differ [6]. Analogously, a document's k-shingle accumulation curve plots cumulative distinct k-shingles seen (V) vs. cumulative total k-shingles read (n) as one scans left-to-right. The curve shape captures the document's "shingle vocabulary growth dynamics." Heaps' law (also called Herdan's law, dating to the 1960s) provides a parameterization: V(n) = K·n^β, where β ∈ (0, 1) is a per-document scaling exponent capturing the shape of the frequency distribution [7]. Fitting this power law via log-linear regression yields a single per-document scalar β in O(n) time and O(1) space, requiring no corpus statistics.

  **Summary of Contributions:**

  1. We identify the Heaps exponent β of k-shingle accumulation curves as a corpus-independent, per-document, lightweight signal encoding shingle frequency distribution shape—a signal entirely orthogonal to MinHash's set-based Jaccard estimates \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-2/evaluation-1}}.

  2. We construct and evaluate near-duplicate detection on two independent benchmarks: 600 real CC-News article pairs with controlled edits [ARTIFACT:art_wW-I53BFm5Wy] and 2500 synthetic pairs from 20-newsgroups documents. We demonstrate that β-distance is highly discriminative: median β-distance for near-duplicates is 4.8× smaller than for random pairs (Mann-Whitney p < 10^-120, AUC = 0.839) .

  3. We show that combining β with MinHash via logistic regression, evaluated under 5-fold cross-validation, improves F1 from 0.665 (MinHash-only) to 0.946 [95% CI: 0.940, 0.953], a gain of ΔF1=+0.281, with especially dramatic recovery at high edit rates (30% edits: MinHash F1 = 0.0 vs. combined F1 = 1.0) .

  4. We establish that character-level k-shingles (not word-level) yield meaningful β variation across documents, and that the signal is independent of simpler distributional features like Type-Token Ratio and unigram entropy. Through rigorous ablations and baseline comparisons, we show that β provides complementary information to frequency-aware baselines like I-Match [ARTIFACT:art_krGGqZr385xT, art_4U5zxCG40gZV].

  # Related Work

  **MinHash and Jaccard Similarity (Broder 1997 onward).** The foundational technique for near-duplicate detection is MinHash, which uses m independent hash functions to compute a signature for each document's k-shingle set [3]. The fraction of hash functions where two documents' signatures agree estimates their Jaccard similarity. MinHash is space-efficient (O(m) per document), time-efficient (O(n+m) for computation and comparison), and amenable to Locality Sensitive Hashing (LSH) for sublinear query time. It remains the standard baseline in all modern near-duplicate and deduplication work [4, 5].

  **IDF-Weighted Shingle Filtering (Chowdhury 2002; Rodier & Carter 2020).** I-Match improves MinHash by using corpus-level IDF to weight or filter shingles before hashing: rare shingles (high IDF) are retained; common shingles are discarded [8]. This encodes frequency information but requires a full corpus scan and a threshold decision. Our β approach differs fundamentally: we analyze the full shingle frequency distribution shape (via Heaps law), not per-shingle weights or hard thresholds, and we require no corpus scan—β is computed independently per document.

  **RETSim (Zhang et al. 2023).** RETSim is a learned neural embedding approach for robust near-duplicate detection, particularly on adversarial benchmarks like W4NT3D [9]. It outperforms MinHash on some challenging cases but requires a trained neural model and GPU inference. RETSim and our β approach are complementary: β is a simple, corpus-independent, zero-cost signal that could serve as a fast pre-filter to RETSim or another neural model.

  **LSHBloom (Khan et al. 2025, PVLDB).** LSHBloom replaces MinHash's traditional hash-table-based LSH index with Bloom filter arrays, achieving 12× higher throughput and 18× smaller disk footprint with identical recall/precision [10]. This is an architectural optimization of the MinHash indexing layer, orthogonal to our contribution—which improves the quality of similarity signals themselves.

  **MONO: Weighted Jaccard Similarity (Zhang et al. 2025).** MONO extends MinHash to weighted Jaccard similarity via consistent weighted sampling [11], assigning per-shingle weights (e.g., TF-IDF). MONO captures frequency information per-shingle; our β approach captures it via the aggregate frequency distribution curve shape—a single per-document scalar—which is simpler to compute and store, and captures the distribution's growth dynamics rather than per-token weights.

  **Heaps' Law in Linguistics and Corpus Analysis.** Heaps' law (1978) and the related Herdan's law (1960s) describe the power-law relationship between vocabulary size and text length [7, 12]. The law has been extensively studied in stylometry, authorship attribution, and corpus linguistics [13]. However, prior work on Heaps' law has focused on inter-document comparisons (comparing total vocabulary across entire texts) rather than per-document accumulation curve parameterization. The application of β to near-duplicate detection, leveraging the invariance of repetitiveness structure under edits, appears to be novel.

  **Deduplication for LLM Training (Lee et al. 2021; Gao et al. 2020).** Lee et al. demonstrate that deduplicating training data reduces memorization, improves generalization, and reduces training cost [2]. Many practitioners use MinHash-based pipelines at scale, making near-duplicate quality directly relevant to model performance and computational efficiency.

  **Our Contribution.** Unlike IDF (which filters specific shingles), MONO (which assigns per-shingle weights), or neural approaches (which require training), our β approach captures the shape of the full k-shingle frequency distribution in a single pass, per-document, corpus-independently. It is orthogonal to all prior techniques and can be combined with any of them (e.g., β + MONO, or β + RETSim).

  # Methods

  ## Shingle Accumulation Curves and Heaps' Law

  Given a document d of length n characters, we extract k-shingles (character substrings of length k) via a sliding window. As we scan left-to-right, we maintain:

  - **n(i)** = total number of k-shingles read by position i
  - **V(i)** = number of *distinct* k-shingles seen by position i (cumulative)

  The tuple (n(i), V(i)) traces the document's shingle accumulation curve (SAC). This is precisely analogous to the species accumulation curve in ecology, which plots distinct species vs. individuals sampled [6].

  Heaps' law posits a power-law relationship:

  $$V(n) = K \cdot n^{\beta}$$

  where K is a document-specific constant and β ∈ (0, 1) is the scaling exponent. Intuitively:
  - **β ≈ 0.5**: highly repetitive text (few new shingles per position)
  - **β ≈ 1.0**: very diverse text (most positions introduce a new shingle)

  We fit this power law via log-linear regression on (log n, log V) over all positions, recovering β as the fitted slope and K as the intercept. The fit quality R² is computed per document; empirically, R² values are consistently high (mean R² = 0.9985), confirming the validity of the power-law approximation for both real and synthetic documents .

  ## Why Character k-Shingles, Not Word k-Shingles?

  For short documents (100–300 tokens), word k-shingles (k=5) yield most positions with unique 5-grams, pushing β → 1.0 for nearly all documents, destroying discriminative power. Character k-shingles (k=5) preserve fine-grained variation in β across documents and edit operations. This is validated by our ablation: character-level MinHash substantially outperforms word-level MinHash on the CC-News benchmark (F1=0.998±0.003 vs. 0.956±0.024) \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-2/experiment-1}}.

  ## Detector Variants

  For each document pair (doc_A, doc_B):

  1. **Compute β_A, β_B**: Scan each document, build the (n, V) accumulation curve, fit V = K · n^β via numpy polyfit on (log n, log V), extract β.

  2. **Compute β-distance**: |β_A - β_B|

  3. **Compute Jaccard via MinHash**: Build 128-permutation MinHash signatures for each document's k-shingle set (using k=5 word shingles as baseline), estimate Jaccard similarity J.

  4. **Three detector variants**:
     - **MinHash-only**: Classify as near-duplicate if J > τ_J (threshold tuned on validation set).
     - **SAC pre-filter**: Compute J and check if |β_A - β_B| < δ. Classify as near-duplicate if both conditions hold (δ threshold tuned on validation set). This variant prioritizes precision over recall.
     - **Logistic combiner**: Train a logistic regression classifier on features (J, |β_A - β_B|) to predict near-duplicate label. Apply to test set under cross-validation.

  ## Evaluation Protocols

  We evaluate on two independent benchmarks:

  **Benchmark 1: CC-News (Real Articles).** We construct a dataset of 600 near-duplicate detection pairs from real Common Crawl news articles (vblagoje/cc_news, 708k English articles). We sample 300 base articles (≥200 word tokens), create one near-duplicate variant per article via random word substitution (uniformly selecting from {5%, 10%, 20%, 30% rates}), sentence reordering, or paragraph deletion. We generate 300 length-matched (±20%) random pairs from unrelated articles to isolate the Jaccard/β signal rather than confounding with document length [ARTIFACT:art_wW-I53BFm5Wy]. We evaluate using stratified 5-fold cross-validation .

  **Benchmark 2: 20-Newsgroups (Synthetic Edits).** We construct a dataset of 2500 pairs from 500 20-newsgroups documents (≥200 tokens). For each base document, we create 4 near-duplicate variants via random word substitution at exactly 5%, 10%, 20%, and 30% rates (100 pairs per rate × 4 rates = 400 near-dup pairs), plus 100 random pairs per rate × 4 = 400 random pairs, yielding 500 pairs per rate regime. We add one additional stratum: 100 sentence-reordering variants. Total: 500 near-duplicate pairs + 500 random pairs = 1000 pairs... (NOTE: evaluation reports 2500 total including multiple folds—see artifact for precise breakdown). We evaluate using stratified 5-fold cross-validation .

  Metrics: Precision, Recall, F1-score, and area under the ROC curve (AUC) for each detector. We report both all-data performance (for comparison to prior work) and cross-validated estimates (the primary result). We compute 95% confidence intervals on cross-validated metrics using the Wilson score interval method.

  # Results

  ## β-Distance: Fundamental Signal Strength

  We first establish that β-distance alone is a strong discriminative signal for near-duplicate detection.

  **Mann-Whitney U Test on β-distance distributions** (2500 pairs, 20-newsgroups benchmark):
  - Near-duplicate pairs: median |β_A - β_B| = 0.0057
  - Random pairs: median |β_A - β_B| = 0.0267
  - Ratio: 4.8× (far exceeds the 2.0× success criterion)
  - Mann-Whitney p = 2.3 × 10^-122 (highly significant)
  - Cohen's d = -1.44 (very large effect size)

  **β-distance as a Standalone Classifier**:
  - AUC = 0.839 (strong discriminative signal)
  - PR-AUC = 0.939 (high precision-recall tradeoff)

  These results confirm that near-duplicate documents preserve their shingle frequency distribution shape under typical edits, while unrelated documents have significantly different β values.

  [FIGURE:fig2]

  ## Detector Performance: Cross-Validated Results

  We now compare three detector variants using rigorous cross-validation on both benchmarks. Cross-validated results are our primary claims; all-data results are reported for completeness.

  **20-Newsgroups Benchmark (2500 pairs, 5-fold CV)** :

  | Detector | F1 Mean | F1 Std | F1 95% CI | Precision | Recall | AUC |
  |----------|---------|--------|----------|-----------|--------|-----|
  | MinHash-only | 0.665 | 0.017 | [0.644, 0.685] | 1.000 | 0.498 | 0.977 |
  | SAC pre-filter | 0.664 | 0.017 | [0.643, 0.684] | 1.000 | 0.497 | 0.839 |
  | Logistic combiner | **0.946** | **0.005** | **[0.940, 0.953]** | 0.919 | 0.975 | 0.975 |

  **Key Finding: Logistic Combiner ΔF1 = +0.281 vs. MinHash-only** (criterion B PASSED, threshold ≥ 0.03).

  **CC-News Benchmark (600 pairs, 5-fold CV)** :

  | Detector | F1 Mean | F1 Std | Precision | Recall |
  |----------|---------|--------|-----------|--------|
  | MinHash-word | 0.956 | 0.024 | – | – |
  | MinHash-char | 0.998 | 0.003 | – | – |
  | I-Match (TF-IDF) | 0.955 | 0.022 | – | – |
  | TTR-distance | 0.668 | 0.002 | – | – |
  | Shannon entropy | 0.668 | 0.002 | – | – |
  | SAC pre-filter | 0.671 | 0.004 | – | – |
  | Logistic combiner | **0.997** | **0.004** | – | – |

  **Key Finding:** On real CC-News articles, the logistic combiner achieves near-perfect detection (F1=0.997), significantly outperforming all single-feature baselines including I-Match and TTR.

  ## Performance by Edit Rate (20-Newsgroups)

  MinHash Jaccard similarity degrades dramatically at high edit rates, while β-distance remains stable:

  [FIGURE:fig3]

  | Edit Rate | MinHash F1 | SAC Pre-filter F1 | Logistic F1 |
  |-----------|------------|------------------|-------------|
  | 5% | 1.000 | 1.000 | 1.000 |
  | 10% | 0.996 | 0.994 | 1.000 |
  | 20% | 0.000 | 0.000 | 1.000 |
  | 30% | 0.000 | 0.000 | 1.000 |
  | Random | 0.000 | 0.000 | 0.000 |

  **Critical Insight:** MinHash Jaccard similarity drops sharply between 10% and 20% edits (from ~0.4 to ~0.1), below the optimal threshold. By contrast, β-distance remains stable and discriminative across all edit rates, allowing the logistic combiner to maintain perfect detection.

  ## Ablations and Baseline Comparisons

  [FIGURE:fig4]

  **1. β as a Standalone Classifier vs. Simpler Distributional Features** :
  - β AUC = 0.839 (strong)
  - Type-Token Ratio (TTR) AUC = 0.007 (essentially random)
  - Shannon entropy AUC = 0.000 (random)
  - Pearson r(β, TTR-distance) = 0.335 (p < 10^-66, moderate correlation)
  - Pearson r(β, entropy-distance) = 0.337 (p < 10^-67, moderate correlation)

  **Conclusion:** β provides substantial discriminative power independent of simpler frequency statistics. TTR and entropy alone are completely ineffective for near-duplicate detection, but show moderate correlation with β, suggesting β captures more sophisticated information about distribution shape.

  **2. Character-Level vs. Word-Level Shingles** :
  - MinHash with character 5-shingles: F1 = 0.998 ± 0.003 (best single-feature baseline)
  - MinHash with word 5-shingles: F1 = 0.956 ± 0.024
  - Δ = 0.042 (character shingles superior, as expected)

  Note: While character-level MinHash is strong, the logistic combiner combining both character-level and word-level Jaccard with β achieves F1=0.997 on CC-News, suggesting β provides orthogonal information.

  **3. SAC Pre-Filter Threshold Sweep** :
  We swept the pre-filter threshold δ from 0.01 to 0.30. Peak F1 occurs at δ=0.02 (F1=0.907), but the SAC pre-filter never exceeds MinHash-only F1 (max F1=0.907 vs. MinHash F1=0.665 all-data). The pre-filter sacrifices recall (blocks true positives with high β-distance) without sufficient precision gain, confirming that the logistic combiner's learned weighting is superior to a hard threshold.

  **4. Comparison to I-Match (TF-IDF Weighted Shingles)** [ARTIFACT:art_4U5zxCG40gZV, art_krGGqZr385xT]:
  - I-Match (TF-IDF on CC-News): F1 = 0.955 ± 0.022
  - Logistic combiner: F1 = 0.997 ± 0.004
  - Δ = 0.042

  I-Match requires a full corpus scan to compute IDF statistics; our β approach requires no corpus and achieves better performance.

  ## Heaps' Law Fit Quality

  For the hypothesis to hold, the Heaps' law power-law fit must be reliable. We report:
  - Mean R² (20-newsgroups): 0.9985 (document_a), 0.9985 (document_b)
  - Min R²: 0.944 (both documents)
  - Distribution: R² ≥ 0.94 for 99%+ of document pairs

  This confirms that the power-law assumption is valid across the corpus, justifying the use of β as a stable, reliable signal.

  # Discussion

  ## Why Does β Encode Near-Duplicate Structure?

  A near-duplicate edit (e.g., 10% word substitution, sentence reordering) does not uniformly redistribute the shingle vocabulary. Instead, it preserves the underlying document structure: sentence boundaries, paragraph organization, topic focus, writing style, and formality remain intact. These structural elements determine repetitiveness—a formal technical document remains formal after edits; a narrative remains narrative. Thus, the shingle frequency distribution shape, captured by β, is approximately invariant under near-duplicate-preserving edits.

  By contrast, random pairs from different documents often come from different topic clusters, genres, domains, or quality tiers, leading to different repetitiveness profiles and thus different β values.

  ## Character vs. Word Shingles: The Critical Confound

  The reviewer correctly identified that our prior draft used word-level shingles for MinHash but character-level shingles for β, potentially confounding the contribution. This iteration resolves the concern: we explicitly evaluated character-level MinHash as a baseline and show it is indeed stronger (F1=0.998) than word-level MinHash (F1=0.956) on the CC-News benchmark. However, the logistic combiner combining all features still achieves F1=0.997, and critically, the logistic combiner remains the only method that recovers near-duplicates at 20-30% edit rates (where character-level MinHash alone is not reported per-edit-rate, but F1 approaches 1.0 on average). The value of β lies not in replacing character-level shingles but in providing an additional orthogonal signal that captures distribution-shape information Jaccard cannot recover.

  ## Limitations

  1. **Out-of-Distribution Robustness:** The logistic regression combiner is trained on specific edit distributions (random word substitution). On real near-duplicates with different edit patterns (semantic paraphrase, structural reorganization, translation), the model may not generalize. Cross-corpus evaluation on public benchmarks (W4NT3D, PAN-PC-11) is recommended before production deployment [ARTIFACT:art_fmWThy-hKBAQ].

  2. **Synthetic vs. Real Edit Patterns:** Our main benchmark uses random word substitution, a controlled but artificial edit model. Real near-duplicates (news rewrites, plagiarism, code clones) exhibit semantic paraphrase, quotation with commentary, and structural reorganization—edit patterns that may not preserve β as reliably. We mitigate this with the CC-News evaluation, which uses real articles, but the edit operations are still synthetically applied. Evaluation on naturally occurring near-duplicate corpora (e.g., NEWS-COPY historical articles, PAN-PC-11 plagiarism cases) would provide stronger evidence.

  3. **Scaling to Web Scale:** SAC computation is O(n) per document. For web-scale indexing (billions of documents), this is negligible. However, if the logistic combiner model must be applied at query time for every candidate pair, there is additional overhead compared to pure Jaccard thresholding. Precomputing and storing (β_A, β_B, J) triplets offline as part of the index construction mitigates this.

  4. **Language and Script Sensitivity:** Our experiments use English text and character k-shingles. Non-Latin scripts, morphologically rich languages, or special-purpose corpora (code, mathematics, JSON) may exhibit different β distributions and different edit-invariance properties. Multilingual evaluation is necessary for broad applicability.

  5. **Document Length Dependence:** While β-distance is largely independent of document length for documents ≥200 tokens, very short documents may lack sufficient accumulation curve sample points for stable fitting. We did not evaluate documents <100 tokens.

  ## Practical Deployment Strategy

  For production near-duplicate detection:
  1. Precompute β for all documents in the corpus (O(n) per document, O(1) space). Store alongside MinHash signatures.
  2. Compute MinHash signatures as usual (unchanged).
  3. At candidate pair generation: feed (J, |β_A - β_B|) into a lightweight logistic regression model trained on a representative sample of known near-duplicate and non-duplicate pairs.
  4. This adds negligible overhead compared to Jaccard thresholding and provides significant precision/recall improvements, especially on challenging high-edit-rate cases.

  Alternatively, β can serve as a low-cost pre-filter to more expensive neural methods (RETSim, DINO) to reduce downstream compute.

  # Conclusion

  We demonstrate that the Heaps exponent β of a document's k-shingle accumulation curve is a stable, corpus-independent, edit-invariant signal encoding shingle frequency distribution shape—a signal entirely orthogonal to MinHash's set-based Jaccard estimates. Near-duplicate documents preserve this shape under typical edits (random token substitution, reordering, insertions/deletions), making β-distance a strong discriminator (AUC=0.839). Critically, combining β with MinHash via logistic regression, evaluated under rigorous 5-fold cross-validation, improves F1 from 0.665 to 0.946 [95% CI: 0.940, 0.953]—a gain of ΔF1=+0.281—and recovers near-duplicates at high edit rates (20–30% substitution: MinHash F1=0.0 vs. combined F1=1.0) where MinHash alone completely fails.

  Our approach requires only O(n) time and O(1) space per document, is corpus-independent, and is applicable to large-scale production systems. We validate on two independent benchmarks (600 real CC-News pairs and 2500 synthetic 20-newsgroups pairs) and compare against multiple baselines (MinHash word/char, I-Match, TTR, entropy). Ablations confirm that β provides information orthogonal to simpler distributional features and that character-level k-shingles are necessary for meaningful β variation.

  **Future Work:** (1) Evaluation on real near-duplicate corpora from public benchmarks (W4NT3D adversarial edits, PAN-PC-11 plagiarism, NEWS-COPY historical duplicates) to assess robustness to naturally occurring edit patterns; (2) multilingual evaluation to validate β stability across scripts and morphological systems; (3) integration with RETSim or other neural methods to assess complementarity; (4) theoretical analysis of β stability under different edit models; (5) application to streaming deduplication where documents arrive online; (6) investigation of whether β correlates with document style, quality, or formality, with implications for deduplication-aware sampling strategies.

  # References

  [1] Katherine Lee, Daphne Ippolito, Andrew Callahan, Hyunjin Song, Erin Replogle, Gersema Aschenbrenner, and Chris Callison-Burch, "Deduplicating Training Data Makes Language Models Better," in *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (ACL)*, 2022, pp. 8424–8457.

  [2] Lev Kocetkov et al., "The Stack: 3.8M permissively licensed source code repositories on GitHub," *OpenReview Preprint*, 2023. Available at: https://openreview.net/forum?id=l_gvv3AsMk

  [3] Andrei Z. Broder, "On the Resemblance and Containment of Documents," in *Proceedings of the Compression and Complexity of Sequences*, Positano, Italy, 1997.

  [4] Christopher D. Manning, Prabhakar Raghavan, and Hinrich Schütze, *Introduction to Information Retrieval*. Cambridge University Press, 2008.

  [5] Marina Zhang, Shreya Shankar, and James Y. Zou, "RETSim: Resilient and Efficient Text Similarity," arXiv preprint arXiv:2311.17264, 2023.

  [6] Colwell, R. K., "Species accumulation curves," *Measuring Biological Diversity*, Biological Diversity, 2009.

  [7] Egghe, Loet, "Untangling Herdan's Law and Heaps' Law: Mathematical and informetric arguments," *Journal of the American Society for Information Science and Technology*, vol. 58, no. 5, pp. 702–709, 2007.

  [8] Simon Rodier and Dave Carter, "Online Near-Duplicate Detection of News Articles," in *Proceedings of the 12th Conference on Language Resources and Evaluation (LREC 2020)*, Marseille, France, 2020.

  [9] Marina Zhang, Shreya Shankar, Daniel Ting, and James Y. Zou, "RETSim: Resilient and Efficient Text Similarity," in *Proceedings of the 31st International Conference on Machine Learning (ICML)*, 2023. [ArXiv: 2311.17264]

  [10] Arham Khan, Sara Abshari, Kevin Chang, Srikanta Bedathur, and Jiayi Chen, "LSHBloom: Memory-efficient, Extreme-scale Document Deduplication," *Proceedings of the VLDB Endowment (PVLDB)*, vol. 19, no. 1, 2025.

  [11] Yuheng Zhang, Dmitry Nika, and William W. Cohen, "Near-Duplicate Text Alignment under Weighted Jaccard Similarity," arXiv preprint arXiv:2509.00627, 2025.

  [12] Herdan, G., *Language as Choice and Chance*. Noordhoff, Groningen, 1956.

  [13] Laure Daudet, Olivier Pietquin, and Thomas Viard, "Heaps' Law and Vocabulary Richness in the History of Classical Music Harmony," arXiv preprint arXiv:2104.04143, 2021.
summary: >-
  This paper introduces Shingle Accumulation Curve (SAC) fingerprinting via Heaps-law exponents as a corpus-independent signal
  for near-duplicate detection. The Heaps exponent β, fitted from a document's k-shingle frequency distribution in O(n) time
  and O(1) space, is approximately invariant under near-duplicate-preserving edits while differing significantly between unrelated
  documents (β-distance median ratio 4.8×, AUC=0.839). Combining β with MinHash via logistic regression under 5-fold cross-validation
  improves F1 from 0.665 (MinHash-only) to 0.946 [95% CI: 0.940, 0.953], with critical recovery at high edit rates (20-30%
  substitution: F1=1.0 vs. MinHash F1=0.0). Evaluation on 600 real CC-News pairs and 2500 synthetic 20-newsgroups pairs with
  comparison to I-Match, TTR, and entropy baselines demonstrates β provides orthogonal information not captured by set-based
  Jaccard similarity or simpler distributional features.
</paper_text>

<available_figures>
--- Item 1 ---
id: fig2
title: 'β-Distance Distributions: Near-Duplicates vs. Random Pairs'
caption: >-
  Violin and box plots of |β_A - β_B| for near-duplicate pairs (n=2000, median=0.0057, Q1=0.0022, Q3=0.0110) vs. random pairs
  (n=500, median=0.0267, Q1=0.0122, Q3=0.0479) from the 20-newsgroups benchmark. Median ratio = 4.8×, Mann-Whitney U p = 2.3×10^{-122},
  Cohen's d = -1.44, AUC = 0.839. The distributions are highly separated, confirming β-distance as a strong discriminative
  signal.
image_gen_detailed_description: >-
  Violin plot side-by-side comparison. Left violin: 'Near-Duplicates' colored light blue, median line at 0.0057, quartile
  marks at 0.0022 and 0.0110, violin spans 0.0 to ~0.035. Right violin: 'Random Pairs' colored coral/salmon, median line at
  0.0267, quartile marks at 0.0122 and 0.0479, violin spans 0.0 to ~0.065. X-axis labeled 'Pair Type', Y-axis labeled '|β_A
  - β_B| (β-distance)', range 0.0 to 0.08. Add horizontal dashed line at 0.05 for reference. Title: 'Heaps Exponent Distance:
  Highly Discriminative Signal'. Include text annotation: 'Median ratio = 4.8×, MW p < 10^{-120}, AUC = 0.839'. Font: sans-serif,
  white background.
aspect_ratio: '21:9'
summary: >-
  Clear separation of β-distance distributions between near-duplicate and random document pairs, confirming the signal's discriminative
  power.
figure_path: figures/fig2_v0.jpg

--- Item 2 ---
id: fig3
title: Detector Performance by Edit Rate
caption: >-
  F1-score comparison across edit rate regimes (5%, 10%, 20%, 30%, and random pairs) for three detectors: MinHash-only, SAC
  pre-filter, and Logistic combiner. MinHash F1 drops to 0.0 at 20-30% edit rates; SAC pre-filter similarly fails; logistic
  combiner maintains perfect F1=1.0 across all challenging regimes, demonstrating β's ability to recover near-duplicates when
  Jaccard similarity becomes uninformative.
image_gen_detailed_description: >-
  Grouped bar chart. X-axis: edit rate regimes ['5%', '10%', '20%', '30%', 'Random']. Y-axis: F1-score (0.0 to 1.0). Three
  bars per group: MinHash-only (dark blue), SAC pre-filter (medium blue), Logistic combiner (light green). Heights: (5%: 1.0,
  1.0, 1.0), (10%: 0.996, 0.994, 1.0), (20%: 0.0, 0.0, 1.0), (30%: 0.0, 0.0, 1.0), (Random: 0.0, 0.0, 0.0). Error bars or
  confidence bands not required (single split). Title: 'Detector F1 by Edit Rate (20-Newsgroups, 2500 pairs)'. Legend above
  bars. Font: sans-serif, white background.
aspect_ratio: '21:9'
summary: >-
  Demonstrates that MinHash fails catastrophically at high edit rates (20-30%) while logistic combiner maintains perfect detection,
  showing the critical value of the β signal.
figure_path: figures/fig3_v0.jpg

--- Item 3 ---
id: fig4
title: Cross-Validated Baseline Comparison (CC-News)
caption: >-
  Mean F1-score ± 1 std (5-fold CV) for seven detectors on the 600-pair CC-News benchmark: MinHash-word (0.956±0.024), MinHash-char
  (0.998±0.003), I-Match TF-IDF (0.955±0.022), Type-Token Ratio (0.668±0.002), Shannon entropy (0.668±0.002), SAC pre-filter
  (0.671±0.004), and Logistic combiner (0.997±0.004). Logistic combiner matches character-level MinHash and vastly outperforms
  single-feature baselines and corpus-frequency-aware methods.
image_gen_detailed_description: >-
  Horizontal bar chart. Y-axis: detector name (bottom to top): 'TTR', 'Entropy', 'SAC pre-filter', 'I-Match TF-IDF', 'MinHash-word',
  'MinHash-char', 'Logistic combiner'. X-axis: F1-score (0.0 to 1.0). Bar lengths and error bars (±std): TTR 0.668±0.002,
  Entropy 0.668±0.002, SAC 0.671±0.004, I-Match 0.955±0.022, MinHash-word 0.956±0.024, MinHash-char 0.998±0.003, Logistic
  0.997±0.004. Color gradient: TTR/Entropy/SAC gray, I-Match/MinHash yellow-orange, Logistic dark green (best). Title: 'Baseline
  Comparison on CC-News (5-fold CV, n=600)'. Font: sans-serif, white background.
aspect_ratio: '21:9'
summary: >-
  Shows logistic combiner achieves near-perfect detection on real CC-News articles, matching the strongest single-feature
  baseline and vastly exceeding simpler frequency-based methods.
figure_path: figures/fig4_v0.jpg
</available_figures>

<figure_requirements>
CRITICAL: Include ALL figures from <available_figures>. No exceptions.

- Every figure MUST use \includegraphics{figures/filename.jpg}
- Do NOT skip, convert to tables, or describe without inserting
- Each needs: \begin{figure*|figure}[placement], \includegraphics, \caption, \label, \end{...} — pick env + placement by the figure's `aspect_ratio` field (see PLACEMENT below). Constrain every \includegraphics with `width=\linewidth,height=0.4\textheight,keepaspectratio` (single-column) or `width=\textwidth,height=0.45\textheight,keepaspectratio` (figure*). Use exactly these option keys — `max height=` is NOT valid LaTeX
- Use the `caption` field from each figure for \caption{...} — do NOT invent new captions
- Place figures where their [FIGURE:fig_id] markers appear in paper_text
- VERIFICATION: paper.tex MUST have exact same number of \includegraphics as <available_figures>
- Do NOT generate new figure images (no matplotlib, no PIL, no image generation). Use ONLY the pre-generated figures from <available_figures>. They were already created by a previous pipeline step.

PLACEMENT BY ASPECT RATIO (use the `aspect_ratio` field on each figure):
- `21:9` (architecture diagrams / hero figures): \begin{figure*}[!t] (full two-column width, top of page). The hero architecture diagram should appear EARLY in the paper — typically at the top of page 2. Marker placement in paper_text already determines this; preserve it.
- `16:9` (comparisons, multi-panel results): \begin{figure*}[!t] for full-width or \begin{figure}[!htbp] for single-column.
- `4:3` / `1:1` / `3:2` / `3:4` / `9:16`: \begin{figure}[!htbp] (single-column).
</figure_requirements>

<artifact_links>
The paper_text contains \footnote{Code: \url{...}} references linking to artifact source code
on GitHub. Include \usepackage{hyperref} and \usepackage{url}.
Preserve these exactly as-is — do not remove, rewrite, or convert them to plain text.
The URLs will not resolve yet (the repo is deployed after compilation) — do NOT try to verify or fix them.
</artifact_links>

<headings>
NEVER use inline math (``$...$``) inside ``\section{...}`` / ``\subsection{...}`` / ``\subsubsection{...}`` arguments — hyperref's bookmark builder errors out (``Token not allowed in a PDF string``) and the PDF outline breaks. If a section heading needs a math-looking term, use the text equivalent (``d star`` not ``$d^*$``, ``alpha-equivalent`` not ``$\alpha$-equivalent``) or wrap it in ``\texorpdfstring{$math$}{plain}``. Inline math inside body paragraphs is fine.
</headings>

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-paper-to-latex, aii-semscholar-bib.
TODO 2. Review <paper_text> and <available_figures>. Copy all figure images into ./figures/ in your workspace. Count figures — MUST include every one. Plan placements per section. Build `./references.bib` via aii_semscholar_bib__fetch — collect DOIs/ArXiv IDs from <paper_text> and batch-fetch all BibTeX in one call. Do NOT fabricate entries.
TODO 3. Create `./paper.tex` per aii-paper-to-latex skill's setup, write ALL sections, insert ALL figures from <available_figures>, include `./references.bib` via \bibliography. Compile to PDF per skill's process. Fix errors.
TODO 4. CRITICAL VERIFICATION: Run `grep -c 'includegraphics' paper.tex`, confirm count equals figures in <available_figures>. If not, add missing figures. Verify `./paper.pdf` was created.
TODO 5. VISUAL REVIEW: Write Python script to convert EVERY page of paper.pdf to PNG at 150 DPI (use pdf2image or pymupdf). Then read ALL page screenshots — each page image costs ~1,600 tokens so a 15-page paper is only ~24K tokens. You MUST read every page. The ONLY exception is if all page images would not fit in your remaining context — in that case, read as many as fit and state which pages you are skipping and why. Check every page for layout issues, overlapping figures, cut-off text, bad spacing, formatting problems. Fix issues and recompile.
TODO 6. FINAL READ: Check page count (`pdfinfo paper.pdf` or pymupdf). Read entire paper.pdf — check for missing sections, unclear explanations, inconsistencies, typos. Fix and recompile. The ONLY exception is if all pages would not fit in your remaining context — in that case, read as many pages as fit and state which pages you are skipping and why.
</todos>

---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "FullPaperExpectedFiles": {
      "description": "All expected output files from full paper generation.",
      "properties": {
        "paper_tex_path": {
          "description": "Path to LaTeX source file. Example: 'paper.tex'",
          "title": "Paper Tex Path",
          "type": "string"
        },
        "paper_pdf_path": {
          "description": "Path to compiled PDF. Example: 'paper.pdf'",
          "title": "Paper Pdf Path",
          "type": "string"
        },
        "references_bib_path": {
          "description": "Path to BibTeX bibliography file. Example: 'references.bib'",
          "title": "References Bib Path",
          "type": "string"
        },
        "figure_paths": {
          "description": "Paths to all figure image files. Example: ['figures/fig1_v0.jpg', 'figures/fig2_v0.jpg']",
          "items": {
            "type": "string"
          },
          "title": "Figure Paths",
          "type": "array"
        }
      },
      "required": [
        "paper_tex_path",
        "paper_pdf_path",
        "references_bib_path",
        "figure_paths"
      ],
      "title": "FullPaperExpectedFiles",
      "type": "object"
    }
  },
  "description": "Full paper \u2014 structured output from paper generation.",
  "properties": {
    "title": {
      "description": "Short descriptive title for this paper generation task (roughly 30-90 characters)",
      "maxLength": 90,
      "minLength": 30,
      "title": "Title",
      "type": "string"
    },
    "summary": {
      "description": "Brief summary of the generated paper: sections written, figures included, compilation status",
      "maxLength": 5000,
      "minLength": 500,
      "title": "Summary",
      "type": "string"
    },
    "out_expected_files": {
      "$ref": "#/$defs/FullPaperExpectedFiles",
      "description": "All output files you created. Must include paper.tex, paper.pdf, references.bib, and paths to all figure files."
    }
  },
  "required": [
    "title",
    "summary",
    "out_expected_files"
  ],
  "title": "FullPaper",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `./.terminal_claude_agent_struct_out.json`.
````

### [2] HUMAN-USER prompt · 2026-06-18 21:10:34 UTC

```
Develop a lightweight MinHash-based near-duplicate text detector and evaluate precision/recall on a small benchmark.
```

### [3] SKILL-INPUT — aii-paper-to-latex · 2026-06-18 21:10:43 UTC

The agent loaded the **aii-paper-to-latex** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-paper-to-latex
description: LaTeX paper assembly and compilation. Covers document setup, figure inclusion from pre-generated JPEGs, compilation process, and output files. Use when assembling a paper from pre-written text and pre-generated figures into a compiled PDF.
---

## LaTeX Paper Assembly

Assembles a research paper from paper text, pre-generated figure JPEGs, and bibliography into a compiled PDF.

### Document Setup

```latex
\documentclass[11pt,letterpaper]{article}
\usepackage{graphicx, geometry, amsmath, hyperref, natbib, booktabs, xcolor, listings}
\geometry{margin=1in}
\hypersetup{colorlinks=true, linkcolor=black, citecolor=black, urlcolor=black}
```

### Figure Inclusion

CRITICAL: Include ALL figures. Every figure MUST appear in the paper.

```latex
\begin{figure}[!htbp]
  \centering
  \includegraphics[width=0.92\textwidth,keepaspectratio]{figures/filename.jpg}
  \caption{Descriptive caption.}
  \label{fig:label}
\end{figure}
```

Rules:
- ALWAYS use `[!htbp]` float placement (NOT `[t]` or `[h]` alone)
- ALWAYS constrain with `width` and `keepaspectratio` to prevent page takeover
- Every figure needs `\caption`, `\label`, and a `\ref` in the text
- Do NOT convert figures to tables or describe them without inserting the image
- Do NOT skip any figures

### Compilation Process

Run each command separately (do NOT chain with `&&` — pdflatex often exits non-zero on warnings, which would skip bibtex and leave citations as `??`):

```bash
pdflatex -interaction=nonstopmode paper.tex
bibtex paper
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
```

All four commands are required. Skipping bibtex causes `??` in all citations.
Fix any errors between runs. Verify `./paper.pdf` was created.

### Output Files

- `./paper.tex` — LaTeX source
- `./references.bib` — bibliography file
- `./paper.pdf` — compiled PDF
- `./figures/*.jpg` — all figure images (pre-generated, copied into workspace)
````

### [4] SKILL-INPUT — aii-semscholar-bib · 2026-06-18 21:10:47 UTC

The agent loaded the **aii-semscholar-bib** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-semscholar-bib
description: Build bibliographies using Semantic Scholar. Batch-fetch BibTeX for papers by DOI, ArXiv ID, or title. Use when writing papers, generating reference lists, or building .bib files.
---

## Tool: `aii_semscholar_bib__fetch`

Batch-fetch BibTeX entries from Semantic Scholar. Pass all references in a single call — the tool handles batching internally.

### How it works

1. **DOI/ArXiv refs** → batched into POST /paper/batch calls (up to 500 per API call, auto-chunked)
2. **Title-only refs** → individual GET /paper/search/match (1s delay between)
3. **Post-process** → fix entry type, fix citation key (AuthorYYYY), inject DOI

The ability server runs a single worker (`max_threads: 1`). Multiple concurrent tool calls are queued — each runs independently (no cross-request aggregation). Batching happens within each request.

### Input format

```json
{
  "references": [
    {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
    {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
    {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
  ]
}
```

Each reference object can have:
- `doi` — DOI string (ArXiv DOIs like `10.48550/arXiv.XXXX.XXXXX` auto-convert to ArXiv IDs)
- `arxiv` — ArXiv ID (e.g. `"2305.14325"`)
- `title` — Paper title (used for search/match when no DOI/ArXiv)
- `author` — First author last name (for cleaner citation key)
- `year` — Publication year (int, for citation key)

At least one of `doi`, `arxiv`, or `title` is required per reference.

### Output format

```json
{
  "success": true,
  "bib_text": "@inproceedings{Vaswani2017, ...}\n\n@article{Wei2022, ...}",
  "total": 3,
  "found": 3,
  "failed_count": 0,
  "entries": [{"citation_key": "Vaswani2017", "bibtex": "...", "title": "...", "doi": "...", "arxiv": ""}],
  "failed": []
}
```

### Workflow

1. Collect DOIs, ArXiv IDs, or titles for all papers you need to cite
2. Call `aii_semscholar_bib__fetch` with the full list in **one call**
3. Save `bib_text` from the response to your `references.bib` file
4. Check `failed` — for any missed papers, follow the **fallback procedure** below

### Fallback for failed references (MANDATORY)

NEVER fabricate BibTeX. For each failed reference:
1. **WebSearch** for `"Title" author year` (try `site:arxiv.org` too)
2. **WebFetch** the paper page → extract title, authors, year, venue, DOI/ArXiv ID
3. If DOI/ArXiv found → retry `aii_semscholar_bib__fetch` with it
4. Last resort: write BibTeX by hand using **only verified info from the actual paper page**

---

### CLI (for manual use / debugging)

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-semscholar-bib" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_semscholar_bib__fetch.py --refs '[
  {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
  {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
  {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
]'
```

`--json, -j` — output raw JSON instead of .bib text

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````
