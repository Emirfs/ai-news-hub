"""Compile a dated weekly index & grounded thematic briefing of primary-source articles."""

import json
import os
import re
import sys
import urllib.request
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pipeline.broadcast import SITE_URL, broadcast_to_discord, broadcast_to_telegram
from pipeline.repos import TRENDING_FILE

NEWS_DIR = Path(__file__).resolve().parent.parent / "src" / "content" / "news"


def _parse_scalar(raw: str):
    val = raw.strip()
    if not val:
        return ""
    if val.lower() == "true":
        return True
    if val.lower() == "false":
        return False
    if (val.startswith('"') and val.endswith('"')) or (val.startswith("[") and val.endswith("]")) or (val.startswith("{") and val.endswith("}")):
        try:
            return json.loads(val)
        except json.JSONDecodeError:
            pass
    if val.startswith("'") and val.endswith("'"):
        return val[1:-1]
    return val


def extract_frontmatter(content: str) -> tuple[dict, str]:
    """Safely parse YAML/JSON-style frontmatter from markdown content without external deps."""
    match = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*\r?\n?(.*)$", content, re.DOTALL)
    if not match:
        return {}, content

    yaml_block, body = match.groups()
    data: dict = {}
    current_list_key: str | None = None

    for line in yaml_block.splitlines():
        if not line.strip():
            continue
        list_item = re.match(r"^\s+-\s+(.*)$", line)
        if list_item and current_list_key:
            data.setdefault(current_list_key, []).append(_parse_scalar(list_item.group(1)))
            continue

        kv = re.match(r"^([A-Za-z0-9_]+):\s*(.*)$", line)
        if not kv:
            current_list_key = None
            continue
        key, raw_val = kv.group(1), kv.group(2).strip()
        if raw_val == "":
            data[key] = []
            current_list_key = key
        else:
            current_list_key = None
            parsed = _parse_scalar(raw_val)
            if key == "sourcePolicy":
                data[key] = parsed == "primary"
            else:
                data[key] = parsed

    data.setdefault("sourcePolicy", False)
    data.setdefault("isWeeklyDigest", False)
    data.setdefault("tags", [])
    data.setdefault("keyTakeaways", [])
    return data, body


def get_recent_articles(days: int = 7) -> list[dict]:
    """Load only recently published non-digest primary-source articles."""
    articles = []
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    for file in NEWS_DIR.glob("*.md"):
        try:
            meta, _ = extract_frontmatter(file.read_text(encoding="utf-8"))
            if not meta.get("sourcePolicy") or not meta.get("sourceUrl") or meta.get("isWeeklyDigest"):
                continue
            published = datetime.fromisoformat(str(meta["pubDate"]))
            if published.tzinfo is None:
                published = published.replace(tzinfo=timezone.utc)
            if published < cutoff:
                continue
            articles.append({
                "slug": file.stem,
                "title": str(meta["title"]),
                "description": str(meta.get("description", "")),
                "category": str(meta.get("category", "AI Research")),
                "sourceName": str(meta.get("sourceName", "Primary Source")),
                "sourceUrl": str(meta["sourceUrl"]),
                "date": str(meta["pubDate"]),
            })
        except (OSError, KeyError, ValueError) as exc:
            print(f"Skipping invalid weekly source {file.name}: {exc}")
    return articles


def _synthesize_themes_gemini(articles: list[dict]) -> list[str]:
    """Optional grounded executive themes synthesized strictly from the week's stories."""
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not key or not articles:
        return []
    model = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
    digest_input = "\n".join(
        f"- [{a['category']}] {a['title']} ({a['sourceName']}): {a['description']}"
        for a in articles[:25]
    )
    prompt = (
        "Using ONLY the listed AI news stories from this week, return a JSON array of 3 concise "
        "factual takeaway bullets summarizing the main themes. Never add claims or facts outside the list.\n\n"
        f"{digest_input}"
    )
    payload = json.dumps({
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0, "maxOutputTokens": 300, "responseMimeType": "application/json"},
    }).encode("utf-8")
    try:
        req = urllib.request.Request(
            f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}",
            data=payload,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            result = json.loads(resp.read().decode("utf-8"))
        raw = result["candidates"][0]["content"]["parts"][0]["text"].strip()
        raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw, flags=re.DOTALL).strip()
        parsed = json.loads(raw)
        if isinstance(parsed, list):
            return [str(item).strip() for item in parsed if isinstance(item, str) and len(item.strip()) >= 15][:3]
    except Exception as exc:
        print(f"Weekly theme synthesis unavailable ({exc}); continuing with grouped index.")
    return []


def generate_weekly_digest() -> str:
    """Compile a grouped weekly briefing of dated source-backed articles and top open-source repos."""
    articles = get_recent_articles(days=7)
    if not articles:
        print("No source-backed stories for this week's digest.")
        return ""
    articles.sort(key=lambda story: story["date"], reverse=True)
    now = datetime.now(timezone.utc)
    today_iso = now.strftime("%Y-%m-%d")
    week_num = now.strftime("%W")
    target_path = NEWS_DIR / f"{today_iso}-weekly-ai-briefing-w{week_num}.md"
    if target_path.exists():
        return str(target_path)

    themes = _synthesize_themes_gemini(articles)
    grouped: dict[str, list[dict]] = defaultdict(list)
    for story in articles:
        grouped[story["category"]].append(story)

    if not themes:
        themes = [
            f"{cat}: {len(items)} source-linked {'story' if len(items) == 1 else 'stories'} indexed this week."
            for cat, items in sorted(grouped.items(), key=lambda kv: len(kv[1]), reverse=True)[:3]
        ]

    lines = [
        "Stories published this week, grouped by category and linked to their original sources.",
        "The underlying claims have not been independently verified.",
        "",
    ]

    for category, cat_stories in sorted(grouped.items(), key=lambda kv: len(kv[1]), reverse=True):
        lines.extend([f"## {category} ({len(cat_stories)})", ""])
        for story in cat_stories:
            lines.extend([
                f"### {story['title']}",
                "",
                f"{story['description']}",
                "",
                f"Published `{story['date']}` • [Original source ({story['sourceName']})]({story['sourceUrl']})",
                "",
            ])

    if TRENDING_FILE.exists():
        try:
            repos = json.loads(TRENDING_FILE.read_text(encoding="utf-8"))[:5]
            if repos:
                lines.extend(["## Open-Source Radar Snapshot", ""])
                for r in repos:
                    delta = f" (+{r['stars_delta']} 7d)" if r.get("stars_delta", 0) > 0 else ""
                    lines.append(f"- **[{r['name']}]({r['url']})** (`★ {r['stars']}`{delta}) — {r['description']}")
                lines.append("")
        except Exception:
            pass

    title = f"Weekly AI Briefing (Week {week_num}): {len(articles)} source-linked stories"
    description = f"A categorized digest of {len(articles)} AI developments across {len(grouped)} domains, linked to primary sources."
    takeaways_yaml = "keyTakeaways:\n" + "\n".join(f"  - {json.dumps(t, ensure_ascii=False)}" for t in themes)

    content = f"""---
title: {json.dumps(title, ensure_ascii=False)}
description: {json.dumps(description, ensure_ascii=False)}
pubDate: {today_iso}
category: "Weekly Digest"
tags: ["Weekly Digest", "AI Briefing"]
author: "Neural Pulse"
sourceUrl: ""
sourceName: "Neural Pulse"
isWeeklyDigest: true
sourcePolicy: primary
{takeaways_yaml}
---

{chr(10).join(lines)}
"""
    target_path.write_text(content, encoding="utf-8")
    print(f"Generated source-linked weekly briefing: {target_path.name}")

    article_url = f"{SITE_URL}/news/{target_path.stem}/"
    broadcast_payload = {
        "title": title,
        "description": description,
        "category": "Weekly Digest",
        "sourceName": "Neural Pulse",
        "sourceUrl": article_url,
    }
    broadcast_to_discord(broadcast_payload, article_url)
    broadcast_to_telegram(broadcast_payload, article_url)
    return str(target_path)


if __name__ == "__main__":
    generate_weekly_digest()
