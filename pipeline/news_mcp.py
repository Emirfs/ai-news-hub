"""Read-only MCP stdio server exposing Neural Pulse news, categories, digests, and open-source repos.

Run: python -m pipeline.news_mcp
Set NEWS_RSS_URL to use another deployment of this site's RSS feed.
"""

import json
import os
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from html import unescape
from pathlib import Path

RSS_URL = os.getenv("NEWS_RSS_URL", "https://emirfs.github.io/ai-news-hub/rss.xml")
SITE_URL = RSS_URL.removesuffix("rss.xml")
NEWS_API_URL = f"{SITE_URL}api/news.json"
REPOS_API_URL = f"{SITE_URL}api/repos.json"
LOCAL_DATA_DIR = Path(__file__).resolve().parent.parent / "src" / "data"


def _http_get(url: str, max_bytes: int = 2_000_000) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "NeuralPulseMCP/1.1"})
    with urllib.request.urlopen(request, timeout=12) as response:
        body = response.read(max_bytes + 1)
    if len(body) > max_bytes:
        raise ValueError(f"Response from {url} is too large")
    return body


def latest(limit: int = 5, query: str = "", category: str = "") -> list[dict]:
    """Fetch current published items; never claim they were independently verified."""
    body = _http_get(RSS_URL)
    root = ET.fromstring(body)
    if root.findtext("./channel/title") != "Neural Pulse | Source-linked AI news":
        raise ValueError("The deployed RSS feed has not switched to source-linked articles yet")
    items = []
    for item in root.findall("./channel/item"):
        title = unescape(item.findtext("title", "")).strip()
        description = unescape(item.findtext("description", "")).strip()
        link = (item.findtext("link", "") or "").strip()
        date = (item.findtext("pubDate", "") or "").strip()
        cats = [unescape(c.text or "").strip() for c in item.findall("category") if (c.text or "").strip()]
        if not title or not link.startswith((SITE_URL, "https://emirfs.github.io/ai-news-hub/news/")):
            continue
        if category and not any(category.casefold() in c.casefold() for c in cats):
            continue
        if query and query.casefold() not in (title + " " + description + " " + " ".join(cats)).casefold():
            continue
        try:
            published = parsedate_to_datetime(date).isoformat()
        except (TypeError, ValueError):
            published = date
        items.append({
            "title": title,
            "description": description,
            "published": published,
            "categories": cats,
            "url": link,
        })
        if len(items) >= limit:
            break
    return items


def get_repos(kind: str = "all", limit: int = 8) -> dict:
    """Fetch trending and/or emerging AI repositories from the static API or local data files."""
    try:
        payload = json.loads(_http_get(REPOS_API_URL).decode("utf-8"))
        trending = payload.get("trending", [])
        emerging = payload.get("emerging", [])
    except Exception:
        trending_path = LOCAL_DATA_DIR / "trending_repos.json"
        emerging_path = LOCAL_DATA_DIR / "emerging_repos.json"
        trending = json.loads(trending_path.read_text(encoding="utf-8")) if trending_path.exists() else []
        emerging = json.loads(emerging_path.read_text(encoding="utf-8")) if emerging_path.exists() else []

    if kind == "trending":
        return {"trending": trending[:limit]}
    if kind == "emerging":
        return {"emerging": emerging[:limit]}
    return {"trending": trending[:limit], "emerging": emerging[:limit]}


def reply(message):
    sys.stdout.write(json.dumps(message, ensure_ascii=False, separators=(",", ":")) + "\n")
    sys.stdout.flush()


TOOLS = [
    {
        "name": "latest_news",
        "description": "Get source-attributed AI news from Neural Pulse, with dates, categories, and article links. Not independently fact-checked.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "limit": {"type": "integer", "minimum": 1, "maximum": 20},
                "query": {"type": "string"},
                "category": {"type": "string", "description": "Optional category filter such as 'AI Research' or 'LLMs & Foundation Models'"},
            },
        },
    },
    {
        "name": "get_weekly_digests",
        "description": "List recent Neural Pulse weekly AI briefings and digests.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "limit": {"type": "integer", "minimum": 1, "maximum": 10},
            },
        },
    },
    {
        "name": "get_trending_repos",
        "description": "Get trending and emerging open-source AI repositories tracked by Neural Pulse.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "kind": {"type": "string", "enum": ["all", "trending", "emerging"]},
                "limit": {"type": "integer", "minimum": 1, "maximum": 16},
            },
        },
    },
]


def dispatch(request):
    method = request.get("method")
    if "id" not in request:
        return
    rid = request["id"]
    try:
        if method == "initialize":
            result = {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}, "resources": {}},
                "serverInfo": {"name": "neural-pulse-news", "version": "1.1.0"},
            }
        elif method == "ping":
            result = {}
        elif method == "tools/list":
            result = {"tools": TOOLS}
        elif method == "tools/call":
            name = request.get("params", {}).get("name")
            args = request.get("params", {}).get("arguments") or {}
            if name == "latest_news":
                limit = args.get("limit", 5)
                query = args.get("query", "")
                category = args.get("category", "")
                if type(limit) is not int or not 1 <= limit <= 20 or not isinstance(query, str) or not isinstance(category, str):
                    raise ValueError("Invalid arguments for latest_news")
                data = {"notice": "Source-attributed; not independently fact-checked.", "articles": latest(limit, query, category)}
            elif name == "get_weekly_digests":
                limit = args.get("limit", 5)
                if type(limit) is not int or not 1 <= limit <= 10:
                    raise ValueError("Invalid limit")
                data = {"notice": "Source-attributed weekly briefings.", "digests": latest(limit=limit, category="Weekly Digest")}
            elif name == "get_trending_repos":
                kind = args.get("kind", "all")
                limit = args.get("limit", 8)
                if kind not in ("all", "trending", "emerging") or type(limit) is not int or not 1 <= limit <= 16:
                    raise ValueError("Invalid arguments for get_trending_repos")
                data = get_repos(kind=kind, limit=limit)
            else:
                raise ValueError(f"Unknown tool: {name}")
            result = {"content": [{"type": "text", "text": json.dumps(data, ensure_ascii=False)}]}
        elif method == "resources/list":
            result = {
                "resources": [
                    {"uri": RSS_URL, "name": "Neural Pulse RSS", "mimeType": "application/rss+xml", "description": "Public AI news RSS feed"},
                    {"uri": NEWS_API_URL, "name": "Neural Pulse JSON API", "mimeType": "application/json", "description": "Structured JSON feed of all AI articles"},
                    {"uri": REPOS_API_URL, "name": "Neural Pulse Repos API", "mimeType": "application/json", "description": "Trending and emerging AI GitHub repositories"},
                ]
            }
        elif method == "resources/read":
            uri = request.get("params", {}).get("uri")
            if uri == RSS_URL:
                body = _http_get(RSS_URL)
                if ET.fromstring(body).findtext("./channel/title") != "Neural Pulse | Source-linked AI news":
                    raise ValueError("The deployed RSS feed has not switched to source-linked articles yet")
                result = {"contents": [{"uri": RSS_URL, "mimeType": "application/rss+xml", "text": body.decode("utf-8")}]}
            elif uri in (NEWS_API_URL, REPOS_API_URL):
                body = _http_get(uri)
                result = {"contents": [{"uri": uri, "mimeType": "application/json", "text": body.decode("utf-8")}]}
            else:
                raise ValueError("Unknown resource")
        else:
            reply({"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": "Method not found"}})
            return
        reply({"jsonrpc": "2.0", "id": rid, "result": result})
    except Exception as exc:
        reply({"jsonrpc": "2.0", "id": rid, "error": {"code": -32000, "message": str(exc)}})


def main():
    for line in sys.stdin:
        try:
            dispatch(json.loads(line))
        except (json.JSONDecodeError, TypeError) as exc:
            reply({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(exc)}})


if __name__ == "__main__":
    main()
