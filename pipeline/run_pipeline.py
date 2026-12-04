"""
Master autonomous pipeline orchestrator for Neural Pulse.
Supports hourly news cycle, trending and emerging repo refresh,
concise README + full ARCHIVE generation, and automated Discord/Telegram broadcasting.
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

# Ensure project root is on sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pipeline.broadcast import SITE_URL, broadcast_to_discord, broadcast_to_telegram
from pipeline.generator import create_slug, format_markdown_file, generate_article_from_item
from pipeline.ingest import collect_candidate_news, load_history, parse_publication_date, save_history
from pipeline.repos import EMERGING_FILE, TRENDING_FILE, refresh_all_repos
from pipeline.weekly_digest import extract_frontmatter, generate_weekly_digest

REPO_ROOT = Path(__file__).resolve().parent.parent
NEWS_DIR = REPO_ROOT / "src" / "content" / "news"
README_FILE = REPO_ROOT / "README.md"
ARCHIVE_FILE = REPO_ROOT / "ARCHIVE.md"

README_MAX_STORIES = 20
SUBMIT_ISSUE_URL = "https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F"


def _load_all_articles() -> list[dict]:
    if not NEWS_DIR.exists():
        return []

    articles = []
    for md_file in NEWS_DIR.glob("*.md"):
        try:
            content = md_file.read_text(encoding="utf-8")
            meta, _ = extract_frontmatter(content)
            if not meta.get("sourcePolicy"):
                continue
            if not meta.get("sourceUrl") and not meta.get("isWeeklyDigest"):
                continue
            slug = md_file.stem

            trans_match = re.search(r"translations:\s*(\{.*?\})\n---", content, re.DOTALL)
            translations = {}
            if trans_match:
                try:
                    translations = json.loads(trans_match.group(1))
                except Exception:
                    pass

            articles.append({
                "slug": slug,
                "file_name": md_file.name,
                "title": meta.get("title", slug),
                "description": meta.get("description", ""),
                "date": meta.get("pubDate", "Unknown"),
                "category": meta.get("category", "General"),
                "source": meta.get("sourceName", "Primary Wire"),
                "source_url": meta.get("sourceUrl", ""),
                "is_digest": meta.get("isWeeklyDigest", False),
                "translations": translations,
            })
        except Exception as exc:
            print(f"Error parsing {md_file.name}: {exc}")

    articles.sort(key=lambda a: (str(a["date"]), a["title"]), reverse=True)
    return articles


def _render_article_rows(articles: list[dict], lang: str = "en") -> list[str]:
    rows = []
    for a in articles:
        title = a["title"]
        desc = a["description"]
        if lang == "tr" and a.get("translations", {}).get("tr"):
            title = a["translations"]["tr"].get("title", title)
            desc = a["translations"]["tr"].get("description", desc)

        md_link = f"[{title}](src/content/news/{a['file_name']})"
        web_label = "Web'de Oku" if lang == "tr" else "Read Online"
        web_link = f"[{web_label}]({SITE_URL}/news/{a['slug']}/)"
        badge = ("📋 **[Haftalık Bülten]** " if lang == "tr" else "📋 **[Digest]** ") if a["is_digest"] else ""
        short_desc = desc.replace("|", "-")[:115] + ("..." if len(desc) > 115 else "")
        source_cell = f"[{a['source']}]({a['source_url']})" if a["source_url"] else a["source"]
        rows.append(f"| `{a['date']}` | {a['category']} | {badge}{md_link} | {short_desc} | {web_link} | {source_cell} |")
    return rows


def update_readme_and_archive():
    """
    Generates concise README.md (latest 20 stories) and complete ARCHIVE.md (full history).
    """
    articles = _load_all_articles()
    trending_repos = json.loads(TRENDING_FILE.read_text(encoding="utf-8")) if TRENDING_FILE.exists() else []
    emerging_repos = json.loads(EMERGING_FILE.read_text(encoding="utf-8")) if EMERGING_FILE.exists() else []

    latest_date = articles[0]["date"] if articles else datetime.now(timezone.utc).strftime("%Y-%m-%d")
    readme_articles = articles[:README_MAX_STORIES]

    lines = [
        "# ⚡ Neural Pulse — Autonomous AI & Tech News",
        "",
        "**Guides:** [English](README.en.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [中文](README.zh.md) · [Italiano](README.it.md) · [Deutsch](README.de.md)",
        "",
        "---",
        "",
        "## 🇬🇧 English",
        "",
        "> **What Neural Pulse Does:** Scheduled automation discovers AI news from official sources and publishes source-attributed excerpts.",
        "> Publication dates appear on each story. Source availability is not independent fact-checking.",
        f"> **Latest story date:** `{latest_date}` | **Total indexed stories:** `{len(articles)}` ([Full Archive](ARCHIVE.md))",
        "",
        "**Publication Outlets & APIs:**",
        f"- 🌐 [Live Web Publication (White Mode & Dark Mode)]({SITE_URL}/)",
        f"- 📡 [RSS 2.0 Syndication Feed]({SITE_URL}/rss.xml)",
        f"- 🔌 [Static JSON API (`news.json`)]({SITE_URL}/api/news.json) · [Repos API (`repos.json`)]({SITE_URL}/api/repos.json)",
        "",
        "### 🔥 Trending & Novel Open-Source AI Repositories",
        "",
        "| Repository | Stars | 7d Gain | Category | Language | Description |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]

    for r in trending_repos[:6]:
        stars_k = f"★ {r['stars'] / 1000:.1f}k" if r["stars"] >= 1000 else f"★ {r['stars']}"
        delta = f"`+{r['stars_delta']}`" if r.get("stars_delta", 0) > 0 else "`—`"
        desc = r["description"].replace("|", "-")[:90] + ("..." if len(r["description"]) > 90 else "")
        lines.append(f"| [{r['name']}]({r['url']}) | `{stars_k}` | {delta} | {r.get('tag', 'AI')} | `{r.get('language', 'Python')}` | {desc} |")

    lines.extend([
        "",
        "### 🚀 Emerging AI & Community Launchpad (<500 Stars)",
        "",
        f"> 💡 **Submit your independent AI project:** [Open a submission issue on GitHub]({SUBMIT_ISSUE_URL}).",
        "",
        "| Repository | Stars | Last Commit | Category | Language | Description |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ])

    for r in emerging_repos[:6]:
        desc = r["description"].replace("|", "-")[:85] + ("..." if len(r["description"]) > 85 else "")
        lines.append(f"| [{r['name']}]({r['url']}) | `★ {r['stars']}` | `{r.get('pushed_at', 'Recent')}` | {r.get('tag', 'Indie')} | `{r.get('language', 'Python')}` | {desc} |")

    lines.extend([
        "",
        f"### 📰 Latest {len(readme_articles)} Source-linked AI Stories",
        "",
        "| Date | Category | Headline (.md Source) | Source excerpt | Live Web View | Original source |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ])
    lines.extend(_render_article_rows(readme_articles, lang="en"))

    lines.extend([
        "",
        f"> 📚 Looking for older coverage? See all **{len(articles)}** indexed stories in [ARCHIVE.md](ARCHIVE.md).",
        "",
        "---",
        "",
        "## 🇹🇷 Türkçe",
        "",
        "> **Ne İşe Yarar:** Neural Pulse resmî kaynaklardan yapay zekâ haberlerini düzenli tarar ve kaynak bağlantısıyla yayımlar.",
        "> Kaynağa ulaşılması, iddiaların bağımsız doğrulandığı anlamına gelmez.",
        f"> **Son haber tarihi:** `{latest_date}` | **Toplam yayımlanan haber:** `{len(articles)}` ([Tam Arşiv](ARCHIVE.md))",
        "",
        f"### 📰 En Son {len(readme_articles)} Haber",
        "",
        "| Tarih | Kategori | Haber Başlığı (.md Dosyası) | Özet | Canlı Okuma | Orijinal Kaynak |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ])
    lines.extend(_render_article_rows(readme_articles, lang="tr"))

    lines.extend([
        "",
        "---",
        "*Stories link to their original sources; source availability does not constitute independent verification.*",
        "",
    ])

    README_FILE.write_text("\n".join(lines), encoding="utf-8")

    archive_lines = [
        "# 📚 Neural Pulse — Complete News Archive",
        "",
        f"> **Total indexed stories:** `{len(articles)}` | **Latest story date:** `{latest_date}` | [Back to README](README.md)",
        "",
        "| Date | Category | Headline (.md Source) | Source excerpt | Live Web View | Original source |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    archive_lines.extend(_render_article_rows(articles, lang="en"))
    archive_lines.append("")
    ARCHIVE_FILE.write_text("\n".join(archive_lines), encoding="utf-8")

    print(f"✓ Updated README.md (latest {len(readme_articles)}) and ARCHIVE.md (all {len(articles)} stories).")


def run_daily_pipeline(max_items: int = 2, dry_run: bool = False, refresh_repos: bool = True):
    """Run news discovery, LLM curation, optional repo refresh, broadcasting, and markdown generation."""
    print("=" * 60)
    print("Starting Neural Pulse Autonomous News Cycle")
    print(f"Timestamp: {datetime.now(timezone.utc).isoformat()}")
    print("=" * 60)

    repos_updated = False
    if not dry_run and refresh_repos:
        try:
            refresh_all_repos()
            repos_updated = True
        except Exception as exc:
            print(f"Warning: Repo refresh error: {exc}")

    NEWS_DIR.mkdir(parents=True, exist_ok=True)
    history = load_history()
    seen_urls = set(history.get("seen_urls", []))
    published = history.get("published_articles", [])

    candidates = collect_candidate_news(max_items=max_items)
    if not candidates:
        print("No new eligible official-source stories found in this cycle.")
        if not dry_run and repos_updated:
            update_readme_and_archive()
        return

    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    generated_count = 0

    for idx, item in enumerate(candidates, 1):
        print(f"\n[{idx}/{len(candidates)}] Processing: {item['title']}")
        try:
            item["key"] = os.environ.get("GEMINI_API_KEY", "")
            item["model"] = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
            article = generate_article_from_item(item)
            pub_dt = parse_publication_date(item["published"]) or datetime.now(timezone.utc)
            pub_date_str = pub_dt.strftime("%Y-%m-%d")
            slug_base = create_slug(article["title"])
            slug = f"{today_str}-{slug_base}"
            file_path = NEWS_DIR / f"{slug}.md"

            counter = 1
            while file_path.exists():
                file_path = NEWS_DIR / f"{slug}-{counter}.md"
                counter += 1

            md_content = format_markdown_file(
                article=article,
                pub_date=pub_date_str,
                source_url=item["url"],
                source_name=item["source_name"],
            )

            if dry_run:
                print(f"  [DRY RUN] Would write to: {file_path.name}")
                print(f"  Title: {article['title']}")
                print(f"  Tags: {article.get('tags', [])}")
            else:
                file_path.write_text(md_content, encoding="utf-8")
                print(f"  ✓ Saved source-attributed story: {file_path.name}")
                seen_urls.add(item["url"])
                published.append({"slug": file_path.stem, "date": pub_date_str, "title": article["title"]})
                generated_count += 1

                # Broadcast to Discord / Telegram when webhook secrets are configured
                article_url = f"{SITE_URL}/news/{file_path.stem}/"
                broadcast_payload = {
                    "title": article["title"],
                    "description": article["description"],
                    "category": article["category"],
                    "sourceName": item["source_name"],
                    "sourceUrl": item["url"],
                }
                broadcast_to_discord(broadcast_payload, article_url)
                broadcast_to_telegram(broadcast_payload, article_url)
        except Exception as exc:
            print(f"  ✗ Error generating article for '{item['title']}': {exc}")

    if not dry_run:
        if generated_count > 0:
            history["seen_urls"] = sorted(seen_urls)
            history["published_articles"] = published
            save_history(history)
            print(f"\n✓ Published {generated_count} source-attributed stories and updated history.json.")
        if generated_count > 0 or repos_updated:
            update_readme_and_archive()


def main():
    parser = argparse.ArgumentParser(description="Neural Pulse AI Newsroom Pipeline")
    parser.add_argument("--mode", choices=["daily", "weekly", "archive", "repos"], default="daily", help="Pipeline execution mode")
    parser.add_argument("--count", type=int, default=2, help="Max articles to generate in daily mode")
    parser.add_argument("--dry-run", action="store_true", help="Simulate without writing files")
    parser.add_argument("--skip-repos", action="store_true", help="Skip GitHub repository refresh during daily mode")

    args = parser.parse_args()

    if args.mode == "daily":
        run_daily_pipeline(max_items=args.count, dry_run=args.dry_run, refresh_repos=not args.skip_repos)
    elif args.mode == "weekly":
        digest_path = generate_weekly_digest()
        if digest_path:
            update_readme_and_archive()
    elif args.mode == "archive":
        update_readme_and_archive()
    elif args.mode == "repos":
        refresh_all_repos()
        update_readme_and_archive()


if __name__ == "__main__":
    main()
