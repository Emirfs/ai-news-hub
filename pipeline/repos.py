"""
Fetches trending and emerging open-source AI repositories from GitHub.
Maintains:
1. src/data/trending_repos.json (Major trending AI projects)
2. src/data/emerging_repos.json (Hidden gems, indie projects with 15-500 stars, recently updated)
3. pipeline/repo_snapshots.json (Baseline star counts for computing 7-day star velocity)
"""

import json
import os
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "src" / "data"
TRENDING_FILE = DATA_DIR / "trending_repos.json"
EMERGING_FILE = DATA_DIR / "emerging_repos.json"
SNAPSHOT_FILE = Path(__file__).resolve().parent / "repo_snapshots.json"


def build_headers() -> dict[str, str]:
    headers = {
        "User-Agent": "NeuralPulseBot/1.0",
        "Accept": "application/vnd.github.v3+json",
    }
    token = os.getenv("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def load_snapshots() -> dict[str, dict]:
    try:
        data = json.loads(SNAPSHOT_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def save_snapshots(snapshots: dict[str, dict]):
    SNAPSHOT_FILE.write_text(
        json.dumps(snapshots, indent=2, ensure_ascii=False, sort_keys=True),
        encoding="utf-8",
    )


def compute_star_delta(
    full_name: str,
    current_stars: int,
    snapshots: dict[str, dict],
    now: datetime,
) -> int:
    """Compute star gain against a rolling 7-day baseline snapshot."""
    entry = snapshots.get(full_name)
    now_iso = now.strftime("%Y-%m-%d")
    if not entry or not isinstance(entry.get("stars"), int):
        snapshots[full_name] = {"stars": current_stars, "baseline_date": now_iso, "last_seen": now_iso}
        return 0

    delta = max(0, current_stars - entry["stars"])
    baseline_str = entry.get("baseline_date", now_iso)
    try:
        baseline_dt = datetime.strptime(baseline_str, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    except ValueError:
        baseline_dt = now

    # Rotate baseline after 7 days so velocity stays current
    if (now - baseline_dt) >= timedelta(days=7):
        snapshots[full_name] = {"stars": current_stars, "baseline_date": now_iso, "last_seen": now_iso}
    else:
        entry["last_seen"] = now_iso
    return delta


def _search_github_repos(queries: list[dict], sort: str, snapshots: dict[str, dict], now: datetime) -> list[dict]:
    headers = build_headers()
    all_repos = []
    seen_names = set()

    for item in queries:
        q = item["query"]
        url = f"https://api.github.com/search/repositories?q={urllib.parse.quote(q)}&sort={sort}&order=desc&per_page=4"
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=12) as resp:
                data = json.loads(resp.read().decode("utf-8"))

            for repo in data.get("items", []):
                full_name = repo["full_name"]
                if full_name in seen_names:
                    continue

                seen_names.add(full_name)
                stars = int(repo.get("stargazers_count", 0))
                desc = repo.get("description") or "Open-source artificial intelligence project."
                all_repos.append({
                    "name": full_name,
                    "url": repo["html_url"],
                    "stars": stars,
                    "stars_delta": compute_star_delta(full_name, stars, snapshots, now),
                    "forks": int(repo.get("forks_count", 0)),
                    "description": desc[:140] + ("..." if len(desc) > 140 else ""),
                    "language": repo.get("language") or "Python",
                    "tag": item["tag"],
                    "pushed_at": (repo.get("pushed_at") or "")[:10],
                })
        except Exception as exc:
            print(f"Error fetching GitHub query '{q}': {exc}")

    return all_repos


def fetch_trending_repos(max_items: int = 8, snapshots: dict[str, dict] | None = None) -> list[dict]:
    """Fetch high-star trending AI repos."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    own_snapshots = snapshots is None
    if snapshots is None:
        snapshots = load_snapshots()
    now = datetime.now(timezone.utc)
    recent_cutoff = (now - timedelta(days=30)).strftime("%Y-%m-%d")

    queries = [
        {"query": f"topic:ai-agents stars:>500 pushed:>{recent_cutoff}", "tag": "Autonomous Agents"},
        {"query": f"topic:llm stars:>1000 pushed:>{recent_cutoff}", "tag": "Foundation Models"},
        {"query": f"mcp server in:name,description stars:>300 pushed:>{recent_cutoff}", "tag": "MCP Ecosystem"},
        {"query": f"coding agent in:name,description stars:>300 pushed:>{recent_cutoff}", "tag": "Developer Tools"},
    ]

    all_repos = _search_github_repos(queries, sort="stars", snapshots=snapshots, now=now)
    if not all_repos:
        print("Warning: No trending repos returned from GitHub; retaining existing file.")
        return []

    all_repos.sort(key=lambda x: (x["stars_delta"], x["stars"]), reverse=True)
    selected = all_repos[:max_items]

    TRENDING_FILE.write_text(json.dumps(selected, indent=2, ensure_ascii=False), encoding="utf-8")
    if own_snapshots:
        save_snapshots(snapshots)

    print(f"✓ Saved {len(selected)} trending AI repositories to {TRENDING_FILE.name}")
    return selected


def fetch_emerging_repos(max_items: int = 8, snapshots: dict[str, dict] | None = None) -> list[dict]:
    """Fetch actively maintained repositories with 15-500 stars pushed in the last 10 days."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    own_snapshots = snapshots is None
    if snapshots is None:
        snapshots = load_snapshots()
    now = datetime.now(timezone.utc)
    cutoff_date = (now - timedelta(days=10)).strftime("%Y-%m-%d")

    queries = [
        {"query": f"ai agent stars:15..500 pushed:>{cutoff_date}", "tag": "Experimental Agent"},
        {"query": f"llm tool stars:20..400 pushed:>{cutoff_date}", "tag": "Indie Tool"},
        {"query": f"robotics model stars:10..350 pushed:>{cutoff_date}", "tag": "Embodied AI"},
        {"query": f"local ai stars:15..450 pushed:>{cutoff_date}", "tag": "Local AI"},
    ]

    all_repos = _search_github_repos(queries, sort="updated", snapshots=snapshots, now=now)
    if not all_repos:
        print("Warning: No emerging repos returned from GitHub; retaining existing file.")
        return []

    all_repos.sort(key=lambda x: (x.get("pushed_at", ""), x["stars_delta"], x["stars"]), reverse=True)
    selected = all_repos[:max_items]

    EMERGING_FILE.write_text(json.dumps(selected, indent=2, ensure_ascii=False), encoding="utf-8")
    if own_snapshots:
        save_snapshots(snapshots)

    print(f"✓ Saved {len(selected)} emerging AI hidden gems to {EMERGING_FILE.name}")
    return selected


def refresh_all_repos():
    snapshots = load_snapshots()
    fetch_trending_repos(max_items=8, snapshots=snapshots)
    fetch_emerging_repos(max_items=8, snapshots=snapshots)
    save_snapshots(snapshots)


if __name__ == "__main__":
    refresh_all_repos()
