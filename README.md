<div align="center">

<a href="https://emirfs.github.io/ai-news-hub/"><img src="public/og-image.svg" alt="Neural Pulse — Autonomous AI Newsroom & MCP Server" width="100%" /></a>

# ⚡ Neural Pulse — Autonomous AI Newsroom & MCP Server

**Zero-cost, source-linked AI newsroom, open-source repo radar, static JSON API, and MCP server — running 100% on GitHub Actions & Astro.**

[![Live Site](https://img.shields.io/badge/Live_Site-Neural_Pulse-b91c1c?style=for-the-badge&logo=astro&logoColor=white)](https://emirfs.github.io/ai-news-hub/)
[![CI](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/ci.yml?branch=main&label=CI&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/ci.yml)
[![Deploy Pages](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/deploy-pages.yml?branch=main&label=Pages&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/deploy-pages.yml)
[![Stories](https://img.shields.io/badge/Indexed_Stories-458-111827?style=for-the-badge)](ARCHIVE.md)
[![Official Feeds](https://img.shields.io/badge/Official_Feeds-26-0f766e?style=for-the-badge)](#architecture)
[![MCP Ready](https://img.shields.io/badge/MCP-Server_Ready-ea580c?style=for-the-badge)](#connect-via-mcp-claude-cursor-windsurf)
[![GitHub Stars](https://img.shields.io/github/stars/Emirfs/ai-news-hub?style=for-the-badge&color=f59e0b)](https://github.com/Emirfs/ai-news-hub/stargazers)

[🌐 Live Web App](https://emirfs.github.io/ai-news-hub/) · [📡 RSS Feed](https://emirfs.github.io/ai-news-hub/rss.xml) · [🔌 JSON API](https://emirfs.github.io/ai-news-hub/api/news.json) · [🤖 MCP Server](#connect-via-mcp-claude-cursor-windsurf) · [🚀 Submit Repo](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) · [📚 Full Archive (458)](ARCHIVE.md)

**Language Guides:** [English](README.en.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [中文](README.zh.md) · [Italiano](README.it.md) · [Deutsch](README.de.md)

</div>

---

## ✨ Why Neural Pulse?

- **26 Official Primary Feeds + Community Discovery** — Monitors Anthropic (`/news`, `/research`, `/engineering`), OpenAI, Google DeepMind & Research, Apple ML, Microsoft Research, Meta AI, AWS ML, NVIDIA, Qwen, Hugging Face, Ollama, Together AI, PyTorch, GitHub, Cloudflare, MIT, Stanford SAIL, Berkeley BAIR, arXiv (`cs.AI`, `cs.LG`, `cs.CL`, `cs.RO`), plus Hacker News, Reddit & X/Twitter.
- **Zero Server Cost (`$0/month`)** — Pure Python stdlib pipeline on GitHub Actions + static Astro site on GitHub Pages.
- **Built-in MCP Server & Static JSON API** — Query latest AI news, weekly digests, and trending GitHub repos directly inside Claude Desktop, Cursor, Windsurf, or any AI agent.
- **Open-Source Radar with 7-Day Star Velocity** — Tracks both major AI repos and indie `<500★` hidden gems with rolling 7-day star gains.
- **Fast Newspaper UX** — Light/Dark mode (system-aware), instant `Ctrl+K` search across articles & repos, category/source/date filters, bookmarks, clickable tag & source archives, and 6-language UI.

> **Transparency note:** Every story links directly to its dated original source. Latest indexed date: `2026-12-17` · Source availability does not constitute independent fact-checking.

---

## 🤖 Connect via MCP (Claude, Cursor, Windsurf)

Use Neural Pulse as a live AI news & open-source repo tool directly in your coding agent (zero third-party Python dependencies):

```json
{
  "mcpServers": {
    "neural-pulse-news": {
      "command": "python",
      "args": ["-m", "pipeline.news_mcp"]
    }
  }
}
```

**Available MCP tools:** `latest_news` (with `query` & `category` filters) · `get_weekly_digests` · `get_trending_repos` (`trending` / `emerging`).

### 🔌 Static JSON & RSS Endpoints

```bash
# Latest AI dispatches (JSON)
curl -s https://emirfs.github.io/ai-news-hub/api/news.json | jq '.articles[:3]'

# Trending & emerging AI repositories (JSON)
curl -s https://emirfs.github.io/ai-news-hub/api/repos.json | jq '.trending[:5]'
```

---

## 🏗️ Architecture

```mermaid
flowchart LR
    A["26 Official Feeds<br/>Anthropic, OpenAI, DeepMind,<br/>Apple, AWS, NVIDIA, arXiv…"] --> C["Deduplicate & Enrich<br/>URL + Fuzzy Title + Page Excerpt"]
    B["Social Discovery<br/>Hacker News, Reddit, X/Twitter,<br/>HF Daily Papers"] --> C
    C --> D["Grounded Summary & Tags<br/>Optional Gemini Flash JSON"]
    D --> E["Markdown Content +<br/>Discord / Telegram Broadcast"]
    E --> F["Astro Static Build<br/>Site + RSS + JSON API + MCP"]
```

---

## 🔥 Trending & Novel Open-Source AI Repositories

| Repository | Stars | 7d Gain | Category | Language | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `★ 215.4k` | `+200` | Foundation Models | `JavaScript` | Makes your AI agent think like the laziest senior dev in the room. The best code is the co... |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | `★ 324.4k` | `+149` | Autonomous Agents | `JavaScript` | The agent harness performance optimization system. Skills, instincts, memory, security, an... |
| [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | `★ 296.7k` | `+128` | Autonomous Agents | `TypeScript` | DeepSeek Harness: Everything is a Plugin. |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `★ 273.9k` | `+114` | Autonomous Agents | `Python` | The agent that grows with you |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | `★ 233.9k` | `+106` | Developer Tools | `Rust` | The open source coding agent. |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | `★ 221.4k` | `+106` | Autonomous Agents | `TypeScript` | Firecrawl is the knowledge infrastructure to make your agents smarter. It connects your ag... |

## 🚀 Emerging AI & Community Launchpad (<500 Stars)

> 💡 **Building an indie AI tool?** [Submit your repository via GitHub Issue](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) to get featured.

| Repository | Stars | Last Commit | Category | Language | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [open-nvr/open-nvr](https://github.com/open-nvr/open-nvr) | `★ 260` | `2026-12-18` | Embodied AI | `Python` | Open vision AI platform for the cameras you already have. Records like an NVR, runs a... |
| [cortexkit/aft](https://github.com/cortexkit/aft) | `★ 355` | `2026-12-18` | Experimental Agent | `Rust` | Give your agent a proper IDE and OS. The sensorimotor cortex for coding agents (OpenC... |
| [llm4s/llm4s](https://github.com/llm4s/llm4s) | `★ 296` | `2026-12-18` | Indie Tool | `Scala` | Scala 3 and JVM toolkit for LLM applications: one client for OpenAI, Anthropic, Gemin... |
| [taskdeskdev/taskdesk](https://github.com/taskdeskdev/taskdesk) | `★ 193` | `2026-12-18` | Indie Tool | `TypeScript` | Background AI agents with your tools, logins and connectors. They work until done and... |
| [benseverndev-oss/goldenmatch](https://github.com/benseverndev-oss/goldenmatch) | `★ 142` | `2026-12-18` | Indie Tool | `Python` | Zero-config entity resolution feeding a durable identity layer: messy records from an... |
| [nitrictech/sugabots](https://github.com/nitrictech/sugabots) | `★ 103` | `2026-12-18` | Experimental Agent | `TypeScript` | A self-hosted workspace where people and AI agents work together |

<details>
<summary>🏅 <strong>Featured on Neural Pulse? Add the badge to your README</strong></summary>

```markdown
[![Featured on Neural Pulse](https://img.shields.io/badge/Featured_on-Neural_Pulse-b91c1c?style=flat-square&logo=lightning)](https://emirfs.github.io/ai-news-hub/#indie-launchpad)
```

</details>

---

## 📰 Latest 20 Source-Linked AI Stories

| Date | Category | Headline (.md Source) | Source excerpt | Live Web View | Original source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-17` | LLMs & Foundation Models | [PerfectTed is making AI everyone’s advantage](src/content/news/2026-12-17-perfectted-is-making-ai-everyones-advantage.md) | PerfectTed utilizes ChatGPT, Codex, and the OpenAI API to unlock creativity and automate workflows. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-17-perfectted-is-making-ai-everyones-advantage/) | [OpenAI News](https://openai.com/business/customer-stories/perfectted) |
| `2026-12-17` | AI Research | [Mistral 5. Nano and Flash](src/content/news/2026-12-18-mistral-5-nano-and-flash.md) | Mistral 5. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-18-mistral-5-nano-and-flash/) | [mistral.ai](https://mistral.ai/news/mistral-5) |
| `2026-12-17` | LLMs & Foundation Models | [Introducing Claude Conjectures](src/content/news/2026-12-18-introducing-claude-conjectures.md) | Anthropic has introduced Claude Conjectures, an open catalog of promising ideas in biology discovered using Claude. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-18-introducing-claude-conjectures/) | [Anthropic](https://www.anthropic.com/conjectures) |
| `2026-12-17` | LLMs & Foundation Models | [Global post-election report](src/content/news/2026-12-17-global-post-election-report.md) | OpenAI has published a global post-election report reviewing how ChatGPT assisted voters in finding reliable inform... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-17-global-post-election-report/) | [OpenAI News](https://openai.com/index/global-post-election-report) |
| `2026-12-17` | LLMs & Foundation Models | [A new fund to help scientists validate AI-generated ideas](src/content/news/2026-12-18-a-new-fund-to-help-scientists.md) | A new research activation fund has been launched to assist global scientists. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-18-a-new-fund-to-help-scientists/) | [Google DeepMind](https://blog.google/company-news/outreach-and-initiatives/google-org/research-activation-fund) |
| `2026-12-16` | LLMs & Foundation Models | [How Deutsche Telekom turns conversation into connection](src/content/news/2026-12-16-how-deutsche-telekom-turns-conversation-into.md) | Discover how Deutsche Telekom uses OpenAI models and Codex to build real-time AI translation into phone calls, brea... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-16-how-deutsche-telekom-turns-conversation-into/) | [OpenAI News](https://openai.com/business/customer-stories/deutsche-telekom-iaw) |
| `2026-12-16` | LLMs & Foundation Models | [Advancing the Model Hardware Standard with Arm](src/content/news/2026-12-16-advancing-the-model-hardware-standard-with.md) | Collaborating with Arm and HHMI Janelia, efforts are underway to expand the range of physical devices AI agents can... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-16-advancing-the-model-hardware-standard-with/) | [Anthropic Newsroom](https://www.anthropic.com/news/model-hardware-standard-arm) |
| `2026-12-15` | LLMs & Foundation Models | [The judgement bubble](src/content/news/2026-12-16-the-judgement-bubble.md) | Hemanth Asirvatham and Elliott Mokski explore the cost of taking advice. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-16-the-judgement-bubble/) | [OpenAI News](https://openai.com/index/the-judgement-bubble) |
| `2026-12-15` | LLMs & Foundation Models | [Policy principles for embedding independent evaluators in frontier AI companies](src/content/news/2026-12-16-policy-principles-for-embedding-independent-evaluators.md) | Seven new policy principles have been proposed for laws that would embed independent evaluators inside frontier AI ... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-16-policy-principles-for-embedding-independent-evaluators/) | [Anthropic Newsroom](https://www.anthropic.com/news/policy-principles-embedded-evaluators) |
| `2026-12-15` | LLMs & Foundation Models | [Lyria 4: Evolving music generation into co-production](src/content/news/2026-12-18-lyria-4-evolving-music-generation-into.md) | Lyria 4 has been introduced as the most advanced music model yet. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-18-lyria-4-evolving-music-generation-into/) | [Google DeepMind](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4) |
| `2026-12-15` | LLMs & Foundation Models | [How Meesho lets AI clear low-risk pull requests](src/content/news/2026-12-17-how-meesho-lets-ai-clear-low-risk.md) | Meesho has developed an AI-powered code review system utilizing GPT-6.1 Sol and the Codex SDK. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-17-how-meesho-lets-ai-clear-low-risk/) | [OpenAI News](https://openai.com/business/customer-stories/meesho-code-review-codex) |
| `2026-12-15` | LLMs & Foundation Models | [How Gemini 4 is helping scientists accelerate their research](src/content/news/2026-12-18-how-gemini-4-is-helping-scientists.md) | Gemini 4 and Google Antigravity are assisting scientists in accelerating their research. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-18-how-gemini-4-is-helping-scientists/) | [Google DeepMind](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-4-accelerating-science) |
| `2026-12-15` | AI Research | [Dynamic Weird Machine Programming](src/content/news/2026-12-16-dynamic-weird-machine-programming.md) | OpenAI used GPT-6 Cyber and dynamic weird machine programming to assess an NGINX HTTP/2 vulnerability. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-16-dynamic-weird-machine-programming/) | [OpenAI News](https://openai.com/index/dynamic-weird-machine-programming) |
| `2026-12-15` | LLMs & Foundation Models | [Disrupting a deceptive recruitment operation](src/content/news/2026-12-16-disrupting-a-deceptive-recruitment-operation.md) | Our report details how Claude was used in an operation to deceptively recruit foreign nationals for Russia’s war ag... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-16-disrupting-a-deceptive-recruitment-operation/) | [Anthropic Newsroom](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia) |
| `2026-12-15` | AI Research | [Anthropic Economic Index report: Undercurrents](src/content/news/2026-12-17-anthropic-economic-index-report-undercurrents.md) | According to the Anthropic Economic Index report, labor productivity is growing faster in US industries with higher... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-17-anthropic-economic-index-report-undercurrents/) | [Anthropic Research](https://www.anthropic.com/research/economic-index-december-2026-report) |
| `2026-12-15` | AI Research | [Anthropic Economic Index data release: December 2026](src/content/news/2026-12-17-anthropic-economic-index-data-release-december.md) | Anthropic is now publishing its Economic Index data on a monthly basis to allow researchers, policymakers, and the ... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-17-anthropic-economic-index-data-release-december/) | [Anthropic Research](https://www.anthropic.com/research/economic-index-data-release-december-2026) |
| `2026-12-15` | LLMs & Foundation Models | [AI use is accelerating. So is the gap between companies.](src/content/news/2026-12-17-ai-use-is-accelerating-so-is.md) | Enterprise AI use more than doubled in 2026 as autonomous agents spread across various industries. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-17-ai-use-is-accelerating-so-is/) | [OpenAI News](https://openai.com/index/enterprise-ai-in-2027) |
| `2026-12-14` | Weekly Digest | 📋 **[Digest]** [Weekly AI Briefing (Week 50): 18 source-linked stories](src/content/news/2026-12-14-weekly-ai-briefing-w50.md) | A categorized digest of 18 AI developments across 2 domains, linked to primary sources. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-14-weekly-ai-briefing-w50/) | Neural Pulse |
| `2026-12-14` | LLMs & Foundation Models | [Preserving human understanding in the age of superintelligence](src/content/news/2026-12-17-preserving-human-understanding-in-the-age.md) | OpenAI outlines how it plans to keep AI research under human direction and why it will not pursue full recursive se... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-17-preserving-human-understanding-in-the-age/) | [OpenAI News](https://openai.com/index/preserving-human-understanding) |
| `2026-12-14` | LLMs & Foundation Models | [OpenAI and NORAD bring more holiday magic to “NORAD Tracks Santa”](src/content/news/2026-12-15-openai-and-norad-bring-more-holiday.md) | OpenAI and NORAD are collaborating to bring new holiday magic to the 'NORAD Tracks Santa' program. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-15-openai-and-norad-bring-more-holiday/) | [OpenAI News](https://openai.com/index/norad-tracks-santa-2026) |

> 📚 Looking for older coverage? Browse all **458** indexed stories in [ARCHIVE.md](ARCHIVE.md) or search interactively on the [live website](https://emirfs.github.io/ai-news-hub/).

<details>
<summary>🇹🇷 <strong>Türkçe — En Son 20 Haber ve Özetler</strong></summary>

> **Ne İşe Yarar:** Neural Pulse 26 resmî kaynaktan yapay zekâ haberlerini otomatik tarar, kaynak bağlantısıyla yayımlar ve MCP + JSON API sunar. Toplam haber: `458` ([Tam Arşiv](ARCHIVE.md)).

| Tarih | Kategori | Haber Başlığı (.md Dosyası) | Özet | Canlı Okuma | Orijinal Kaynak |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-17` | LLMs & Foundation Models | [PerfectTed Yapay Zekayı Herkesin Avantajı Haline Getiriyor](src/content/news/2026-12-17-perfectted-is-making-ai-everyones-advantage.md) | PerfectTed, küresel bir matcha markasını büyütmek için ChatGPT, Codex ve OpenAI API'sini kullanarak yaratıcılığı or... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-17-perfectted-is-making-ai-everyones-advantage/) | [OpenAI News](https://openai.com/business/customer-stories/perfectted) |
| `2026-12-17` | AI Research | [Mistral 5. Nano ve Flash](src/content/news/2026-12-18-mistral-5-nano-and-flash.md) | Şirketler için tasarlanan bu yapay zeka platformu, açık modellerle yapay zeka asistanları, otonom ajanlar ve çok mo... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-18-mistral-5-nano-and-flash/) | [mistral.ai](https://mistral.ai/news/mistral-5) |
| `2026-12-17` | LLMs & Foundation Models | [Claude Conjectures Tanıtıldı](src/content/news/2026-12-18-introducing-claude-conjectures.md) | Claude kullanılarak biyoloji alanında keşfedilen umut vadeden fikirlerden oluşan açık bir katalog ve bilim insanlar... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-18-introducing-claude-conjectures/) | [Anthropic](https://www.anthropic.com/conjectures) |
| `2026-12-17` | LLMs & Foundation Models | [Küresel seçim sonrası raporu](src/content/news/2026-12-17-global-post-election-report.md) | OpenAI, ChatGPT'nin 2026'da seçmenlerin güvenilir bilgi bulmasına nasıl yardımcı olduğunu inceleyen küresel seçim s... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-17-global-post-election-report/) | [OpenAI News](https://openai.com/index/global-post-election-report) |
| `2026-12-17` | LLMs & Foundation Models | [Yapay zeka destekli fikirleri doğrulamak için yeni bir fon](src/content/news/2026-12-18-a-new-fund-to-help-scientists.md) | Küresel bilim insanlarının hayat kurtaran ve dünyayı değiştiren bulguları hızlandırmak için yapay zeka kullanmasına... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-18-a-new-fund-to-help-scientists/) | [Google DeepMind](https://blog.google/company-news/outreach-and-initiatives/google-org/research-activation-fund) |
| `2026-12-16` | LLMs & Foundation Models | [How Deutsche Telekom turns conversation into connection](src/content/news/2026-12-16-how-deutsche-telekom-turns-conversation-into.md) | Discover how Deutsche Telekom uses OpenAI models and Codex to build real-time AI translation into phone calls, brea... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-16-how-deutsche-telekom-turns-conversation-into/) | [OpenAI News](https://openai.com/business/customer-stories/deutsche-telekom-iaw) |
| `2026-12-16` | LLMs & Foundation Models | [Arm ile Model Donanım Standardını İlerletmek](src/content/news/2026-12-16-advancing-the-model-hardware-standard-with.md) | Arm ve HHMI Janelia ile iş birliği yapılarak yapay zeka ajanlarının çalıştırabileceği fiziksel cihaz yelpazesi geni... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-16-advancing-the-model-hardware-standard-with/) | [Anthropic Newsroom](https://www.anthropic.com/news/model-hardware-standard-arm) |
| `2026-12-15` | LLMs & Foundation Models | [Yargı balonu](src/content/news/2026-12-16-the-judgement-bubble.md) | Hemanth Asirvatham ve Elliott Mokski, süper zeki yapay zekaya rağmen tavsiye almanın maliyetinin insan yargısına na... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-16-the-judgement-bubble/) | [OpenAI News](https://openai.com/index/the-judgement-bubble) |
| `2026-12-15` | LLMs & Foundation Models | [Öncü yapay zeka şirketlerine bağımsız değerlendiriciler yerleştirmek için politika ilkeleri](src/content/news/2026-12-16-policy-principles-for-embedding-independent-evaluators.md) | Öncü yapay zeka şirketlerinin içine bağımsız değerlendiriciler yerleştirmeyi amaçlayan yasalara yönelik yedi ilke b... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-16-policy-principles-for-embedding-independent-evaluators/) | [Anthropic Newsroom](https://www.anthropic.com/news/policy-principles-embedded-evaluators) |
| `2026-12-15` | LLMs & Foundation Models | [Lyria 4: Müzik üretimini ortak üretime dönüştürüyor](src/content/news/2026-12-18-lyria-4-evolving-music-generation-into.md) | En gelişmiş müzik modeli olan Lyria 4, derin müzik anlayışı, stüdyo kalitesinde ses ve hedef odaklı düzenleme özell... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-18-lyria-4-evolving-music-generation-into/) | [Google DeepMind](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4) |
| `2026-12-15` | LLMs & Foundation Models | [Meesho Yapay Zekayı Kod İncelemelerinde Nasıl Kullanıyor](src/content/news/2026-12-17-how-meesho-lets-ai-clear-low-risk.md) | Meesho, GPT-6.1 Sol ve Codex SDK ile oluşturduğu kod inceleme sistemi sayesinde kanıtlanmış hataları kontrol ediyor... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-17-how-meesho-lets-ai-clear-low-risk/) | [OpenAI News](https://openai.com/business/customer-stories/meesho-code-review-codex) |
| `2026-12-15` | LLMs & Foundation Models | [Gemini 4 bilim insanlarının araştırmalarını hızlandırmaya nasıl yardımcı oluyor](src/content/news/2026-12-18-how-gemini-4-is-helping-scientists.md) | Gemini 4 ve Google Antigravity, kuantum fiziği, protein biyolojisi ve bilimsel simülasyon alanlarında keşiflerin hı... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-18-how-gemini-4-is-helping-scientists/) | [Google DeepMind](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-4-accelerating-science) |
| `2026-12-15` | AI Research | [Dynamic Weird Machine Programming](src/content/news/2026-12-16-dynamic-weird-machine-programming.md) | OpenAI used GPT-6 Cyber and dynamic weird machine programming to assess an NGINX HTTP/2 vulnerability. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-16-dynamic-weird-machine-programming/) | [OpenAI News](https://openai.com/index/dynamic-weird-machine-programming) |
| `2026-12-15` | LLMs & Foundation Models | [Disrupting a deceptive recruitment operation](src/content/news/2026-12-16-disrupting-a-deceptive-recruitment-operation.md) | Our report details how Claude was used in an operation to deceptively recruit foreign nationals for Russia’s war ag... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-16-disrupting-a-deceptive-recruitment-operation/) | [Anthropic Newsroom](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia) |
| `2026-12-15` | AI Research | [Anthropic Ekonomik Endeksi Raporu: Alt Akıntılar](src/content/news/2026-12-17-anthropic-economic-index-report-undercurrents.md) | Anthropic Ekonomik Endeks raporuna göre, yapay zekaya daha fazla maruz kalan ABD sektörlerinde iş gücü verimliliği ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-17-anthropic-economic-index-report-undercurrents/) | [Anthropic Research](https://www.anthropic.com/research/economic-index-december-2026-report) |
| `2026-12-15` | AI Research | [Anthropic Ekonomik Endeksi veri yayını: Aralık 2026](src/content/news/2026-12-17-anthropic-economic-index-data-release-december.md) | Anthropic, araştırmacıların, politikacıların ve halkın yapay zeka kullanımındaki değişimleri takip edebilmesi için ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-17-anthropic-economic-index-data-release-december/) | [Anthropic Research](https://www.anthropic.com/research/economic-index-data-release-december-2026) |
| `2026-12-15` | LLMs & Foundation Models | [Yapay zeka kullanımı hızlanıyor ve şirketler arası uçurum büyüyor](src/content/news/2026-12-17-ai-use-is-accelerating-so-is.md) | 2026 yılında kurumsal yapay zeka kullanımı iki katından fazla artarken ajanlar sektörlere yayıldı. Bu durum, öncü f... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-17-ai-use-is-accelerating-so-is/) | [OpenAI News](https://openai.com/index/enterprise-ai-in-2027) |
| `2026-12-14` | Weekly Digest | 📋 **[Haftalık Bülten]** [Weekly AI Briefing (Week 50): 18 source-linked stories](src/content/news/2026-12-14-weekly-ai-briefing-w50.md) | A categorized digest of 18 AI developments across 2 domains, linked to primary sources. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-14-weekly-ai-briefing-w50/) | Neural Pulse |
| `2026-12-14` | LLMs & Foundation Models | [Preserving human understanding in the age of superintelligence](src/content/news/2026-12-17-preserving-human-understanding-in-the-age.md) | OpenAI outlines how it plans to keep AI research under human direction and why it will not pursue full recursive se... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-17-preserving-human-understanding-in-the-age/) | [OpenAI News](https://openai.com/index/preserving-human-understanding) |
| `2026-12-14` | LLMs & Foundation Models | [OpenAI ve NORAD 'NORAD Tracks Santa' Projesine Tatil Sihri Getiriyor](src/content/news/2026-12-15-openai-and-norad-bring-more-holiday.md) | OpenAI ve NORAD, Holiday Workshop kapsamında kullanıcılara elf giydirme, oyuncak tasarlama ve klasik bir tatil hika... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-15-openai-and-norad-bring-more-holiday/) | [OpenAI News](https://openai.com/index/norad-tracks-santa-2026) |

</details>

---

## 🛠️ Self-Host / Fork in 2 Minutes

1. Fork this repository and enable **GitHub Pages** (`Source: GitHub Actions`).
2. *(Optional)* Add secrets under **Settings → Secrets and variables → Actions**:
   - `GEMINI_API_KEY` — Grounded JSON summaries, key takeaways, tags & Turkish translations.
   - `X_BEARER_TOKEN` — Live ingestion from 14 official AI X/Twitter accounts.
   - `REDDIT_CLIENT_ID` & `REDDIT_CLIENT_SECRET` — Rate-limit-free Reddit OAuth2 discovery (`r/ClaudeAI`, `r/LocalLLaMA`, `r/OpenAI`, `r/MachineLearning`).
   - `DISCORD_WEBHOOK_URL` / `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHAT_ID` — Auto-broadcast new dispatches and weekly digests.
3. Run locally:

```bash
npm ci && npm run dev
python -m unittest discover -s tests -v
```

---

<div align="center">
<sub>If you find Neural Pulse useful, consider giving the repo a ⭐ — it helps other builders discover the project!</sub>
</div>
