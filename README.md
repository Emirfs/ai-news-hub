<div align="center">

<a href="https://emirfs.github.io/ai-news-hub/"><img src="public/og-image.svg" alt="Neural Pulse — Autonomous AI Newsroom & MCP Server" width="100%" /></a>

# ⚡ Neural Pulse — Autonomous AI Newsroom & MCP Server

**Zero-cost, source-linked AI newsroom, open-source repo radar, static JSON API, and MCP server — running 100% on GitHub Actions & Astro.**

[![Live Site](https://img.shields.io/badge/Live_Site-Neural_Pulse-b91c1c?style=for-the-badge&logo=astro&logoColor=white)](https://emirfs.github.io/ai-news-hub/)
[![CI](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/ci.yml?branch=main&label=CI&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/ci.yml)
[![Deploy Pages](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/deploy-pages.yml?branch=main&label=Pages&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/deploy-pages.yml)
[![Stories](https://img.shields.io/badge/Indexed_Stories-450-111827?style=for-the-badge)](ARCHIVE.md)
[![Official Feeds](https://img.shields.io/badge/Official_Feeds-26-0f766e?style=for-the-badge)](#architecture)
[![MCP Ready](https://img.shields.io/badge/MCP-Server_Ready-ea580c?style=for-the-badge)](#connect-via-mcp-claude-cursor-windsurf)
[![GitHub Stars](https://img.shields.io/github/stars/Emirfs/ai-news-hub?style=for-the-badge&color=f59e0b)](https://github.com/Emirfs/ai-news-hub/stargazers)

[🌐 Live Web App](https://emirfs.github.io/ai-news-hub/) · [📡 RSS Feed](https://emirfs.github.io/ai-news-hub/rss.xml) · [🔌 JSON API](https://emirfs.github.io/ai-news-hub/api/news.json) · [🤖 MCP Server](#connect-via-mcp-claude-cursor-windsurf) · [🚀 Submit Repo](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) · [📚 Full Archive (450)](ARCHIVE.md)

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
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `★ 215.2k` | `+9039` | Foundation Models | `JavaScript` | Makes your AI agent think like the laziest senior dev in the room. The best code is the co... |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | `★ 324.2k` | `+6349` | Autonomous Agents | `JavaScript` | The agent harness performance optimization system. Skills, instincts, memory, security, an... |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `★ 273.8k` | `+4969` | Autonomous Agents | `Python` | The agent that grows with you |
| [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | `★ 296.6k` | `+4849` | Autonomous Agents | `TypeScript` | DeepSeek Harness: Everything is a Plugin. |
| [koala73/worldmonitor](https://github.com/koala73/worldmonitor) | `★ 95.4k` | `+3793` | MCP Ecosystem | `TypeScript` | Open-source real-time global intelligence dashboard, REST API, and MCP server — live geopo... |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | `★ 221.3k` | `+3585` | Autonomous Agents | `TypeScript` | Firecrawl is the knowledge infrastructure to make your agents smarter. It connects your ag... |

## 🚀 Emerging AI & Community Launchpad (<500 Stars)

> 💡 **Building an indie AI tool?** [Submit your repository via GitHub Issue](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) to get featured.

| Repository | Stars | Last Commit | Category | Language | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [benseverndev-oss/goldenmatch](https://github.com/benseverndev-oss/goldenmatch) | `★ 142` | `2026-12-17` | Indie Tool | `Python` | Zero-config entity resolution feeding a durable identity layer: messy records from an... |
| [Puzzaks/PAIOS](https://github.com/Puzzaks/PAIOS) | `★ 176` | `2026-12-17` | Local AI | `Dart` | Run Gemini Nano 100% offline. A powerful, private, & open-source AI interface. |
| [Sami-Uysal/awesome-open-ai-developer-tools](https://github.com/Sami-Uysal/awesome-open-ai-developer-tools) | `★ 94` | `2026-12-17` | Indie Tool | `JavaScript` | A curated guide & directory for open-source AI devtools, local LLMs, autonomous agent... |
| [QWED-AI/qwed-verification](https://github.com/QWED-AI/qwed-verification) | `★ 81` | `2026-12-17` | Indie Tool | `Python` | Open-source AI verification infrastructure for deterministic verification of LLM outp... |
| [jiangjin1999/awesome-multimodal-agentic-coding](https://github.com/jiangjin1999/awesome-multimodal-agentic-coding) | `★ 79` | `2026-12-17` | Embodied AI | `Python` | A curated list of 640+ papers and tools on multimodal coding agents: visual feedback ... |
| [ratneshjha/local-director](https://github.com/ratneshjha/local-director) | `★ 62` | `2026-12-17` | Local AI | `Python` | Turn a story into a storyboard, stills and AI video clips with ComfyUI and a local LL... |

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
| `2026-12-16` | LLMs & Foundation Models | [How Deutsche Telekom turns conversation into connection](src/content/news/2026-12-16-how-deutsche-telekom-turns-conversation-into.md) | Discover how Deutsche Telekom uses OpenAI models and Codex to build real-time AI translation into phone calls, brea... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-16-how-deutsche-telekom-turns-conversation-into/) | [OpenAI News](https://openai.com/business/customer-stories/deutsche-telekom-iaw) |
| `2026-12-16` | LLMs & Foundation Models | [Advancing the Model Hardware Standard with Arm](src/content/news/2026-12-16-advancing-the-model-hardware-standard-with.md) | Collaborating with Arm and HHMI Janelia, efforts are underway to expand the range of physical devices AI agents can... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-16-advancing-the-model-hardware-standard-with/) | [Anthropic Newsroom](https://www.anthropic.com/news/model-hardware-standard-arm) |
| `2026-12-15` | LLMs & Foundation Models | [The judgement bubble](src/content/news/2026-12-16-the-judgement-bubble.md) | Hemanth Asirvatham and Elliott Mokski explore the cost of taking advice. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-16-the-judgement-bubble/) | [OpenAI News](https://openai.com/index/the-judgement-bubble) |
| `2026-12-15` | LLMs & Foundation Models | [Policy principles for embedding independent evaluators in frontier AI companies](src/content/news/2026-12-16-policy-principles-for-embedding-independent-evaluators.md) | Seven new policy principles have been proposed for laws that would embed independent evaluators inside frontier AI ... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-16-policy-principles-for-embedding-independent-evaluators/) | [Anthropic Newsroom](https://www.anthropic.com/news/policy-principles-embedded-evaluators) |
| `2026-12-15` | LLMs & Foundation Models | [How Meesho lets AI clear low-risk pull requests](src/content/news/2026-12-17-how-meesho-lets-ai-clear-low-risk.md) | Meesho has developed an AI-powered code review system utilizing GPT-6.1 Sol and the Codex SDK. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-17-how-meesho-lets-ai-clear-low-risk/) | [OpenAI News](https://openai.com/business/customer-stories/meesho-code-review-codex) |
| `2026-12-15` | AI Research | [Dynamic Weird Machine Programming](src/content/news/2026-12-16-dynamic-weird-machine-programming.md) | OpenAI used GPT-6 Cyber and dynamic weird machine programming to assess an NGINX HTTP/2 vulnerability. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-16-dynamic-weird-machine-programming/) | [OpenAI News](https://openai.com/index/dynamic-weird-machine-programming) |
| `2026-12-15` | LLMs & Foundation Models | [Disrupting a deceptive recruitment operation](src/content/news/2026-12-16-disrupting-a-deceptive-recruitment-operation.md) | Our report details how Claude was used in an operation to deceptively recruit foreign nationals for Russia’s war ag... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-16-disrupting-a-deceptive-recruitment-operation/) | [Anthropic Newsroom](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia) |
| `2026-12-15` | AI Research | [Anthropic Economic Index report: Undercurrents](src/content/news/2026-12-17-anthropic-economic-index-report-undercurrents.md) | According to the Anthropic Economic Index report, labor productivity is growing faster in US industries with higher... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-17-anthropic-economic-index-report-undercurrents/) | [Anthropic Research](https://www.anthropic.com/research/economic-index-december-2026-report) |
| `2026-12-15` | AI Research | [Anthropic Economic Index data release: December 2026](src/content/news/2026-12-17-anthropic-economic-index-data-release-december.md) | Anthropic is now publishing its Economic Index data on a monthly basis to allow researchers, policymakers, and the ... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-17-anthropic-economic-index-data-release-december/) | [Anthropic Research](https://www.anthropic.com/research/economic-index-data-release-december-2026) |
| `2026-12-15` | LLMs & Foundation Models | [AI use is accelerating. So is the gap between companies.](src/content/news/2026-12-17-ai-use-is-accelerating-so-is.md) | Enterprise AI use more than doubled in 2026 as autonomous agents spread across various industries. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-17-ai-use-is-accelerating-so-is/) | [OpenAI News](https://openai.com/index/enterprise-ai-in-2027) |
| `2026-12-14` | Weekly Digest | 📋 **[Digest]** [Weekly AI Briefing (Week 50): 18 source-linked stories](src/content/news/2026-12-14-weekly-ai-briefing-w50.md) | A categorized digest of 18 AI developments across 2 domains, linked to primary sources. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-14-weekly-ai-briefing-w50/) | Neural Pulse |
| `2026-12-14` | LLMs & Foundation Models | [OpenAI and NORAD bring more holiday magic to “NORAD Tracks Santa”](src/content/news/2026-12-15-openai-and-norad-bring-more-holiday.md) | OpenAI and NORAD are collaborating to bring new holiday magic to the 'NORAD Tracks Santa' program. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-15-openai-and-norad-bring-more-holiday/) | [OpenAI News](https://openai.com/index/norad-tracks-santa-2026) |
| `2026-12-14` | LLMs & Foundation Models | [Meet Skydive](src/content/news/2026-12-15-meet-skydive.md) | Skydive allows ChatGPT to view and operate a Mac in real time. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-15-meet-skydive/) | [OpenAI News](https://openai.com/index/meet-skydive) |
| `2026-12-14` | LLMs & Foundation Models | [Is insurance the answer?](src/content/news/2026-12-17-is-insurance-the-answer.md) | Dean Ball examines the potential use of independent assessments by insurers to price the risk of losing control ove... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-17-is-insurance-the-answer/) | [OpenAI News](https://openai.com/index/is-insurance-the-answer) |
| `2026-12-11` | LLMs & Foundation Models | [How Mozilla used GPT-6 Cyber to find 146 Firefox bugs](src/content/news/2026-12-11-how-mozilla-used-gpt-6-cyber-to.md) | Mozilla utilized GPT-6 Cyber to discover 146 Firefox bugs during approximately three weeks of testing. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-11-how-mozilla-used-gpt-6-cyber-to/) | [OpenAI News](https://openai.com/business/customer-stories/mozilla-firefox-security) |
| `2026-12-10` | LLMs & Foundation Models | [Updating the alignment and AI R&D risk assessments from our August Risk Report](src/content/news/2026-12-11-updating-the-alignment-and-ai-rd.md) | The organization published two updates to its August 2026 Risk Report. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-11-updating-the-alignment-and-ai-rd/) | [Anthropic Newsroom](https://www.anthropic.com/news/risk-report-updates) |
| `2026-12-10` | AI Research | [Understanding the acceleration in AI capabilities](src/content/news/2026-12-13-understanding-the-acceleration-in-ai-capabilities.md) | This article explores the circumstances that could cause the acceleration of artificial intelligence progress to co... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-13-understanding-the-acceleration-in-ai-capabilities/) | [Anthropic Research](https://www.anthropic.com/research/acceleration-in-ai-capabilities) |
| `2026-12-10` | LLMs & Foundation Models | [These organizations are applying AI to climate and nature solutions](src/content/news/2026-12-13-these-organizations-are-applying-ai-to.md) | Sixteen Asia-Pacific teams showcased climate and nature tools at the Google DeepMind Demo Day. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-13-these-organizations-are-applying-ai-to/) | [Google DeepMind](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/ai-planet-accelerator-demo-day-2026) |
| `2026-12-10` | AI Research | [Reconstructing molecular structures with AI](src/content/news/2026-12-12-reconstructing-molecular-structures-with-ai.md) | OpenAI and Ligo Biosciences created CryoAnalysisBench to evaluate artificial intelligence using 100 cryo-EM tasks. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-12-reconstructing-molecular-structures-with-ai/) | [OpenAI News](https://openai.com/index/reconstructing-molecular-structures-with-ai) |

> 📚 Looking for older coverage? Browse all **450** indexed stories in [ARCHIVE.md](ARCHIVE.md) or search interactively on the [live website](https://emirfs.github.io/ai-news-hub/).

<details>
<summary>🇹🇷 <strong>Türkçe — En Son 20 Haber ve Özetler</strong></summary>

> **Ne İşe Yarar:** Neural Pulse 26 resmî kaynaktan yapay zekâ haberlerini otomatik tarar, kaynak bağlantısıyla yayımlar ve MCP + JSON API sunar. Toplam haber: `450` ([Tam Arşiv](ARCHIVE.md)).

| Tarih | Kategori | Haber Başlığı (.md Dosyası) | Özet | Canlı Okuma | Orijinal Kaynak |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-17` | LLMs & Foundation Models | [PerfectTed Yapay Zekayı Herkesin Avantajı Haline Getiriyor](src/content/news/2026-12-17-perfectted-is-making-ai-everyones-advantage.md) | PerfectTed, küresel bir matcha markasını büyütmek için ChatGPT, Codex ve OpenAI API'sini kullanarak yaratıcılığı or... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-17-perfectted-is-making-ai-everyones-advantage/) | [OpenAI News](https://openai.com/business/customer-stories/perfectted) |
| `2026-12-16` | LLMs & Foundation Models | [How Deutsche Telekom turns conversation into connection](src/content/news/2026-12-16-how-deutsche-telekom-turns-conversation-into.md) | Discover how Deutsche Telekom uses OpenAI models and Codex to build real-time AI translation into phone calls, brea... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-16-how-deutsche-telekom-turns-conversation-into/) | [OpenAI News](https://openai.com/business/customer-stories/deutsche-telekom-iaw) |
| `2026-12-16` | LLMs & Foundation Models | [Arm ile Model Donanım Standardını İlerletmek](src/content/news/2026-12-16-advancing-the-model-hardware-standard-with.md) | Arm ve HHMI Janelia ile iş birliği yapılarak yapay zeka ajanlarının çalıştırabileceği fiziksel cihaz yelpazesi geni... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-16-advancing-the-model-hardware-standard-with/) | [Anthropic Newsroom](https://www.anthropic.com/news/model-hardware-standard-arm) |
| `2026-12-15` | LLMs & Foundation Models | [Yargı balonu](src/content/news/2026-12-16-the-judgement-bubble.md) | Hemanth Asirvatham ve Elliott Mokski, süper zeki yapay zekaya rağmen tavsiye almanın maliyetinin insan yargısına na... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-16-the-judgement-bubble/) | [OpenAI News](https://openai.com/index/the-judgement-bubble) |
| `2026-12-15` | LLMs & Foundation Models | [Öncü yapay zeka şirketlerine bağımsız değerlendiriciler yerleştirmek için politika ilkeleri](src/content/news/2026-12-16-policy-principles-for-embedding-independent-evaluators.md) | Öncü yapay zeka şirketlerinin içine bağımsız değerlendiriciler yerleştirmeyi amaçlayan yasalara yönelik yedi ilke b... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-16-policy-principles-for-embedding-independent-evaluators/) | [Anthropic Newsroom](https://www.anthropic.com/news/policy-principles-embedded-evaluators) |
| `2026-12-15` | LLMs & Foundation Models | [Meesho Yapay Zekayı Kod İncelemelerinde Nasıl Kullanıyor](src/content/news/2026-12-17-how-meesho-lets-ai-clear-low-risk.md) | Meesho, GPT-6.1 Sol ve Codex SDK ile oluşturduğu kod inceleme sistemi sayesinde kanıtlanmış hataları kontrol ediyor... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-17-how-meesho-lets-ai-clear-low-risk/) | [OpenAI News](https://openai.com/business/customer-stories/meesho-code-review-codex) |
| `2026-12-15` | AI Research | [Dynamic Weird Machine Programming](src/content/news/2026-12-16-dynamic-weird-machine-programming.md) | OpenAI used GPT-6 Cyber and dynamic weird machine programming to assess an NGINX HTTP/2 vulnerability. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-16-dynamic-weird-machine-programming/) | [OpenAI News](https://openai.com/index/dynamic-weird-machine-programming) |
| `2026-12-15` | LLMs & Foundation Models | [Disrupting a deceptive recruitment operation](src/content/news/2026-12-16-disrupting-a-deceptive-recruitment-operation.md) | Our report details how Claude was used in an operation to deceptively recruit foreign nationals for Russia’s war ag... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-16-disrupting-a-deceptive-recruitment-operation/) | [Anthropic Newsroom](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia) |
| `2026-12-15` | AI Research | [Anthropic Ekonomik Endeksi Raporu: Alt Akıntılar](src/content/news/2026-12-17-anthropic-economic-index-report-undercurrents.md) | Anthropic Ekonomik Endeks raporuna göre, yapay zekaya daha fazla maruz kalan ABD sektörlerinde iş gücü verimliliği ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-17-anthropic-economic-index-report-undercurrents/) | [Anthropic Research](https://www.anthropic.com/research/economic-index-december-2026-report) |
| `2026-12-15` | AI Research | [Anthropic Ekonomik Endeksi veri yayını: Aralık 2026](src/content/news/2026-12-17-anthropic-economic-index-data-release-december.md) | Anthropic, araştırmacıların, politikacıların ve halkın yapay zeka kullanımındaki değişimleri takip edebilmesi için ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-17-anthropic-economic-index-data-release-december/) | [Anthropic Research](https://www.anthropic.com/research/economic-index-data-release-december-2026) |
| `2026-12-15` | LLMs & Foundation Models | [Yapay zeka kullanımı hızlanıyor ve şirketler arası uçurum büyüyor](src/content/news/2026-12-17-ai-use-is-accelerating-so-is.md) | 2026 yılında kurumsal yapay zeka kullanımı iki katından fazla artarken ajanlar sektörlere yayıldı. Bu durum, öncü f... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-17-ai-use-is-accelerating-so-is/) | [OpenAI News](https://openai.com/index/enterprise-ai-in-2027) |
| `2026-12-14` | Weekly Digest | 📋 **[Haftalık Bülten]** [Weekly AI Briefing (Week 50): 18 source-linked stories](src/content/news/2026-12-14-weekly-ai-briefing-w50.md) | A categorized digest of 18 AI developments across 2 domains, linked to primary sources. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-14-weekly-ai-briefing-w50/) | Neural Pulse |
| `2026-12-14` | LLMs & Foundation Models | [OpenAI ve NORAD 'NORAD Tracks Santa' Projesine Tatil Sihri Getiriyor](src/content/news/2026-12-15-openai-and-norad-bring-more-holiday.md) | OpenAI ve NORAD, Holiday Workshop kapsamında kullanıcılara elf giydirme, oyuncak tasarlama ve klasik bir tatil hika... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-15-openai-and-norad-bring-more-holiday/) | [OpenAI News](https://openai.com/index/norad-tracks-santa-2026) |
| `2026-12-14` | LLMs & Foundation Models | [Skydive ile Tanışın](src/content/news/2026-12-15-meet-skydive.md) | Skydive, ChatGPT'nin Mac'inizi gerçek zamanlı olarak görmesini ve çalıştırmasını sağlar. Yazılı veya sesli talimatl... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-15-meet-skydive/) | [OpenAI News](https://openai.com/index/meet-skydive) |
| `2026-12-14` | LLMs & Foundation Models | [Sigorta bir çözüm mü?](src/content/news/2026-12-17-is-insurance-the-answer.md) | Dean Ball, sigortacıların araştırma laboratuvarlarındaki öncü yapay zeka ajanlarının kontrolünü kaybetme riskini fi... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-17-is-insurance-the-answer/) | [OpenAI News](https://openai.com/index/is-insurance-the-answer) |
| `2026-12-11` | LLMs & Foundation Models | [Mozilla, 146 Firefox Hatasını Bulmak İçin GPT-6 Cyber'ı Nasıl Kullandı](src/content/news/2026-12-11-how-mozilla-used-gpt-6-cyber-to.md) | Mozilla, GPT-6 Cyber ile yaptığı yaklaşık üç haftalık test süresince 146 Firefox hatası bulduğunu bildirdi. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-11-how-mozilla-used-gpt-6-cyber-to/) | [OpenAI News](https://openai.com/business/customer-stories/mozilla-firefox-security) |
| `2026-12-10` | LLMs & Foundation Models | [Ağustos Risk Raporu'ndaki hizalama ve yapay zeka Ar-Ge risk değerlendirmelerinin güncellenmesi](src/content/news/2026-12-11-updating-the-alignment-and-ai-rd.md) | Ağustos 2026 Risk Raporu için hizalama ve otomatik yapay zeka araştırma ve geliştirmesinden kaynaklanan felaket ris... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-11-updating-the-alignment-and-ai-rd/) | [Anthropic Newsroom](https://www.anthropic.com/news/risk-report-updates) |
| `2026-12-10` | AI Research | [Yapay zeka yeteneklerindeki ivmelenmeyi anlamak](src/content/news/2026-12-13-understanding-the-acceleration-in-ai-capabilities.md) | Yapay zeka gelişimindeki ivmelenmenin hangi koşullar altında devam etmesi gerektiği ve bu durumun dünyayı nereye gö... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-13-understanding-the-acceleration-in-ai-capabilities/) | [Anthropic Research](https://www.anthropic.com/research/acceleration-in-ai-capabilities) |
| `2026-12-10` | LLMs & Foundation Models | [These organizations are applying AI to climate and nature solutions](src/content/news/2026-12-13-these-organizations-are-applying-ai-to.md) | Sixteen Asia-Pacific teams showcased climate and nature tools at the Google DeepMind Demo Day. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-13-these-organizations-are-applying-ai-to/) | [Google DeepMind](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/ai-planet-accelerator-demo-day-2026) |
| `2026-12-10` | AI Research | [Yapay zeka ile moleküler yapıların yeniden oluşturulması](src/content/news/2026-12-12-reconstructing-molecular-structures-with-ai.md) | OpenAI ve Ligo Biosciences, 100 kriyoelektron mikroskopi görevi üzerinde yapay zekayı test etmek için CryoAnalysisB... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-12-reconstructing-molecular-structures-with-ai/) | [OpenAI News](https://openai.com/index/reconstructing-molecular-structures-with-ai) |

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
