"""Discover recent AI stories from official primary-source feeds."""

import html
import json
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
from pathlib import Path

from pipeline.social_discovery import (
    discover_primary_candidates,
    fetch_page_excerpt,
    is_official,
    parse_page_metadata,
)

HISTORY_FILE = Path(__file__).parent / "history.json"
FEEDS = [
    # Frontier Model Labs
    {"name": "Anthropic Newsroom", "type": "anthropic_html", "url": "https://www.anthropic.com/news", "category": "LLMs & Foundation Models", "score": 60},
    {"name": "Anthropic Research", "type": "anthropic_html", "url": "https://www.anthropic.com/research", "category": "AI Research", "score": 58},
    {"name": "Anthropic Engineering", "type": "anthropic_html", "url": "https://www.anthropic.com/engineering", "category": "LLMs & Foundation Models", "score": 58},
    {"name": "OpenAI News", "type": "rss", "url": "https://openai.com/news/rss.xml", "category": "LLMs & Foundation Models", "score": 58},
    {"name": "Google DeepMind", "type": "rss", "url": "https://blog.google/technology/google-deepmind/rss/", "category": "LLMs & Foundation Models", "score": 56},
    {"name": "Google AI Blog", "type": "rss", "url": "https://blog.google/technology/ai/rss/", "category": "LLMs & Foundation Models", "score": 52},
    # Open Source & Developer Ecosystems
    {"name": "Hugging Face Blog", "type": "atom", "url": "https://huggingface.co/blog/feed.xml", "category": "Open Source AI", "score": 52},
    {"name": "Qwen Blog", "type": "rss", "url": "https://qwenlm.github.io/blog/index.xml", "category": "Open Source AI", "score": 52},
    {"name": "Ollama Blog", "type": "rss", "url": "https://ollama.com/blog/rss.xml", "category": "Open Source AI", "score": 48},
    {"name": "Together AI", "type": "rss", "url": "https://www.together.ai/blog/rss.xml", "category": "Open Source AI", "score": 48},
    {"name": "PyTorch Blog", "type": "rss", "url": "https://pytorch.org/blog/feed/", "category": "Open Source AI", "score": 48},
    {"name": "Meta Engineering AI", "type": "rss", "url": "https://engineering.fb.com/category/ml-applications/feed/", "category": "Open Source AI", "score": 48},
    # Research Labs & Universities
    {"name": "Google Research", "type": "rss", "url": "https://research.google/blog/rss/", "category": "AI Research", "score": 50},
    {"name": "Apple ML Research", "type": "rss", "url": "https://machinelearning.apple.com/rss.xml", "category": "AI Research", "score": 50},
    {"name": "Microsoft Research", "type": "rss", "url": "https://www.microsoft.com/en-us/research/feed/", "category": "AI Research", "score": 48},
    {"name": "BAIR (Berkeley AI)", "type": "rss", "url": "https://bair.berkeley.edu/blog/feed.xml", "category": "AI Research", "score": 46},
    {"name": "MIT AI News", "type": "rss", "url": "https://news.mit.edu/topic/mitartificial-intelligence2-rss.xml", "category": "AI Research", "score": 44},
    {"name": "Stanford SAIL", "type": "rss", "url": "https://ai.stanford.edu/blog/feed.xml", "category": "AI Research", "score": 46},
    # Cloud & Industry Infrastructure
    {"name": "AWS Machine Learning", "type": "rss", "url": "https://aws.amazon.com/blogs/machine-learning/feed/", "category": "Industry & Startups", "score": 46},
    {"name": "GitHub AI & ML", "type": "rss", "url": "https://github.blog/ai-and-ml/feed/", "category": "Industry & Startups", "score": 46},
    {"name": "Cloudflare AI", "type": "rss", "url": "https://blog.cloudflare.com/tag/ai/rss/", "category": "Industry & Startups", "score": 44},
    # Hardware & Robotics
    {"name": "NVIDIA AI Blog", "type": "rss", "url": "https://blogs.nvidia.com/feed/", "category": "Robotics & Hardware", "score": 48},
    # Academic Preprints (arXiv)
    {"name": "arXiv (cs.AI)", "type": "rss", "url": "https://rss.arxiv.org/rss/cs.AI", "category": "AI Research", "score": 40},
    {"name": "arXiv (cs.LG)", "type": "rss", "url": "https://rss.arxiv.org/rss/cs.LG", "category": "AI Research", "score": 40},
    {"name": "arXiv (cs.CL)", "type": "rss", "url": "https://rss.arxiv.org/rss/cs.CL", "category": "LLMs & Foundation Models", "score": 40},
    {"name": "arXiv (cs.RO)", "type": "rss", "url": "https://rss.arxiv.org/rss/cs.RO", "category": "Robotics & Hardware", "score": 40},
]
RELEVANCE_PATTERNS = [
    r"\b(ai|artificial intelligence)\b",
    r"\b(llm|llms|foundation model|foundation models)\b",
    r"\b(deep learning|machine learning)\b",
    r"\b(neural network|transformers?|reasoning|benchmarks?)\b",
    r"\b(gpus?|chip|silicon|accelerator|robotics|embodied ai|humanoid)\b",
    r"\b(open source|weights|checkpoint|autonomous agent|agents|agentic|mcp)\b",
    r"\b(gemini|openai|chatgpt|claude|anthropic|deepmind|deepseek|mistral|llama|qwen|ollama|pytorch|vllm|bedrock|sagemaker|copilot|mlx|groq|gpt[-\s]?\d+|opus\s+\d+(?:\.\d+)?)\b",
]
COMPILED_PATTERNS = [re.compile(p, re.IGNORECASE) for p in RELEVANCE_PATTERNS]
RUMOR_RE = re.compile(r"\b(rumou?rs?|leaks?|leaked|speculation|unreleased|unconfirmed|reportedly|allegedly|expected)\b", re.I)
STOPWORDS = {"a", "an", "the", "for", "and", "or", "of", "to", "in", "on", "with", "via", "from", "by", "is", "are", "how", "new", "ai"}


def clean_html(raw_html: str) -> str:
    if not raw_html:
        return ""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw_html))).strip()


def source_excerpt(summary: str, max_chars: int = 1200) -> str:
    """Keep source text readable without ending an excerpt mid-sentence."""
    summary = re.sub(r"^arXiv:\S+\s+Announce Type:\s+\w+\s+Abstract:\s*", "", summary)
    if len(summary) <= max_chars:
        return summary
    endings = [match.start() for match in re.finditer(r"(?<=[.!?])\s+", summary[:max_chars])]
    if endings and endings[-1] >= 200:
        return summary[: endings[-1]].strip()
    return summary[:max_chars].rsplit(" ", 1)[0].strip() + "…"


def clean_url(url: str) -> str:
    if not url:
        return ""
    parsed = urllib.parse.urlparse(url)
    pairs = [
        (k, v)
        for k, v in urllib.parse.parse_qsl(parsed.query)
        if not k.startswith("utm_") and k not in ("ref", "source", "feed")
    ]
    path = parsed.path.rstrip("/") or "/"
    return urllib.parse.urlunparse(
        (parsed.scheme.lower(), parsed.netloc.lower(), path, parsed.params, urllib.parse.urlencode(pairs), "")
    )


def title_tokens(title: str) -> set[str]:
    words = re.findall(r"[a-z0-9]+", title.lower())
    return {w for w in words if len(w) > 2 and w not in STOPWORDS}


def is_similar_title(title_a: str, title_b: str, threshold: float = 0.78) -> bool:
    """Detect near-duplicate headlines across feeds using Jaccard token overlap."""
    tokens_a = title_tokens(title_a)
    tokens_b = title_tokens(title_b)
    if len(tokens_a) < 3 or len(tokens_b) < 3:
        return title_a.strip().lower() == title_b.strip().lower()
    intersection = len(tokens_a & tokens_b)
    union = len(tokens_a | tokens_b)
    return (intersection / union) >= threshold if union else False


def load_history() -> dict:
    try:
        return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"seen_urls": [], "published_articles": []}


def save_history(history: dict):
    HISTORY_FILE.write_text(json.dumps(history, indent=2, ensure_ascii=False), encoding="utf-8")


def is_relevant(title: str, summary: str) -> bool:
    return any(p.search(title + " " + summary) for p in COMPILED_PATTERNS)


def parse_publication_date(value: str) -> datetime | None:
    if not value:
        return None
    try:
        date = parsedate_to_datetime(value)
    except (TypeError, ValueError, IndexError):
        try:
            date = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
        except (AttributeError, ValueError):
            date = None
    if date is None:
        for fmt in ("%B %d, %Y", "%b %d, %Y", "%Y-%m-%d"):
            try:
                date = datetime.strptime(value.strip(), fmt).replace(tzinfo=timezone.utc)
                break
            except ValueError:
                pass
    if date is not None and date.tzinfo is None:
        date = date.replace(tzinfo=timezone.utc)
    return date.astimezone(timezone.utc) if date else None


def recent_date(value: str, days: int = 7) -> bool:
    published = parse_publication_date(value)
    if published is None:
        return False
    age = datetime.now(timezone.utc) - published
    return timedelta(0) <= age <= timedelta(days=days)


def verify_live_url(url: str, timeout: int = 8) -> bool:
    """Require an accessible official HTTPS page; reachability is not fact-checking."""
    if not is_official(url):
        return False
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "NeuralPulse/1.0"})
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status == 200
    except Exception:
        return False


class _AnthropicNewsParser(HTMLParser):
    """Parse dated visible links from the official newsroom listing."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.items, self.current, self.stack = [], None, []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a" and attrs.get("href", "").startswith("/"):
            self._finish()
            self.current = {
                "url": urllib.parse.urljoin("https://www.anthropic.com", attrs["href"]),
                "title": "",
                "summary": "",
                "published": "",
            }
        if self.current is None:
            return
        self.stack.append(tag)
        if tag == "time":
            self.current["published"] = attrs.get("datetime", "")

    def handle_data(self, data):
        if self.current is None:
            return
        text = data.strip()
        if not text:
            return
        if "time" in self.stack and not self.current["published"]:
            self.current["published"] = text
        elif any(t in self.stack for t in ("h1", "h2", "h3")):
            self.current["title"] += " " + text
        elif "p" in self.stack:
            self.current["summary"] += " " + text

    def handle_endtag(self, tag):
        if self.current is None:
            return
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i] == tag:
                self.stack = self.stack[:i]
                break
        if tag == "a":
            self._finish()

    def _finish(self):
        if self.current:
            for field in ("title", "summary", "published"):
                self.current[field] = self.current[field].strip()
            if self.current["title"] and self.current["summary"] and self.current["published"]:
                self.items.append(self.current)
        self.current, self.stack = None, []


def _fetch_anthropic_listing(listing_url: str, max_pages: int = 12) -> list[dict]:
    """Extract article URLs from Anthropic /news, /research, or /engineering and read their official metadata."""
    request = urllib.request.Request(
        listing_url,
        headers={"User-Agent": "NeuralPulse/1.1 (+https://github.com/Emirfs/ai-news-hub)"},
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        html_text = response.read().decode("utf-8", errors="replace")

    seen_paths: list[str] = []
    seen_set: set[str] = set()
    for match in re.finditer(r'href="(/(?:news|research|engineering)/[a-z0-9][a-z0-9-]{2,})"', html_text):
        path = match.group(1)
        if path not in seen_set:
            seen_set.add(path)
            seen_paths.append(path)

    parser = _AnthropicNewsParser()
    parser.feed(html_text)
    if parser.items:
        return parser.items

    def _load_one(path: str) -> dict | None:
        full_url = urllib.parse.urljoin("https://www.anthropic.com", path)
        try:
            req = urllib.request.Request(
                full_url,
                headers={"User-Agent": "NeuralPulse/1.1 (+https://github.com/Emirfs/ai-news-hub)"},
            )
            with urllib.request.urlopen(req, timeout=12) as resp:
                page_html = resp.read(500_000).decode("utf-8", errors="replace")
            title, excerpt, published = parse_page_metadata(page_html)
            if title and excerpt and published:
                return {"url": full_url, "title": title, "summary": excerpt, "published": published}
        except Exception:
            return None
        return None

    entries: list[dict] = []
    with ThreadPoolExecutor(max_workers=6) as pool:
        futs = [pool.submit(_load_one, p) for p in seen_paths[:max_pages]]
        for fut in as_completed(futs):
            result = fut.result()
            if result:
                entries.append(result)
    return entries


def fetch_feed_data(feed: dict) -> list[dict]:
    try:
        if feed["type"] == "anthropic_html":
            entries = _fetch_anthropic_listing(feed["url"])
        else:
            request = urllib.request.Request(
                feed["url"],
                headers={"User-Agent": "NeuralPulse/1.1 (+https://github.com/Emirfs/ai-news-hub)"},
            )
            with urllib.request.urlopen(request, timeout=20) as response:
                content = response.read()
            root = ET.fromstring(content)
            ns = {
                "atom": "http://www.w3.org/2005/Atom",
                "dc": "http://purl.org/dc/elements/1.1/",
                "content": "http://purl.org/rss/1.0/modules/content/",
            }
            raw_entries = root.findall(".//item") if feed["type"] == "rss" else root.findall(".//atom:entry", ns)
            entries = []
            for entry in raw_entries:
                def text(*names):
                    for name in names:
                        elem = entry.find(name, ns)
                        if elem is not None and elem.text:
                            return elem.text.strip()
                    return ""

                link = entry.find("link", ns)
                if link is None:
                    link = entry.find("atom:link", ns)
                url = (link.get("href") or link.text or "").strip() if link is not None else ""
                cat = entry.find("category")
                category = (
                    "AI Research"
                    if feed["name"] == "OpenAI News" and cat is not None and (cat.text or "").lower() == "research"
                    else feed["category"]
                )
                entries.append({
                    "title": text("title", "atom:title"),
                    "summary": text("description", "summary", "atom:summary", "content:encoded"),
                    "url": url,
                    "published": text("pubDate", "published", "updated", "atom:published", "atom:updated", "dc:date"),
                    "category": category,
                })
        items = []
        base_score = feed.get("score", 40)
        for entry in entries:
            title, summary = clean_html(entry.get("title", "")), clean_html(entry.get("summary", ""))
            url = clean_url(entry.get("url", ""))
            if title and summary and url:
                items.append({
                    "title": title,
                    "url": url,
                    "summary": source_excerpt(summary),
                    "source_name": feed["name"],
                    "default_category": entry.get("category", feed["category"]),
                    "published": entry.get("published", ""),
                    "score": base_score,
                    "is_primary_source": True,
                })
        return items
    except Exception as exc:
        print(f"ERROR: Feed fetch failed: {feed['name']} ({feed['url']}): {exc}")
        return []


def _published_metadata() -> tuple[set[str], list[str]]:
    urls: set[str] = set()
    titles: list[str] = []
    news_dir = Path(__file__).resolve().parent.parent / "src" / "content" / "news"
    if not news_dir.exists():
        return urls, titles
    for article in news_dir.glob("*.md"):
        try:
            content = article.read_text(encoding="utf-8")
            url_match = re.search(r'^sourceUrl:\s*["\']?([^"\'\n]+)', content, re.M)
            if url_match:
                urls.add(clean_url(url_match.group(1).strip()))
            title_match = re.search(r'^title:\s*["\']?(.*?)["\']?\s*$', content, re.M)
            if title_match:
                titles.append(title_match.group(1).strip().strip('"'))
        except OSError as exc:
            print(f"WARNING: Could not inspect {article.name}: {exc}")
    return urls, titles


def collect_candidate_news(max_items: int = 5) -> list[dict]:
    """Select recent, sourced, deduplicated stories from official feeds and discovery."""
    history = load_history()
    seen_urls = {clean_url(url) for url in history.get("seen_urls", [])}
    published_urls, existing_titles = _published_metadata()
    seen_urls.update(published_urls)
    for pub in history.get("published_articles", []):
        if pub.get("title"):
            existing_titles.append(pub["title"])

    sources: list[dict] = []
    with ThreadPoolExecutor(max_workers=10) as pool:
        feed_futures = [pool.submit(fetch_feed_data, feed) for feed in FEEDS]
        discovery_future = pool.submit(discover_primary_candidates)
        for fut in as_completed(feed_futures):
            sources.extend(fut.result() or [])
        try:
            sources.extend(discovery_future.result() or [])
        except Exception as exc:
            print(f"Discovery pool error: {exc}")

    unique: dict[str, dict] = {}
    for item in sources:
        url = clean_url(item.get("url", ""))
        title = item.get("title", "").strip()
        summary = item.get("summary", "").strip()
        if not url or not title or not summary or url in seen_urls:
            continue
        if not recent_date(item.get("published", "")) or not is_relevant(title, summary):
            continue
        if RUMOR_RE.search(title) or RUMOR_RE.search(summary):
            continue
        if any(is_similar_title(title, prev) for prev in existing_titles):
            continue
        item.update(url=url, title=title, summary=summary)
        if url not in unique or item["score"] > unique[url]["score"]:
            unique[url] = item

    # Deduplicate similar titles among new candidates (keeping highest-scored)
    ranked = sorted(
        unique.values(),
        key=lambda story: (story["score"], parse_publication_date(story["published"])),
        reverse=True,
    )
    deduped: list[dict] = []
    for candidate in ranked:
        if any(is_similar_title(candidate["title"], chosen["title"]) for chosen in deduped):
            continue
        deduped.append(candidate)

    eligible: list[dict] = []
    # Check reachability & enrich short excerpts in parallel for top candidates
    probe_pool = deduped[: max(max_items * 4, 12)]
    live_flags: dict[str, bool] = {}
    to_verify = [item for item in probe_pool if not item.get("skip_live_check")]
    for item in probe_pool:
        if item.get("skip_live_check"):
            live_flags[item["url"]] = True
    with ThreadPoolExecutor(max_workers=10) as pool:
        futs = {pool.submit(verify_live_url, item["url"]): item["url"] for item in to_verify}
        for fut in as_completed(futs):
            live_flags[futs[fut]] = bool(fut.result())

    for item in probe_pool:
        if not live_flags.get(item["url"]):
            continue
        # Enrich stub RSS summaries (e.g. 2-word NVIDIA titles) directly from the official page
        if len(item["summary"]) < 80:
            better_excerpt = fetch_page_excerpt(item["url"])
            if len(better_excerpt) > len(item["summary"]):
                item["summary"] = source_excerpt(better_excerpt)
        if len(item["summary"]) < 40:
            continue
        eligible.append(item)
        if len(eligible) >= max_items:
            break
    return eligible


if __name__ == "__main__":
    for idx, candidate in enumerate(collect_candidate_news(max_items=3), 1):
        print(f"[{idx}] {candidate['title']} ({candidate['source_name']}) -> {candidate['url']}")
