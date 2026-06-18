#!/usr/bin/env python3
"""Download CC-News and wikitext_document_level datasets via streaming."""
from loguru import logger
from pathlib import Path
import json
import sys

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/download.log", rotation="30 MB", level="DEBUG")

Path("logs").mkdir(exist_ok=True)
Path("temp/datasets").mkdir(parents=True, exist_ok=True)

def download_cc_news(n=300):
    """Stream cc_news and sample n articles with >=200 tokens."""
    from datasets import load_dataset
    logger.info("Loading cc_news via streaming...")
    ds = load_dataset("vblagoje/cc_news", split="train", streaming=True)
    articles = []
    for row in ds:
        text = row.get("text", "")
        if len(text.split()) >= 200:
            articles.append({
                "id": f"ccnews_{len(articles)}",
                "title": row.get("title", ""),
                "text": text,
                "domain": row.get("domain", ""),
                "date": str(row.get("date", "")),
                "source": "cc_news"
            })
        if len(articles) >= n:
            break
    logger.info(f"Collected {len(articles)} cc_news articles")
    out = Path("temp/datasets/cc_news_sample.json")
    out.write_text(json.dumps(articles, indent=2))
    logger.info(f"Saved to {out}")
    return len(articles)

def download_wikitext(n=300):
    """Stream wikitext_document_level and sample n pages >=200 tokens."""
    from datasets import load_dataset
    logger.info("Loading wikitext_document_level via streaming...")
    ds = load_dataset("EleutherAI/wikitext_document_level", "wikitext-103-raw-v1", split="train", streaming=True)
    articles = []
    for row in ds:
        text = row.get("page", "")
        if len(text.split()) >= 200:
            articles.append({
                "id": f"wiki_{len(articles)}",
                "title": text.split("\n")[0].strip(" =").strip(),
                "text": text,
                "domain": "wikipedia",
                "date": "",
                "source": "wikitext_document_level"
            })
        if len(articles) >= n:
            break
    logger.info(f"Collected {len(articles)} wikitext articles")
    out = Path("temp/datasets/wikitext_sample.json")
    out.write_text(json.dumps(articles, indent=2))
    logger.info(f"Saved to {out}")
    return len(articles)

@logger.catch(reraise=True)
def main():
    n_cc = download_cc_news(300)
    n_wiki = download_wikitext(300)
    logger.info(f"Done. cc_news={n_cc}, wikitext={n_wiki}")

if __name__ == "__main__":
    main()
