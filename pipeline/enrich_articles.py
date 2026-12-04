"""
Enriches existing primary-source articles that have missing tags, missing takeaways,
or stub (<80 char) summaries by extracting clean tags/takeaways and fetching missing
excerpts from their official source pages (preserving any existing translations).
"""

import argparse
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.generator import (
    extract_fallback_takeaways,
    format_markdown_file,
    generate_article_from_item,
    infer_tags,
)
from pipeline.ingest import source_excerpt
from pipeline.social_discovery import fetch_page_excerpt
from pipeline.weekly_digest import extract_frontmatter

NEWS_DIR = Path(__file__).resolve().parent.parent / "src" / "content" / "news"


def _extract_body_excerpt(body: str) -> str:
    """Pull the main summary paragraph from a standard Neural Pulse markdown body."""
    paragraphs = []
    for block in re.split(r"\n\s*\n", body.strip()):
        cleaned = block.strip()
        if not cleaned or cleaned.startswith("#") or cleaned.startswith("[Read the original source]"):
            continue
        if cleaned.startswith("This summary uses the published excerpt"):
            continue
        paragraphs.append(cleaned)
    return " ".join(paragraphs).strip()


def _extract_existing_translations(content: str) -> dict:
    match = re.search(r"translations:\s*(\{.*?\})\r?\n---", content, re.DOTALL)
    if not match:
        return {}
    try:
        parsed = json.loads(match.group(1))
        return parsed if isinstance(parsed, dict) else {}
    except Exception:
        return {}


def enrich_existing_articles(limit: int = 0, fetch_remote_stubs: bool = True):
    if not NEWS_DIR.exists():
        return 0

    candidates = []
    for md_file in sorted(NEWS_DIR.glob("*.md"), reverse=True):
        if "weekly-ai-briefing" in md_file.name:
            continue
        try:
            content = md_file.read_text(encoding="utf-8")
            meta, body = extract_frontmatter(content)
            if not meta.get("sourcePolicy") or not meta.get("sourceUrl") or meta.get("isWeeklyDigest"):
                continue

            current_desc = str(meta.get("description") or "").strip()
            body_excerpt = _extract_body_excerpt(body)
            best_local = body_excerpt if len(body_excerpt) > len(current_desc) else current_desc
            has_tags = bool(meta.get("tags"))
            has_takeaways = bool(meta.get("keyTakeaways"))

            if len(best_local) >= 80 and has_tags and has_takeaways:
                continue

            candidates.append((md_file, content, meta, best_local))
            if limit > 0 and len(candidates) >= limit:
                break
        except Exception as exc:
            print(f"Error inspecting {md_file.name}: {exc}")

    # Fetch remote excerpts in parallel ONLY for stub summaries (< 80 chars)
    remote_excerpts: dict[Path, str] = {}
    if fetch_remote_stubs:
        stubs = [(md_file, meta["sourceUrl"]) for md_file, _, meta, best_local in candidates if len(best_local) < 80]
        if stubs:
            print(f"Fetching official page excerpts for {len(stubs)} short stub articles...")
            with ThreadPoolExecutor(max_workers=8) as pool:
                futs = {pool.submit(fetch_page_excerpt, url): md_file for md_file, url in stubs}
                for fut in as_completed(futs):
                    md_file = futs[fut]
                    try:
                        text = fut.result() or ""
                        if text:
                            remote_excerpts[md_file] = source_excerpt(text)
                    except Exception:
                        pass

    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    model = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
    enriched_count = 0

    for md_file, content, meta, best_local in candidates:
        try:
            excerpt = remote_excerpts.get(md_file, best_local)
            if len(best_local) > len(excerpt):
                excerpt = best_local
            if not excerpt:
                continue

            existing_translations = _extract_existing_translations(content)
            category = str(meta.get("category") or "AI Research")

            item = {
                "title": str(meta.get("title") or md_file.stem),
                "summary": excerpt,
                "source_name": str(meta.get("sourceName") or "Primary Source"),
                "url": str(meta["sourceUrl"]),
                "default_category": category,
                "is_primary_source": True,
                "key": api_key,
                "model": model,
            }

            article_data = generate_article_from_item(item)
            if meta.get("tags"):
                article_data["tags"] = meta["tags"]
            elif not article_data.get("tags"):
                article_data["tags"] = infer_tags(item["title"], excerpt, category)

            if meta.get("keyTakeaways"):
                article_data["keyTakeaways"] = meta["keyTakeaways"]
            elif not article_data.get("keyTakeaways"):
                article_data["keyTakeaways"] = extract_fallback_takeaways(excerpt)

            merged_translations = {**existing_translations, **(article_data.get("translations") or {})}
            article_data["translations"] = merged_translations

            new_md = format_markdown_file(
                article=article_data,
                source_url=str(meta["sourceUrl"]),
                source_name=str(meta.get("sourceName") or "Primary Source"),
                pub_date=str(meta.get("pubDate") or "2026-01-01"),
            )
            md_file.write_text(new_md, encoding="utf-8")
            enriched_count += 1
        except Exception as exc:
            print(f"Error enriching {md_file.name}: {exc}")

    print(f"✓ Enriched {enriched_count} articles ({len(remote_excerpts)} stub summaries expanded from official sources).")
    return enriched_count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Enrich existing Neural Pulse articles")
    parser.add_argument("--limit", type=int, default=0, help="Max articles to enrich (0 = all)")
    parser.add_argument("--no-remote", action="store_true", help="Skip fetching remote excerpts for stub articles")
    args = parser.parse_args()
    enrich_existing_articles(limit=args.limit, fetch_remote_stubs=not args.no_remote)
