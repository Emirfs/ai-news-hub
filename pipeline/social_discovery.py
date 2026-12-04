"""Discover AI announcements from Reddit, X/Twitter, Hacker News, and Hugging Face."""

import base64
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from html import unescape
from html.parser import HTMLParser

USER_AGENT = "NeuralPulse/1.1 (+https://github.com/Emirfs/ai-news-hub)"
OFFICIAL_HOSTS = {
    "anthropic.com",
    "www.anthropic.com",
    "claude.com",
    "www.claude.com",
    "openai.com",
    "www.openai.com",
    "developers.openai.com",
    "huggingface.co",
    "arxiv.org",
    "export.arxiv.org",
    "rss.arxiv.org",
    "blogs.nvidia.com",
    "deepmind.google",
    "blog.google",
    "research.google",
    "machinelearning.apple.com",
    "ai.meta.com",
    "engineering.fb.com",
    "mistral.ai",
    "www.microsoft.com",
    "deepseek.com",
    "api-docs.deepseek.com",
    "qwenlm.github.io",
    "ollama.com",
    "www.together.ai",
    "together.ai",
    "pytorch.org",
    "aws.amazon.com",
    "github.blog",
    "blog.cloudflare.com",
    "bair.berkeley.edu",
    "news.mit.edu",
    "ai.stanford.edu",
    "x.com",
    "twitter.com",
    "www.reddit.com",
    "old.reddit.com",
    "reddit.com",
}

OFFICIAL_X_HANDLES = {
    "anthropicai",
    "claudeai",
    "openai",
    "openaidevs",
    "googledeepmind",
    "deepseek_ai",
    "mistralai",
    "huggingface",
    "nvidiaai",
    "alibaba_qwen",
    "xai",
    "karpathy",
    "sama",
    "ylecun",
    "ollama",
    "metaai",
}

OFFICIAL_HF_ORGS = {
    "qwen",
    "deepseek-ai",
    "meta-llama",
    "mistralai",
    "google",
    "microsoft",
    "nvidia",
    "openai",
    "anthropic",
    "apple",
    "allenai",
    "huggingfaceh4",
    "black-forest-labs",
}

REDDIT_SUBREDDITS = [
    "ClaudeAI",
    "Anthropic",
    "OpenAI",
    "LocalLLaMA",
    "MachineLearning",
    "artificial",
]

REDDIT_FEEDS = [f"https://www.reddit.com/r/{sub}/hot.rss" for sub in REDDIT_SUBREDDITS]


def fetch(url: str, headers: dict | None = None, timeout: int = 12) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, **(headers or {})})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read(1_000_001)


def is_official_x_url(url: str) -> bool:
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or parsed.hostname not in ("x.com", "twitter.com"):
        return False
    parts = [p for p in parsed.path.split("/") if p]
    return len(parts) >= 3 and parts[0].lower() in OFFICIAL_X_HANDLES and parts[1] == "status"


def is_allowed_reddit_url(url: str) -> bool:
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or parsed.hostname not in ("reddit.com", "www.reddit.com", "old.reddit.com"):
        return False
    parts = [p for p in parsed.path.split("/") if p]
    return len(parts) >= 4 and parts[0].lower() == "r" and parts[1].lower() in {s.lower() for s in REDDIT_SUBREDDITS} and parts[2] == "comments"


def is_official(url: str) -> bool:
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or parsed.hostname not in OFFICIAL_HOSTS:
        return False
    host = parsed.hostname
    if host in ("x.com", "twitter.com"):
        return is_official_x_url(url)
    if host in ("reddit.com", "www.reddit.com", "old.reddit.com"):
        return is_allowed_reddit_url(url)
    if host == "huggingface.co":
        if parsed.path.startswith("/blog/"):
            return True
        parts = [p for p in parsed.path.split("/") if p]
        return len(parts) == 2 and parts[0].lower() in OFFICIAL_HF_ORGS
    if host in ("arxiv.org", "export.arxiv.org"):
        return parsed.path.startswith("/abs/")
    if host == "www.microsoft.com":
        return parsed.path.startswith("/en-us/research/")
    if host == "aws.amazon.com":
        return parsed.path.startswith("/blogs/")
    if host == "qwenlm.github.io":
        return parsed.path.startswith("/blog/")
    if host == "ollama.com":
        return parsed.path.startswith("/blog/")
    return True


class Metadata(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = self.description = self.published = ""
        self._in_p = False
        self._current_p: list[str] = []
        self.paragraphs: list[str] = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta":
            key = attrs.get("property", attrs.get("name", "")).lower()
            value = (attrs.get("content", "") or "").strip()
            if key in ("og:title", "twitter:title") and not self.title:
                self.title = value
            elif key in ("og:description", "description", "twitter:description") and not self.description:
                self.description = value
            elif key in ("article:published_time", "datepublished", "pubdate", "citation_date") and not self.published:
                self.published = value
        elif tag == "time" and not self.published:
            dt = attrs.get("datetime") or attrs.get("dateTime") or ""
            if dt:
                self.published = dt.strip()
        elif tag == "p" and len(self.paragraphs) < 4:
            self._in_p = True
            self._current_p = []

    def handle_data(self, data):
        if self._in_p:
            self._current_p.append(data)

    def handle_endtag(self, tag):
        if tag == "p" and self._in_p:
            self._in_p = False
            text = re.sub(r"\s+", " ", "".join(self._current_p)).strip()
            if len(text) >= 60:
                self.paragraphs.append(text)
            self._current_p = []

    def best_excerpt(self) -> str:
        if len(self.description) >= 80:
            return self.description
        if self.paragraphs:
            return " ".join(self.paragraphs[:2])[:1200]
        return self.description


def parse_page_metadata(html_text: str) -> tuple[str, str, str]:
    """Extract (title, excerpt, published_date) from an HTML page, including JSON-LD datePublished."""
    parser = Metadata()
    parser.feed(html_text)
    published = parser.published
    if not published:
        m = re.search(r'"datePublished"\s*:\s*"([^"]+)"', html_text)
        if m:
            published = m.group(1).strip()
    return parser.title.strip(), parser.best_excerpt().strip(), published.strip()


def fetch_page_excerpt(url: str) -> str:
    """Fetch a clean description or opening paragraphs from an official primary page."""
    if not is_official(url):
        return ""
    try:
        html_text = fetch(url).decode("utf-8", errors="replace")
        _, excerpt, _ = parse_page_metadata(html_text)
        return excerpt
    except Exception:
        return ""


def primary_item(url: str, fallback_title: str = "", fallback_published: str = "", source_override: str = "", score: int = 45) -> dict | None:
    """Fetch metadata from an official page and build a candidate story."""
    if not is_official(url):
        return None
    try:
        html_text = fetch(url).decode("utf-8", errors="replace")
        title, excerpt, published = parse_page_metadata(html_text)
        title = title or fallback_title
        published = published or fallback_published
        if not (title and excerpt and published):
            return None
        host = urllib.parse.urlparse(url).hostname or ""
        source_name = source_override or host
        category = "AI Research"
        if host in ("anthropic.com", "www.anthropic.com", "claude.com", "www.claude.com"):
            source_name = source_override or "Anthropic"
            category = "AI Research" if "/research/" in url else "LLMs & Foundation Models"
        elif host in ("openai.com", "www.openai.com", "developers.openai.com"):
            source_name = source_override or "OpenAI News"
            category = "LLMs & Foundation Models"
        elif host == "huggingface.co":
            source_name = source_override or "Hugging Face"
            category = "Open Source AI"
        return {
            "title": title,
            "summary": excerpt,
            "url": url,
            "published": published,
            "source_name": source_name,
            "default_category": category,
            "score": score,
            "is_primary_source": True,
        }
    except Exception as exc:
        print(f"Discovery source unavailable: {url}: {exc}")
        return None


def _get_reddit_oauth_token() -> str | None:
    client_id = os.getenv("REDDIT_CLIENT_ID", "").strip()
    client_secret = os.getenv("REDDIT_CLIENT_SECRET", "").strip()
    if not client_id or not client_secret:
        return None
    try:
        creds = base64.b64encode(f"{client_id}:{client_secret}".encode("utf-8")).decode("ascii")
        req = urllib.request.Request(
            "https://www.reddit.com/api/v1/access_token",
            data=b"grant_type=client_credentials",
            headers={
                "Authorization": f"Basic {creds}",
                "User-Agent": "python:neural-pulse-news:v1.1 (by /u/emirfs)",
                "Content-Type": "application/x-www-form-urlencoded",
            },
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode("utf-8")).get("access_token")
    except Exception as exc:
        print(f"Reddit OAuth unavailable: {exc}")
        return None


def discover_reddit_candidates() -> tuple[list[dict], set[str]]:
    """
    Pull hot posts from AI subreddits via Reddit OAuth2 API (when configured)
    or public RSS fallback. Returns (direct_community_items, official_links).
    """
    items: list[dict] = []
    links: set[str] = set()
    token = _get_reddit_oauth_token()

    if token:
        headers = {
            "Authorization": f"Bearer {token}",
            "User-Agent": "python:neural-pulse-news:v1.1 (by /u/emirfs)",
        }
        for sub in REDDIT_SUBREDDITS:
            try:
                url = f"https://oauth.reddit.com/r/{sub}/hot?limit=15"
                payload = json.loads(fetch(url, headers=headers))
                for child in payload.get("data", {}).get("children", []):
                    post = child.get("data", {})
                    if post.get("stickied") or post.get("over_18"):
                        continue
                    post_url = (post.get("url") or "").strip()
                    permalink = f"https://www.reddit.com{post.get('permalink', '')}"
                    title = (post.get("title") or "").strip()
                    selftext = re.sub(r"\s+", " ", (post.get("selftext") or "")).strip()
                    score = int(post.get("score") or 0)
                    created_utc = post.get("created_utc")
                    if not created_utc or not title:
                        continue
                    pub_iso = datetime.fromtimestamp(float(created_utc), tz=timezone.utc).isoformat()

                    # Collect linked official primary URLs
                    if post_url and is_official(post_url) and not is_allowed_reddit_url(post_url):
                        links.add(post_url)
                    for match in re.findall(r'https://[^\s"<>)\]]+', selftext):
                        cleaned = urllib.parse.unquote(match).rstrip("&;.,)")
                        if is_official(cleaned) and not is_allowed_reddit_url(cleaned):
                            links.add(cleaned)

                    # Also include high-signal Reddit discussions directly
                    if score >= 150 and len(selftext) >= 120:
                        items.append({
                            "title": title,
                            "summary": selftext[:1200],
                            "url": permalink,
                            "published": pub_iso,
                            "source_name": f"Reddit r/{sub}",
                            "default_category": "Open Source AI" if sub == "LocalLLaMA" else "LLMs & Foundation Models" if sub in ("ClaudeAI", "Anthropic", "OpenAI") else "AI Research",
                            "score": min(52, 35 + score // 100),
                            "is_primary_source": True,
                            "skip_live_check": True,
                        })
            except Exception as exc:
                print(f"Reddit OAuth fetch note (r/{sub}): {exc}")
        return items, links

    # Unauthenticated RSS fallback (best effort)
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    for sub in REDDIT_SUBREDDITS[:4]:
        rss_url = f"https://www.reddit.com/r/{sub}/hot.rss"
        try:
            root = ET.fromstring(fetch(rss_url, headers={"User-Agent": "python:neural-pulse-news:v1.1 (by /u/emirfs)"}))
            for entry in root.findall("atom:entry", ns)[:15]:
                content = unescape(unescape(ET.tostring(entry, encoding="unicode")))
                for candidate in re.findall(r'https://[^\s"<>]+', content):
                    decoded = urllib.parse.unquote(candidate).rstrip("&;.,)")
                    if is_official(decoded) and not is_allowed_reddit_url(decoded):
                        links.add(decoded)
        except Exception as exc:
            print(f"Reddit RSS unavailable (r/{sub}): {exc}")

    return items, links


def discover_x_candidates() -> tuple[list[dict], set[str]]:
    """
    Pull recent official AI announcements from X API v2 when X_BEARER_TOKEN is set.
    Captures both linked official articles and direct official X announcements.
    """
    items: list[dict] = []
    links: set[str] = set()
    token = os.getenv("X_BEARER_TOKEN", "").strip()
    if not token:
        return items, links

    handle_groups = [
        ["AnthropicAI", "claudeai", "OpenAI", "OpenAIDevs", "GoogleDeepMind", "deepseek_ai", "MistralAI"],
        ["huggingface", "NVIDIAAI", "Alibaba_Qwen", "xai", "karpathy", "sama", "ylecun"],
    ]

    for group in handle_groups:
        from_clause = " OR ".join(f"from:{h}" for h in group)
        query = f"({from_clause}) -is:retweet -is:reply"
        url = (
            "https://api.x.com/2/tweets/search/recent?query="
            + urllib.parse.quote(query)
            + "&tweet.fields=created_at,entities,public_metrics,author_id&expansions=author_id&user.fields=username,name&max_results=20"
        )
        try:
            payload = json.loads(fetch(url, headers={"Authorization": f"Bearer {token}"}))
            users = {u["id"]: u for u in payload.get("includes", {}).get("users", [])}
            for tweet in payload.get("data", []):
                author = users.get(tweet.get("author_id"), {})
                username = author.get("username", "AI")
                display_name = author.get("name", username)
                text = re.sub(r"\s+", " ", tweet.get("text", "")).strip()
                created_at = tweet.get("created_at", "")
                tweet_id = tweet.get("id", "")
                metrics = tweet.get("public_metrics") or {}
                likes = int(metrics.get("like_count", 0))

                found_official_link = False
                for link in tweet.get("entities", {}).get("urls", []):
                    expanded = link.get("expanded_url", "")
                    if is_official(expanded) and not is_official_x_url(expanded):
                        links.add(expanded)
                        found_official_link = True

                # Publish direct high-signal official tweets even without an external blog link
                if not found_official_link and len(text) >= 90 and likes >= 100 and tweet_id and created_at:
                    clean_text = re.sub(r"https://t\.co/\S+", "", text).strip()
                    first_sentence = re.split(r"(?<=[.!?])\s+", clean_text, maxsplit=1)[0]
                    title = f"{display_name} (@{username}): {first_sentence[:110]}"
                    items.append({
                        "title": title,
                        "summary": clean_text[:1200],
                        "url": f"https://x.com/{username}/status/{tweet_id}",
                        "published": created_at,
                        "source_name": f"X (@{username})",
                        "default_category": "LLMs & Foundation Models" if username.lower() in ("anthropicai", "claudeai", "openai", "openaidevs", "googledeepmind", "deepseek_ai", "mistralai", "xai") else "AI Research",
                        "score": min(58, 45 + likes // 500),
                        "is_primary_source": True,
                        "skip_live_check": True,
                    })
        except Exception as exc:
            print(f"X API discovery unavailable: {exc}")

    return items, links


def discover_hackernews_links() -> list[dict]:
    """
    Discover high-signal breaking AI stories on Hacker News (Algolia API)
    linking to official labs, Hugging Face model releases, or official X announcements.
    """
    discovered: list[dict] = []
    after = int(time.time()) - 7 * 86400
    url = (
        "https://hn.algolia.com/api/v1/search_by_date?"
        f"tags=story&numericFilters=created_at_i>{after},points>40&hitsPerPage=40"
    )
    try:
        hits = json.loads(fetch(url)).get("hits", [])
        for hit in hits:
            target_url = (hit.get("url") or "").strip()
            title = (hit.get("title") or "").strip()
            created_at = hit.get("created_at") or ""
            points = int(hit.get("points") or 0)
            if not target_url or not title or not is_official(target_url):
                continue
            if is_official_x_url(target_url):
                parts = [p for p in urllib.parse.urlparse(target_url).path.split("/") if p]
                handle = parts[0]
                discovered.append({
                    "title": title,
                    "summary": f"Trending announcement from @{handle} discussed on Hacker News ({points} points).",
                    "url": target_url,
                    "published": created_at,
                    "source_name": f"X (@{handle})",
                    "default_category": "LLMs & Foundation Models",
                    "score": min(56, 42 + points // 40),
                    "is_primary_source": True,
                    "skip_live_check": True,
                })
            else:
                discovered.append({
                    "url": target_url,
                    "fallback_title": title,
                    "fallback_published": created_at,
                    "score": min(56, 44 + points // 50),
                    "needs_fetch": True,
                })
    except Exception as exc:
        print(f"Hacker News discovery unavailable: {exc}")
    return discovered


def discover_hf_paper_links() -> set[str]:
    links: set[str] = set()
    try:
        papers = json.loads(fetch("https://huggingface.co/api/daily_papers"))
        for entry in papers[:15]:
            identifier = entry.get("paper", {}).get("id", "")
            if re.fullmatch(r"\d{4}\.\d{4,5}(v\d+)?", identifier):
                links.add(f"https://arxiv.org/abs/{identifier}")
    except Exception as exc:
        print(f"Hugging Face discovery unavailable: {exc}")
    return links


def discover_primary_candidates() -> list[dict]:
    """Aggregate candidates from Reddit, X/Twitter, Hacker News, and Hugging Face Daily Papers."""
    direct_items: list[dict] = []
    fetch_jobs: dict[str, dict] = {}

    reddit_items, reddit_links = discover_reddit_candidates()
    direct_items.extend(reddit_items)
    for url in reddit_links:
        fetch_jobs.setdefault(url, {"url": url, "score": 48})

    x_items, x_links = discover_x_candidates()
    direct_items.extend(x_items)
    for url in x_links:
        fetch_jobs.setdefault(url, {"url": url, "score": 54})

    for hn_entry in discover_hackernews_links():
        if hn_entry.get("needs_fetch"):
            url = hn_entry["url"]
            if url not in fetch_jobs or hn_entry["score"] > fetch_jobs[url]["score"]:
                fetch_jobs[url] = hn_entry
        else:
            direct_items.append(hn_entry)

    for url in discover_hf_paper_links():
        fetch_jobs.setdefault(url, {"url": url, "score": 45})

    urls_to_fetch = list(fetch_jobs.values())[:30]
    if urls_to_fetch:
        with ThreadPoolExecutor(max_workers=8) as pool:
            futures = [
                pool.submit(
                    primary_item,
                    job["url"],
                    job.get("fallback_title", ""),
                    job.get("fallback_published", ""),
                    "",
                    job.get("score", 45),
                )
                for job in urls_to_fetch
            ]
            for future in as_completed(futures):
                try:
                    item = future.result()
                    if item:
                        direct_items.append(item)
                except Exception:
                    continue

    return direct_items
