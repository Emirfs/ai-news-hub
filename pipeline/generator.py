"""Source-attributed news excerpts, structured takeaways, tags, and translations for Neural Pulse."""

import json
import re
import urllib.request
from html import escape

ALLOWED_CATEGORIES = [
    "LLMs & Foundation Models",
    "AI Research",
    "Robotics & Hardware",
    "Open Source AI",
    "Industry & Startups",
]

KEYWORD_TAGS = [
    (r"\b(agent|agents|agentic)\b", "Agents"),
    (r"\b(reasoning|chain-of-thought|cot)\b", "Reasoning"),
    (r"\b(benchmark|eval|mlperf)\b", "Benchmarks"),
    (r"\b(open[- ]source|open weights|weights|hugging face)\b", "Open Source"),
    (r"\b(nvidia|gpu|cuda|blackwell|rubin|chip|silicon)\b", "Hardware"),
    (r"\b(robot|robotics|embodied|humanoid)\b", "Robotics"),
    (r"\b(claude|anthropic)\b", "Anthropic"),
    (r"\b(openai|chatgpt|gpt-\d)\b", "OpenAI"),
    (r"\b(gemini|deepmind|google research)\b", "Google DeepMind"),
    (r"\b(deepseek)\b", "DeepSeek"),
    (r"\b(qwen)\b", "Qwen"),
    (r"\b(ollama|local llm|on-device)\b", "Local AI"),
    (r"\b(pytorch|torch)\b", "PyTorch"),
    (r"\b(apple|mlx)\b", "Apple ML"),
    (r"\b(aws|bedrock|sagemaker)\b", "AWS"),
    (r"\b(github|copilot)\b", "Developer Tools"),
    (r"\b(cloudflare|workers ai)\b", "Edge AI"),
    (r"\b(meta|llama)\b", "Meta AI"),
    (r"\b(microsoft)\b", "Microsoft"),
    (r"\b(safety|alignment|security|vulnerability)\b", "AI Safety"),
    (r"\b(multimodal|vision|video|audio|voice)\b", "Multimodal"),
    (r"\b(compiler|inference|quantization|kv cache|latency)\b", "Systems"),
    (r"\b(science|biology|protein|climate|medical|health)\b", "AI for Science"),
]


def create_slug(title: str, max_words: int = 6) -> str:
    """Generate a clean URL slug from a headline."""
    words = re.sub(r"[^\w\s-]", "", title.lower()).split()[:max_words]
    return "-".join(words) or "ai-dispatch"


def infer_tags(title: str, excerpt: str, category: str) -> list[str]:
    """Deterministically derive concise topic tags from title and excerpt."""
    text = f"{title} {excerpt}"
    tags: list[str] = []
    for pattern, label in KEYWORD_TAGS:
        if re.search(pattern, text, re.IGNORECASE) and label not in tags:
            tags.append(label)
        if len(tags) >= 5:
            break
    if not tags:
        tags.append(category.split("&")[0].strip())
    return tags


def extract_fallback_takeaways(excerpt: str) -> list[str]:
    """Extract up to 3 clean factual sentences directly from the source excerpt."""
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", excerpt) if len(s.strip()) >= 35]
    return sentences[:3]


def _call_gemini_structured(title: str, source_excerpt: str, key: str, model: str) -> dict | None:
    """Request a strictly grounded JSON summary, takeaways, tags, and Turkish translation from Gemini."""
    prompt = (
        "You are an editor for a source-attributed AI news wire. "
        "Using ONLY facts explicitly stated in the Headline and Excerpt below, return a valid JSON object "
        "with no markdown fences and this exact schema:\n"
        '{"summary": "2-3 concise factual sentences strictly grounded in the excerpt", '
        '"keyTakeaways": ["bullet 1", "bullet 2"], '
        '"tags": ["Tag1", "Tag2", "Tag3"], '
        '"tr": {"title": "Accurate Turkish headline", "description": "1-2 sentence Turkish summary", "keyTakeaways": ["Turkish bullet 1", "Turkish bullet 2"]}}\n'
        "Rules: Never invent benchmarks, numbers, release dates, or external context. "
        "Keep tags to 2-5 short English labels (1-2 words each).\n\n"
        f"Headline: {title}\nExcerpt: {source_excerpt}"
    )
    payload = json.dumps({
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0,
            "maxOutputTokens": 650,
            "responseMimeType": "application/json",
        },
    }).encode("utf-8")

    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}",
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=20) as response:
        result = json.loads(response.read().decode("utf-8"))
    raw_text = result["candidates"][0]["content"]["parts"][0]["text"].strip()
    raw_text = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw_text, flags=re.DOTALL).strip()
    parsed = json.loads(raw_text)
    return parsed if isinstance(parsed, dict) else None


def generate_article_from_item(item: dict) -> dict:
    """Generate a concise source-attributed article; never add unsupported facts."""
    title = item["title"].strip()
    source_excerpt = item.get("summary", "").strip()
    if not title or not source_excerpt:
        raise ValueError("A source headline and excerpt are required")
    if item.get("is_primary_source") is not True:
        raise ValueError("Only official primary-source items can be published")
    category = item.get("default_category", "AI Research")
    if category not in ALLOWED_CATEGORIES:
        raise ValueError("Unconfirmed stories cannot be published automatically")

    excerpt = source_excerpt
    key_takeaways = extract_fallback_takeaways(source_excerpt)
    tags = infer_tags(title, source_excerpt, category)
    translations: dict = {}

    key = item.get("key", "")
    if key and len(source_excerpt) >= 80:
        try:
            structured = _call_gemini_structured(
                title=title,
                source_excerpt=source_excerpt,
                key=key,
                model=item.get("model", "gemini-2.5-flash"),
            )
            if structured:
                cand_summary = str(structured.get("summary", "")).strip()
                if 40 <= len(cand_summary) <= 900:
                    excerpt = cand_summary
                cand_takeaways = [
                    str(x).strip()
                    for x in (structured.get("keyTakeaways") or [])
                    if isinstance(x, str) and len(x.strip()) >= 15
                ][:3]
                if cand_takeaways:
                    key_takeaways = cand_takeaways
                cand_tags = [
                    str(x).strip()
                    for x in (structured.get("tags") or [])
                    if isinstance(x, str) and 2 <= len(x.strip()) <= 28
                ][:5]
                if cand_tags:
                    tags = cand_tags
                tr_data = structured.get("tr")
                if isinstance(tr_data, dict) and tr_data.get("title") and tr_data.get("description"):
                    translations["tr"] = {
                        "title": str(tr_data["title"]).strip(),
                        "description": str(tr_data["description"]).strip(),
                        "keyTakeaways": [
                            str(x).strip()
                            for x in (tr_data.get("keyTakeaways") or [])
                            if isinstance(x, str) and x.strip()
                        ][:3],
                    }
        except Exception as exc:
            print(f"Summary generation unavailable; retaining source excerpt ({exc}).")

    description = re.split(r"(?<=[.!?])\s+", excerpt, maxsplit=1)[0]
    if len(description) > 300:
        description = description[:299].rsplit(" ", 1)[0] + "…"

    source = item["source_name"]
    return {
        "title": title,
        "description": description,
        "category": category,
        "tags": tags,
        "keyTakeaways": key_takeaways,
        "translations": translations,
        "content_markdown": (
            "### Source-attributed summary\n\n"
            f"This summary uses the published excerpt from {escape(source)}. "
            "It has not been independently fact-checked by Neural Pulse.\n\n"
            f"{escape(excerpt)}\n\n"
            f"[Read the original source]({item['url']}) for the full context."
        ),
    }


def format_markdown_file(article: dict, source_url: str, source_name: str, pub_date: str) -> str:
    """Format article into Astro Markdown with typed frontmatter."""
    escaped_title = json.dumps(article["title"], ensure_ascii=False)
    escaped_desc = json.dumps(article["description"], ensure_ascii=False)
    escaped_category = json.dumps(article["category"], ensure_ascii=False)
    tags_yaml = json.dumps(article.get("tags", []), ensure_ascii=False)
    takeaways = article.get("keyTakeaways", [])
    takeaways_yaml = (
        "keyTakeaways: []"
        if not takeaways
        else "keyTakeaways:\n" + "\n".join(f"  - {json.dumps(point, ensure_ascii=False)}" for point in takeaways)
    )
    translations = article.get("translations") or {}
    translations_block = ""
    if translations:
        translations_block = f"\ntranslations: {json.dumps(translations, ensure_ascii=False)}"

    return f"""---
title: {escaped_title}
description: {escaped_desc}
pubDate: {pub_date}
category: {escaped_category}
tags: {tags_yaml}
author: "Neural Pulse AI"
sourceUrl: {json.dumps(source_url, ensure_ascii=False)}
sourceName: {json.dumps(source_name, ensure_ascii=False)}
isWeeklyDigest: false
sourcePolicy: primary
{takeaways_yaml}{translations_block}
---

{article['content_markdown'].strip()}
"""
