"""
Translates article frontmatter metadata (title, description, keyTakeaways) using Gemini API.
Never injects fabricated or generic boilerplate paragraphs.
Requires GEMINI_API_KEY in the environment.
"""

import json
import os
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pipeline.weekly_digest import extract_frontmatter

NEWS_DIR = Path(__file__).resolve().parent.parent / "src" / "content" / "news"
TARGET_LANGS = ["tr", "es", "de", "it", "zh"]


def translate_metadata_gemini(title: str, description: str, takeaways: list[str], key: str, model: str) -> dict | None:
    prompt = (
        "Translate the following AI news title, description, and keyTakeaways faithfully into "
        f"{', '.join(TARGET_LANGS)}. Preserve all technical terms, model names, and numbers accurately. "
        "Do not add any new facts. Return ONLY valid JSON mapping each language code to "
        '{"title": "...", "description": "...", "keyTakeaways": ["..."]}.\n\n'
        f"Source JSON:\n{json.dumps({'title': title, 'description': description, 'keyTakeaways': takeaways}, ensure_ascii=False)}"
    )
    payload = json.dumps({
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0, "maxOutputTokens": 1200, "responseMimeType": "application/json"},
    }).encode("utf-8")

    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}",
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        result = json.loads(resp.read().decode("utf-8"))
    raw = result["candidates"][0]["content"]["parts"][0]["text"].strip()
    raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw, flags=re.DOTALL).strip()
    parsed = json.loads(raw)
    return parsed if isinstance(parsed, dict) else None


def apply_translations(limit: int = 10):
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        print("GEMINI_API_KEY is required for faithful article translation.")
        return

    model = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
    updated = 0

    for md in sorted(NEWS_DIR.glob("*.md"), reverse=True):
        if updated >= limit:
            break
        try:
            content = md.read_text(encoding="utf-8")
            if re.search(r"^translations:", content, re.MULTILINE):
                continue
            meta, _ = extract_frontmatter(content)
            if not meta.get("sourcePolicy") or not meta.get("title"):
                continue

            translated = translate_metadata_gemini(
                title=meta["title"],
                description=meta.get("description", ""),
                takeaways=meta.get("keyTakeaways", []),
                key=api_key,
                model=model,
            )
            if not translated:
                continue

            clean_trans = {}
            for lang in TARGET_LANGS:
                entry = translated.get(lang)
                if isinstance(entry, dict) and entry.get("title") and entry.get("description"):
                    clean_trans[lang] = {
                        "title": str(entry["title"]).strip(),
                        "description": str(entry["description"]).strip(),
                        "keyTakeaways": [str(x).strip() for x in (entry.get("keyTakeaways") or []) if isinstance(x, str)][:3],
                    }

            if not clean_trans:
                continue

            trans_line = f"translations: {json.dumps(clean_trans, ensure_ascii=False)}"
            new_content = re.sub(r"\n---\n", f"\n{trans_line}\n---\n", content, count=1)
            md.write_text(new_content, encoding="utf-8")
            updated += 1
            print(f"✓ Translated metadata in: {md.name}")
        except Exception as exc:
            print(f"Error translating {md.name}: {exc}")

    print(f"\n✓ Finished translating {updated} articles.")


if __name__ == "__main__":
    apply_translations()
