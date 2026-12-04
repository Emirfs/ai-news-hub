import json
import unittest
from datetime import datetime, timedelta, timezone
from io import StringIO
from unittest.mock import patch

from pipeline.generator import create_slug, format_markdown_file, generate_article_from_item, infer_tags
from pipeline.ingest import FEEDS, _AnthropicNewsParser, clean_url, is_similar_title, parse_publication_date, source_excerpt
from pipeline.news_mcp import dispatch
from pipeline.repos import compute_star_delta
from pipeline.social_discovery import Metadata, is_official, parse_page_metadata
from pipeline.weekly_digest import extract_frontmatter


class TestIngestHelpers(unittest.TestCase):
    def test_clean_url_strips_tracking_params(self):
        raw = "https://OpenAI.com/news/test-post/?utm_source=rss&ref=hn&id=42#top"
        self.assertEqual(clean_url(raw), "https://openai.com/news/test-post?id=42")

    def test_source_excerpt_strips_arxiv_prefix_and_truncates_cleanly(self):
        raw = "arXiv:2611.12345v1 Announce Type: new Abstract: First sentence here. Second sentence follows."
        self.assertEqual(source_excerpt(raw), "First sentence here. Second sentence follows.")

    def test_is_similar_title_detects_near_duplicates(self):
        a = "NVIDIA Announces Rubin HPC GPU for Scientific Agents"
        b = "NVIDIA Announces Rubin HPC GPU for Scientific Agents!"
        c = "Anthropic Releases Safety Research on Constitutional Classifiers"
        self.assertTrue(is_similar_title(a, b))
        self.assertFalse(is_similar_title(a, c))

    def test_parse_publication_date_formats(self):
        dt_iso = parse_publication_date("2026-11-18T12:00:00Z")
        dt_text = parse_publication_date("Nov 18, 2026")
        dt_rfc = parse_publication_date("Wed, 18 Nov 2026 09:00:00 GMT")
        self.assertIsNotNone(dt_iso)
        self.assertIsNotNone(dt_text)
        self.assertIsNotNone(dt_rfc)
        self.assertEqual(dt_iso.year, 2026)
        self.assertEqual(dt_text.month, 11)
        self.assertEqual(dt_rfc.day, 18)

    def test_anthropic_html_parser(self):
        html = """
        <a href="/news/claude-update">
          <time datetime="2026-11-15">Nov 15, 2026</time>
          <h3>Claude Update</h3>
          <p>Official release summary for developers.</p>
        </a>
        """
        parser = _AnthropicNewsParser()
        parser.feed(html)
        self.assertEqual(len(parser.items), 1)
        self.assertEqual(parser.items[0]["url"], "https://www.anthropic.com/news/claude-update")
        self.assertEqual(parser.items[0]["title"], "Claude Update")


class TestSocialDiscovery(unittest.TestCase):
    def test_is_official_host_and_path_rules(self):
        self.assertTrue(is_official("https://www.anthropic.com/news/post"))
        self.assertTrue(is_official("https://claude.com/resources/articles/personal-finance"))
        self.assertTrue(is_official("https://x.com/AnthropicAI/status/1234567890"))
        self.assertFalse(is_official("https://x.com/randomuser123/status/1234567890"))
        self.assertTrue(is_official("https://www.reddit.com/r/ClaudeAI/comments/abc123/test_post/"))
        self.assertFalse(is_official("https://www.reddit.com/r/funny/comments/abc123/meme/"))
        self.assertTrue(is_official("https://huggingface.co/blog/new-model"))
        self.assertTrue(is_official("https://huggingface.co/Qwen/Qwen4-35B-A3B"))
        self.assertFalse(is_official("https://huggingface.co/models/random"))
        self.assertTrue(is_official("https://arxiv.org/abs/2611.01234"))
        self.assertFalse(is_official("https://arxiv.org/pdf/2611.01234"))
        self.assertTrue(is_official("https://deepmind.google/blog/post"))
        self.assertTrue(is_official("https://research.google/blog/new-paper"))
        self.assertTrue(is_official("https://machinelearning.apple.com/research/test"))
        self.assertTrue(is_official("https://qwenlm.github.io/blog/qwen3/"))
        self.assertTrue(is_official("https://ollama.com/blog/new-models"))
        self.assertTrue(is_official("https://aws.amazon.com/blogs/machine-learning/bedrock-update/"))
        self.assertFalse(is_official("https://aws.amazon.com/pricing/"))
        self.assertTrue(is_official("https://bair.berkeley.edu/blog/2026/01/01/test/"))
        self.assertTrue(is_official("https://pytorch.org/blog/pytorch-release/"))
        self.assertFalse(is_official("http://openai.com/news/insecure"))
        self.assertFalse(is_official("https://example.com/blog/ai"))

    def test_all_configured_feeds_use_official_hosts(self):
        self.assertGreaterEqual(len(FEEDS), 20)
        for feed in FEEDS:
            self.assertTrue(feed["url"].startswith("https://"), feed["name"])
            if "arxiv.org" not in feed["url"]:
                self.assertTrue(is_official(feed["url"]), f"Feed URL not allowlisted: {feed['name']} -> {feed['url']}")

    def test_parse_page_metadata_reads_jsonld_date(self):
        html = """
        <html><head>
          <meta property="og:title" content="Anthropic Engineering Post" />
          <meta property="og:description" content="How Anthropic builds reliable tool-use agents in production systems." />
        </head><body>
          <script type="application/ld+json">{"datePublished":"2026-12-02T00:00:00.000Z"}</script>
        </body></html>
        """
        title, excerpt, published = parse_page_metadata(html)
        self.assertEqual(title, "Anthropic Engineering Post")
        self.assertIn("tool-use agents", excerpt)
        self.assertEqual(published, "2026-12-02T00:00:00.000Z")

    def test_metadata_best_excerpt_falls_back_to_paragraphs(self):
        html = """
        <html><head>
          <meta property="og:title" content="Rubin GPU Launch" />
          <meta property="og:description" content="NVIDIA Rubin" />
          <meta property="article:published_time" content="2026-11-16T00:00:00Z" />
        </head><body>
          <p>NVIDIA introduced the Rubin HPC architecture to accelerate scientific simulation and agentic workloads across supercomputing centers.</p>
        </body></html>
        """
        parser = Metadata()
        parser.feed(html)
        self.assertIn("Rubin HPC architecture", parser.best_excerpt())


class TestGeneratorAndFrontmatter(unittest.TestCase):
    def test_generate_and_roundtrip_frontmatter(self):
        item = {
            "title": "DeepMind Introduces Reasoning Agents for Science",
            "summary": (
                "Google DeepMind published a new paper on multi-step reasoning agents for scientific discovery. "
                "The framework evaluates open-source benchmarks across chemistry and biology tasks."
            ),
            "source_name": "Google DeepMind",
            "url": "https://deepmind.google/blog/reasoning-agents",
            "default_category": "AI Research",
            "is_primary_source": True,
        }
        article = generate_article_from_item(item)
        self.assertEqual(create_slug(article["title"]), "deepmind-introduces-reasoning-agents-for-science")
        self.assertIn("Agents", article["tags"])
        self.assertGreaterEqual(len(article["keyTakeaways"]), 1)

        md = format_markdown_file(article, item["url"], item["source_name"], "2026-11-18")
        meta, body = extract_frontmatter(md)
        self.assertEqual(meta["title"], item["title"])
        self.assertTrue(meta["sourcePolicy"])
        self.assertEqual(meta["tags"], article["tags"])
        self.assertEqual(meta["keyTakeaways"], article["keyTakeaways"])
        self.assertIn("Google DeepMind", body)

    def test_generate_rejects_non_primary_source(self):
        with self.assertRaises(ValueError):
            generate_article_from_item({
                "title": "Unverified rumor",
                "summary": "Some unconfirmed text.",
                "source_name": "Blog",
                "url": "https://example.com/post",
                "default_category": "AI Research",
                "is_primary_source": False,
            })

    def test_infer_tags_fallback(self):
        tags = infer_tags("Generic Update", "General engineering notes.", "Industry & Startups")
        self.assertEqual(tags, ["Industry"])


class TestRepoVelocity(unittest.TestCase):
    def test_star_delta_and_7_day_rotation(self):
        snapshots = {}
        day1 = datetime(2026, 11, 1, tzinfo=timezone.utc)
        self.assertEqual(compute_star_delta("org/repo", 100, snapshots, day1), 0)

        day4 = day1 + timedelta(days=3)
        self.assertEqual(compute_star_delta("org/repo", 145, snapshots, day4), 45)
        self.assertEqual(snapshots["org/repo"]["stars"], 100)

        day9 = day1 + timedelta(days=8)
        self.assertEqual(compute_star_delta("org/repo", 210, snapshots, day9), 110)
        self.assertEqual(snapshots["org/repo"]["stars"], 210)


class TestNewsMCP(unittest.TestCase):
    def test_mcp_initialize_and_tools_list(self):
        buf = StringIO()
        with patch("sys.stdout", buf):
            dispatch({"jsonrpc": "2.0", "id": 1, "method": "initialize"})
            dispatch({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        lines = [json.loads(line) for line in buf.getvalue().strip().splitlines()]
        self.assertEqual(lines[0]["result"]["serverInfo"]["name"], "neural-pulse-news")
        tool_names = {t["name"] for t in lines[1]["result"]["tools"]}
        self.assertEqual(tool_names, {"latest_news", "get_weekly_digests", "get_trending_repos"})


if __name__ == "__main__":
    unittest.main()
