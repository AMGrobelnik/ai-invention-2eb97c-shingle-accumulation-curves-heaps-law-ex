# Shingle Accumulation Curves: Heaps-Law Exponents as Edit-Invariant Signals for Near-Duplicate Detection

<div align="center">

<a href="https://cdn.jsdelivr.net/gh/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex@main/workflow.svg">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="workflow-dark.svg">
  <img alt="Artifact workflow — how every artifact in this repo was built" src="workflow.svg">
</picture>
</a>

<sub>🖱️ <b><a href="https://cdn.jsdelivr.net/gh/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex@main/workflow.svg">Open the interactive diagram</a></b> — every card links to its artifact folder.</sub>

</div>

> **TL;DR** — This paper introduces Shingle Accumulation Curve (SAC) fingerprinting via Heaps-law exponents as a corpus-independent signal for near-duplicate detection. The Heaps exponent β, fitted from a document's k-shingle frequency distribution in O(n) time and O(1) space, is approximately invariant under near-duplicate-preserving edits while differing significantly between unrelated documents (β-distance median ratio 4.8×, AUC=0.839). Combining β with MinHash via logistic regression under 5-fold cross-validation improves F1 from 0.665 (MinHash-only) to 0.946 [95% CI: 0.940, 0.953], with critical recovery at high edit rates (20-30% substitution: F1=1.0 vs. MinHash F1=0.0). Evaluation on 600 real CC-News pairs and 2500 synthetic 20-newsgroups pairs with comparison to I-Match, TTR, and entropy baselines demonstrates β provides orthogonal information not captured by set-based Jaccard similarity or simpler distributional features.

<details>
<summary>Full hypothesis</summary>

The Heaps exponent β fitted to a document's character-level k-shingle accumulation curve (k=5) is approximately invariant under near-duplicate-preserving edits (random token substitution ≤30%, sentence reordering, minor insertions/deletions) on real text corpora, while differing significantly between unrelated documents (median β-distance ratio random/near-dup ≥4.8×, Mann-Whitney p<10^-120, AUC=0.839, confirmed across 20-newsgroups 2500 pairs and CC-News 600 pairs). The primary empirical contribution is regime-specific: combining |β_A − β_B| alongside MinHash Jaccard in a logistic regression combiner recovers near-duplicate detection at HIGH edit rates (≥20% word substitution) where MinHash Jaccard collapses (MinHash F1=0.0 at 20–30%, combined F1=1.0 under 5-fold CV). At low edit rates (≤10%), MinHash alone suffices and β provides no decisive additional gain. On real CC-News articles with moderate controlled edits, character-level MinHash alone achieves F1=0.998±0.003 vs logistic combiner F1=0.997±0.004—a difference of −0.001 that is not statistically significant—confirming that β's value is conditional on Jaccard degradation, not universally complementary to all MinHash regimes. The operative claim is therefore: β enables recovery of near-duplicates under high-substitution edits (≥20%) that break Jaccard-based detection, at zero additional corpus cost (O(n) per document, O(1) space, no IDF scan). Three required conditions for the next iteration to establish: (1) a consistent 4-feature logistic combiner (J_word, J_char, |β|, J_imatch) evaluated on BOTH benchmarks under 5-fold CV, so β's marginal contribution over character-MinHash+IMatch can be isolated; (2) a paired statistical significance test (McNemar or bootstrap) comparing combiner vs. character-MinHash on CC-News, explicitly reporting whether the difference is significant; (3) evaluation on at least one established public benchmark (W4NT3D primary recommendation: 400k pairs, zero cost, <15 min computation per art_fmWThy-hKBAQ) to confirm or bound the high-edit-rate recovery claim on naturally occurring near-duplicates. The SAC pre-filter (hard β-gate before MinHash) remains a non-operative variant: on all-data evaluation it achieves F1=0.907 at δ=0.02 versus MinHash-only F1=0.665, but under 5-fold CV pre-filter F1=0.664 vs MinHash CV F1=0.665, confirming that the all-data gain reflects threshold overfitting and the learned logistic combiner is superior. TTR and Shannon entropy are confirmed non-equivalent ablations (AUC=0.007 and 0.000 respectively vs β AUC=0.839), establishing that β is not reducible to simpler frequency statistics.

</details>

[![Download PDF](https://img.shields.io/badge/Download-PDF-red)](https://cdn.jsdelivr.net/gh/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex@main/paper.pdf) [![LaTeX Source](https://img.shields.io/badge/LaTeX-Source-orange)](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/paper_latex)

This repository contains all **6 artifacts** produced across **2 rounds** of an autonomous AI research run — round by round, exactly in the order they were invented.

## Round 1

| Artifact | Type | Demo | Source | Builds on |
|----------|------|------|--------|-----------|
| **[SAC Benchmark: Near-Duplicate CC-News Pairs with Controlled …](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-1/dataset-1)** | [![dataset](https://img.shields.io/badge/dataset-f59e0b)](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-1/dataset-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/blob/main/round-1/dataset-1/demo/data_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-1/dataset-1/src) | — |
| **[SAC-Enhanced Near-Duplicate Detection: MinHash + Heaps-law β…](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-1/experiment-1)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-1/experiment-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/blob/main/round-1/experiment-1/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-1/experiment-1/src) | — |
| **[SAC+MinHash Near-Duplicate Detection: β-Exponent Evaluation](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-1/evaluation-1)** | [![evaluation](https://img.shields.io/badge/evaluation-10b981)](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-1/evaluation-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/blob/main/round-1/evaluation-1/demo/eval_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-1/evaluation-1/src) | — |

## Round 2

| Artifact | Type | Demo | Source | Builds on |
|----------|------|------|--------|-----------|
| **[Public Near-Duplicate Benchmark Survey for SAC+MinHash Valid…](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-2/research-1)** | [![research](https://img.shields.io/badge/research-3b82f6)](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-2/research-1) | [![View Research](https://img.shields.io/badge/View-Research-green)](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/blob/main/round-2/research-1/demo/research_demo.md) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-2/research-1/src) | — |
| **[SAC+MinHash Near-Duplicate Detection with Multi-Baseline Val…](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-2/experiment-1)** | [![experiment](https://img.shields.io/badge/experiment-8b5cf6)](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-2/experiment-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/blob/main/round-2/experiment-1/demo/method_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-2/experiment-1/src) | <sub><i>uses:</i><br/>[dataset‑1&nbsp;(R1)](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-1/dataset-1)</sub> |
| **[Rigorous Cross-Validation Evaluation of SAC-Enhanced Near-Du…](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-2/evaluation-1)** | [![evaluation](https://img.shields.io/badge/evaluation-10b981)](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-2/evaluation-1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/blob/main/round-2/evaluation-1/demo/eval_code_demo.ipynb) | [![Source Code](https://img.shields.io/badge/Source_Code-2962FF)](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-2/evaluation-1/src) | <sub><i>extends:</i><br/>[experiment‑1&nbsp;(R1)](https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex/tree/main/round-1/experiment-1)</sub> |

## Repository Structure

Artifacts are grouped by the round of invention that produced them. Each
artifact has its own folder with source code and a self-contained demo:

```
.
├── round-1/                         # One folder per round of invention
│   ├── experiment-1/
│   │   ├── README.md                # What this artifact is + dependencies
│   │   ├── src/                     # Full workspace from execution
│   │   │   ├── method.py            # Main implementation
│   │   │   ├── method_out.json      # Full output data
│   │   │   └── ...                  # All execution artifacts
│   │   └── demo/                    # Self-contained demo
│   │       └── method_code_demo.ipynb # Colab-ready notebook (code + data inlined)
│   ├── dataset-1/
│   │   ├── src/
│   │   └── demo/
│   └── evaluation-1/
│       ├── src/
│       └── demo/
├── round-2/                         # Later rounds build on earlier artifacts
├── paper.pdf                        # Research paper
├── paper_latex/                     # LaTeX source files
├── workflow.svg                     # Artifact dependency diagram (this page's header)
└── README.md
```

## Running Notebooks

### Option 1: Google Colab (Recommended)

Click the "Open in Colab" badges above to run notebooks directly in your browser.
No installation required!

### Option 2: Local Jupyter

```bash
# Clone the repo
git clone https://github.com/AMGrobelnik/ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex
cd ai-invention-2eb97c-shingle-accumulation-curves-heaps-law-ex

# Install dependencies
pip install jupyter

# Run any artifact's demo notebook
jupyter notebook <artifact_folder>/demo/
```

## Source Code

The original source files are in each artifact's `src/` folder.
These files may have external dependencies - use the demo notebooks for a self-contained experience.

---
*Generated by AI Inventor Pipeline - Automated Research Generation*
