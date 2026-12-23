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
    Generates a showcase-ready README.md (hero, badges, MCP/API quickstart, architecture,
    live repo radars, and latest 20 stories) and complete ARCHIVE.md (full history).
    """
    articles = _load_all_articles()
    trending_repos = json.loads(TRENDING_FILE.read_text(encoding="utf-8")) if TRENDING_FILE.exists() else []
    emerging_repos = json.loads(EMERGING_FILE.read_text(encoding="utf-8")) if EMERGING_FILE.exists() else []

    latest_date = articles[0]["date"] if articles else datetime.now(timezone.utc).strftime("%Y-%m-%d")
    readme_articles = articles[:README_MAX_STORIES]

    lines = [
        '<div align="center">',
        "",
        f'<a href="{SITE_URL}/"><img src="public/og-image.svg" alt="Neural Pulse — Autonomous AI Newsroom & MCP Server" width="100%" /></a>',
        "",
        "# ⚡ Neural Pulse — Autonomous AI Newsroom & MCP Server",
        "",
        "**Zero-cost, source-linked AI newsroom, open-source repo radar, static JSON API, and MCP server — running 100% on GitHub Actions & Astro.**",
        "",
        f'[![Live Site](https://img.shields.io/badge/Live_Site-Neural_Pulse-b91c1c?style=for-the-badge&logo=astro&logoColor=white)]({SITE_URL}/)',
        '[![CI](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/ci.yml?branch=main&label=CI&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/ci.yml)',
        '[![Deploy Pages](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/deploy-pages.yml?branch=main&label=Pages&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/deploy-pages.yml)',
        f'[![Stories](https://img.shields.io/badge/Indexed_Stories-{len(articles)}-111827?style=for-the-badge)](ARCHIVE.md)',
        '[![Official Feeds](https://img.shields.io/badge/Official_Feeds-26-0f766e?style=for-the-badge)](#architecture)',
        '[![MCP Ready](https://img.shields.io/badge/MCP-Server_Ready-ea580c?style=for-the-badge)](#connect-via-mcp-claude-cursor-windsurf)',
        '[![GitHub Stars](https://img.shields.io/github/stars/Emirfs/ai-news-hub?style=for-the-badge&color=f59e0b)](https://github.com/Emirfs/ai-news-hub/stargazers)',
        "",
        f"[🌐 Live Web App]({SITE_URL}/) · [📡 RSS Feed]({SITE_URL}/rss.xml) · [🔌 JSON API]({SITE_URL}/api/news.json) · [🤖 MCP Server](#connect-via-mcp-claude-cursor-windsurf) · [🚀 Submit Repo]({SUBMIT_ISSUE_URL}) · [📚 Full Archive ({len(articles)})](ARCHIVE.md)",
        "",
        "**Language Guides:** [English](README.en.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [中文](README.zh.md) · [Italiano](README.it.md) · [Deutsch](README.de.md)",
        "",
        "</div>",
        "",
        "---",
        "",
        "## ✨ Why Neural Pulse?",
        "",
        "- **26 Official Primary Feeds + Community Discovery** — Monitors Anthropic (`/news`, `/research`, `/engineering`), OpenAI, Google DeepMind & Research, Apple ML, Microsoft Research, Meta AI, AWS ML, NVIDIA, Qwen, Hugging Face, Ollama, Together AI, PyTorch, GitHub, Cloudflare, MIT, Stanford SAIL, Berkeley BAIR, arXiv (`cs.AI`, `cs.LG`, `cs.CL`, `cs.RO`), plus Hacker News, Reddit & X/Twitter.",
        "- **Zero Server Cost (`$0/month`)** — Pure Python stdlib pipeline on GitHub Actions + static Astro site on GitHub Pages.",
        "- **Built-in MCP Server & Static JSON API** — Query latest AI news, weekly digests, and trending GitHub repos directly inside Claude Desktop, Cursor, Windsurf, or any AI agent.",
        "- **Open-Source Radar with 7-Day Star Velocity** — Tracks both major AI repos and indie `<500★` hidden gems with rolling 7-day star gains.",
        "- **Fast Newspaper UX** — Light/Dark mode (system-aware), instant `Ctrl+K` search across articles & repos, category/source/date filters, bookmarks, clickable tag & source archives, and 6-language UI.",
        "",
        f"> **Transparency note:** Every story links directly to its dated original source. Latest indexed date: `{latest_date}` · Source availability does not constitute independent fact-checking.",
        "",
        "---",
        "",
        "## 🤖 Connect via MCP (Claude, Cursor, Windsurf)",
        "",
        "Use Neural Pulse as a live AI news & open-source repo tool directly in your coding agent (zero third-party Python dependencies):",
        "",
        "```json",
        "{",
        '  "mcpServers": {',
        '    "neural-pulse-news": {',
        '      "command": "python",',
        '      "args": ["-m", "pipeline.news_mcp"]',
        "    }",
        "  }",
        "}",
        "```",
        "",
        "**Available MCP tools:** `latest_news` (with `query` & `category` filters) · `get_weekly_digests` · `get_trending_repos` (`trending` / `emerging`).",
        "",
        "### 🔌 Static JSON & RSS Endpoints",
        "",
        "```bash",
        f"# Latest AI dispatches (JSON)",
        f"curl -s {SITE_URL}/api/news.json | jq '.articles[:3]'",
        "",
        f"# Trending & emerging AI repositories (JSON)",
        f"curl -s {SITE_URL}/api/repos.json | jq '.trending[:5]'",
        "```",
        "",
        "---",
        "",
        "## 🏗️ Architecture",
        "",
        "```mermaid",
        "flowchart LR",
        '    A["26 Official Feeds<br/>Anthropic, OpenAI, DeepMind,<br/>Apple, AWS, NVIDIA, arXiv…"] --> C["Deduplicate & Enrich<br/>URL + Fuzzy Title + Page Excerpt"]',
        '    B["Social Discovery<br/>Hacker News, Reddit, X/Twitter,<br/>HF Daily Papers"] --> C',
        '    C --> D["Grounded Summary & Tags<br/>Optional Gemini Flash JSON"]',
        '    D --> E["Markdown Content +<br/>Discord / Telegram Broadcast"]',
        '    E --> F["Astro Static Build<br/>Site + RSS + JSON API + MCP"]',
        "```",
        "",
        "---",
        "",
        "## 🔥 Trending & Novel Open-Source AI Repositories",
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
        "## 🚀 Emerging AI & Community Launchpad (<500 Stars)",
        "",
        f"> 💡 **Building an indie AI tool?** [Submit your repository via GitHub Issue]({SUBMIT_ISSUE_URL}) to get featured.",
        "",
        "| Repository | Stars | Last Commit | Category | Language | Description |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ])

    for r in emerging_repos[:6]:
        desc = r["description"].replace("|", "-")[:85] + ("..." if len(r["description"]) > 85 else "")
        lines.append(f"| [{r['name']}]({r['url']}) | `★ {r['stars']}` | `{r.get('pushed_at', 'Recent')}` | {r.get('tag', 'Indie')} | `{r.get('language', 'Python')}` | {desc} |")

    lines.extend([
        "",
        "<details>",
        "<summary>🏅 <strong>Featured on Neural Pulse? Add the badge to your README</strong></summary>",
        "",
        "```markdown",
        f"[![Featured on Neural Pulse](https://img.shields.io/badge/Featured_on-Neural_Pulse-b91c1c?style=flat-square&logo=lightning)]({SITE_URL}/#indie-launchpad)",
        "```",
        "",
        "</details>",
        "",
        "---",
        "",
        f"## 📰 Latest {len(readme_articles)} Source-Linked AI Stories",
        "",
        "| Date | Category | Headline (.md Source) | Source excerpt | Live Web View | Original source |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ])
    lines.extend(_render_article_rows(readme_articles, lang="en"))

    lines.extend([
        "",
        f"> 📚 Looking for older coverage? Browse all **{len(articles)}** indexed stories in [ARCHIVE.md](ARCHIVE.md) or search interactively on the [live website]({SITE_URL}/).",
        "",
        "<details>",
        f"<summary>🇹🇷 <strong>Türkçe — En Son {len(readme_articles)} Haber ve Özetler</strong></summary>",
        "",
        f"> **Ne İşe Yarar:** Neural Pulse 26 resmî kaynaktan yapay zekâ haberlerini otomatik tarar, kaynak bağlantısıyla yayımlar ve MCP + JSON API sunar. Toplam haber: `{len(articles)}` ([Tam Arşiv](ARCHIVE.md)).",
        "",
        "| Tarih | Kategori | Haber Başlığı (.md Dosyası) | Özet | Canlı Okuma | Orijinal Kaynak |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ])
    lines.extend(_render_article_rows(readme_articles, lang="tr"))

    lines.extend([
        "",
        "</details>",
        "",
        "---",
        "",
        "## 🛠️ Self-Host / Fork in 2 Minutes",
        "",
        "1. Fork this repository and enable **GitHub Pages** (`Source: GitHub Actions`).",
        "2. *(Optional)* Add secrets under **Settings → Secrets and variables → Actions**:",
        "   - `GEMINI_API_KEY` — Grounded JSON summaries, key takeaways, tags & Turkish translations.",
        "   - `X_BEARER_TOKEN` — Live ingestion from 14 official AI X/Twitter accounts.",
        "   - `REDDIT_CLIENT_ID` & `REDDIT_CLIENT_SECRET` — Rate-limit-free Reddit OAuth2 discovery (`r/ClaudeAI`, `r/LocalLLaMA`, `r/OpenAI`, `r/MachineLearning`).",
        "   - `DISCORD_WEBHOOK_URL` / `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHAT_ID` — Auto-broadcast new dispatches and weekly digests.",
        "3. Run locally:",
        "",
        "```bash",
        "npm ci && npm run dev",
        "python -m unittest discover -s tests -v",
        "```",
        "",
        "## License",
        "",
        "The code is [MIT](LICENSE). Headlines, excerpts and linked articles belong to their original sources.",
        "",
        "---",
        "",
        '<div align="center">',
        "<sub>If you find Neural Pulse useful, consider giving the repo a ⭐ — it helps other builders discover the project!</sub>",
        "</div>",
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
