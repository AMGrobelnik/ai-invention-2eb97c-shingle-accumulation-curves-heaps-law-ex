#!/usr/bin/env python3
"""
Build SAC Benchmark: near-duplicate news pairs with controlled edits.
Loads cc_news and wikitext samples, generates near-duplicate pairs at multiple
edit rates, plus random non-duplicate pairs. Outputs full_data_out.json.
"""
# /// script
# requires-python = ">=3.12"
# dependencies = ["loguru"]
# ///

from loguru import logger
from pathlib import Path
import json
import random
import re
import sys

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")

Path("logs").mkdir(exist_ok=True)
logger.add("logs/data.log", rotation="30 MB", level="DEBUG")

WORKSPACE = Path("/ai-inventor/aii_data/runs/run_Td31rGbJC_HF/3_invention_loop/iter_1/gen_art/gen_art_dataset_1")
random.seed(42)


def load_articles(path: Path) -> list[dict]:
    data = json.loads(path.read_text())
    logger.info(f"Loaded {len(data)} articles from {path.name}")
    return data


def get_vocabulary(articles: list[dict]) -> list[str]:
    words = set()
    for art in articles:
        words.update(art["text"].lower().split())
    vocab = [w for w in words if w.isalpha() and len(w) > 3]
    logger.info(f"Vocabulary size: {len(vocab)}")
    return vocab


def word_substitution(text: str, rate: float, vocab: list[str]) -> str:
    """Replace `rate` fraction of word tokens with random vocab words."""
    tokens = text.split()
    n_replace = max(1, int(len(tokens) * rate))
    indices = random.sample(range(len(tokens)), min(n_replace, len(tokens)))
    for idx in indices:
        tokens[idx] = random.choice(vocab)
    return " ".join(tokens)


def sentence_reorder(text: str) -> str:
    """Shuffle sentence order within paragraphs."""
    paragraphs = text.split("\n\n")
    result = []
    for para in paragraphs:
        sents = re.split(r'(?<=[.!?])\s+', para.strip())
        if len(sents) > 2:
            random.shuffle(sents)
        result.append(" ".join(sents))
    return "\n\n".join(result)


def paragraph_edit(text: str) -> str:
    """Remove 1-2 sentences from the middle section."""
    sents = re.split(r'(?<=[.!?])\s+', text)
    if len(sents) < 5:
        return text
    n_remove = random.randint(1, min(2, len(sents) // 3))
    mid_start = len(sents) // 4
    mid_end = 3 * len(sents) // 4
    remove_idx = sorted(random.sample(range(mid_start, mid_end), n_remove), reverse=True)
    for idx in remove_idx:
        sents.pop(idx)
    return " ".join(sents)


def make_near_duplicate(text: str, vocab: list[str]) -> tuple[str, str, dict]:
    """Generate a near-duplicate with a randomly chosen edit type and rate."""
    edit_type = random.choice(["word_sub_05", "word_sub_10", "word_sub_20", "word_sub_30", "sent_reorder", "para_edit"])
    if edit_type == "word_sub_05":
        dup = word_substitution(text, 0.05, vocab)
        meta = {"metadata_edit_type": "word_substitution", "metadata_edit_rate": "0.05"}
    elif edit_type == "word_sub_10":
        dup = word_substitution(text, 0.10, vocab)
        meta = {"metadata_edit_type": "word_substitution", "metadata_edit_rate": "0.10"}
    elif edit_type == "word_sub_20":
        dup = word_substitution(text, 0.20, vocab)
        meta = {"metadata_edit_type": "word_substitution", "metadata_edit_rate": "0.20"}
    elif edit_type == "word_sub_30":
        dup = word_substitution(text, 0.30, vocab)
        meta = {"metadata_edit_type": "word_substitution", "metadata_edit_rate": "0.30"}
    elif edit_type == "sent_reorder":
        dup = sentence_reorder(text)
        meta = {"metadata_edit_type": "sentence_reorder", "metadata_edit_rate": "NA"}
    else:
        dup = paragraph_edit(text)
        meta = {"metadata_edit_type": "paragraph_edit", "metadata_edit_rate": "NA"}
    return text, dup, meta


def build_examples(articles: list[dict], source_name: str, n_pairs: int = 300) -> list[dict]:
    """Build near-duplicate and non-duplicate pairs."""
    vocab = get_vocabulary(articles)
    examples = []

    # Filter to articles with >=200 tokens and predominantly English (ASCII ratio >=0.9)
    def is_english(text: str) -> bool:
        if not text:
            return False
        ascii_ratio = sum(1 for c in text if ord(c) < 128) / len(text)
        return ascii_ratio >= 0.90

    valid = [a for a in articles if len(a["text"].split()) >= 200 and is_english(a["text"])]
    logger.info(f"{source_name}: {len(valid)} valid articles (>=200 tokens)")

    # Near-duplicate pairs
    n_dup = n_pairs
    base_arts = random.choices(valid, k=n_dup)
    for i, art in enumerate(base_arts):
        original, duplicate, meta = make_near_duplicate(art["text"], vocab)
        ex = {
            "input": json.dumps({
                "doc_a": original[:3000],
                "doc_b": duplicate[:3000]
            }),
            "output": "near_duplicate",
            "metadata_label": "near_duplicate",
            "metadata_pair_id": f"{source_name}_dup_{i}",
            "metadata_source": source_name,
            "metadata_domain": art.get("domain", ""),
            **meta
        }
        examples.append(ex)

    logger.info(f"{source_name}: generated {len(examples)} near-duplicate pairs")

    # Non-duplicate pairs (length-matched ±20%)
    n_ndup = n_pairs
    added = 0
    attempts = 0
    while added < n_ndup and attempts < n_ndup * 10:
        attempts += 1
        a = random.choice(valid)
        b = random.choice(valid)
        if a is b:
            continue
        len_a = len(a["text"].split())
        len_b = len(b["text"].split())
        # Length match: ±20%
        if abs(len_a - len_b) / max(len_a, len_b) > 0.20:
            continue
        # Different domain preferred (only if multiple domains exist in corpus)
        domains = {x.get("domain", "") for x in valid}
        if len(domains) > 1 and a.get("domain") == b.get("domain") and random.random() < 0.7:
            continue
        ex = {
            "input": json.dumps({
                "doc_a": a["text"][:3000],
                "doc_b": b["text"][:3000]
            }),
            "output": "non_duplicate",
            "metadata_label": "non_duplicate",
            "metadata_pair_id": f"{source_name}_ndup_{added}",
            "metadata_source": source_name,
            "metadata_domain": a.get("domain", ""),
            "metadata_edit_type": "none",
            "metadata_edit_rate": "NA"
        }
        examples.append(ex)
        added += 1

    logger.info(f"{source_name}: total {len(examples)} examples ({n_dup} dup + {added} non-dup)")
    return examples


@logger.catch(reraise=True)
def main():
    cc_path = WORKSPACE / "temp/datasets/cc_news_sample.json"

    cc_articles = load_articles(cc_path)

    cc_examples = build_examples(cc_articles, "cc_news", n_pairs=300)

    output = {
        "datasets": [
            {"dataset": "cc_news", "examples": cc_examples}
        ]
    }

    out_path = WORKSPACE / "full_data_out.json"
    out_path.write_text(json.dumps(output, indent=2))
    logger.info(f"Saved {len(cc_examples)} total examples to {out_path}")


if __name__ == "__main__":
    main()
