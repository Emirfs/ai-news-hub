<div align="center">

<a href="https://emirfs.github.io/ai-news-hub/"><img src="public/og-image.svg" alt="Neural Pulse — Autonomous AI Newsroom & MCP Server" width="100%" /></a>

# ⚡ Neural Pulse — Autonomous AI Newsroom & MCP Server

**Zero-cost, source-linked AI newsroom, open-source repo radar, static JSON API, and MCP server — running 100% on GitHub Actions & Astro.**

[![Live Site](https://img.shields.io/badge/Live_Site-Neural_Pulse-b91c1c?style=for-the-badge&logo=astro&logoColor=white)](https://emirfs.github.io/ai-news-hub/)
[![CI](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/ci.yml?branch=main&label=CI&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/ci.yml)
[![Deploy Pages](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/deploy-pages.yml?branch=main&label=Pages&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/deploy-pages.yml)
[![Stories](https://img.shields.io/badge/Indexed_Stories-419-111827?style=for-the-badge)](ARCHIVE.md)
[![Official Feeds](https://img.shields.io/badge/Official_Feeds-26-0f766e?style=for-the-badge)](#architecture)
[![MCP Ready](https://img.shields.io/badge/MCP-Server_Ready-ea580c?style=for-the-badge)](#connect-via-mcp-claude-cursor-windsurf)
[![GitHub Stars](https://img.shields.io/github/stars/Emirfs/ai-news-hub?style=for-the-badge&color=f59e0b)](https://github.com/Emirfs/ai-news-hub/stargazers)

[🌐 Live Web App](https://emirfs.github.io/ai-news-hub/) · [📡 RSS Feed](https://emirfs.github.io/ai-news-hub/rss.xml) · [🔌 JSON API](https://emirfs.github.io/ai-news-hub/api/news.json) · [🤖 MCP Server](#connect-via-mcp-claude-cursor-windsurf) · [🚀 Submit Repo](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) · [📚 Full Archive (419)](ARCHIVE.md)

**Language Guides:** [English](README.en.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [中文](README.zh.md) · [Italiano](README.it.md) · [Deutsch](README.de.md)

</div>

---

## ✨ Why Neural Pulse?

- **26 Official Primary Feeds + Community Discovery** — Monitors Anthropic (`/news`, `/research`, `/engineering`), OpenAI, Google DeepMind & Research, Apple ML, Microsoft Research, Meta AI, AWS ML, NVIDIA, Qwen, Hugging Face, Ollama, Together AI, PyTorch, GitHub, Cloudflare, MIT, Stanford SAIL, Berkeley BAIR, arXiv (`cs.AI`, `cs.LG`, `cs.CL`, `cs.RO`), plus Hacker News, Reddit & X/Twitter.
- **Zero Server Cost (`$0/month`)** — Pure Python stdlib pipeline on GitHub Actions + static Astro site on GitHub Pages.
- **Built-in MCP Server & Static JSON API** — Query latest AI news, weekly digests, and trending GitHub repos directly inside Claude Desktop, Cursor, Windsurf, or any AI agent.
- **Open-Source Radar with 7-Day Star Velocity** — Tracks both major AI repos and indie `<500★` hidden gems with rolling 7-day star gains.
- **Fast Newspaper UX** — Light/Dark mode (system-aware), instant `Ctrl+K` search across articles & repos, category/source/date filters, bookmarks, clickable tag & source archives, and 6-language UI.

> **Transparency note:** Every story links directly to its dated original source. Latest indexed date: `2026-12-08` · Source availability does not constitute independent fact-checking.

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
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | `★ 319.4k` | `+1534` | Autonomous Agents | `JavaScript` | The agent harness performance optimization system. Skills, instincts, memory, security, an... |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `★ 207.2k` | `+1024` | Foundation Models | `JavaScript` | Makes your AI agent think like the laziest senior dev in the room. The best code is the co... |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | `★ 218.3k` | `+606` | Autonomous Agents | `TypeScript` | Firecrawl is the knowledge infrastructure to make your agents smarter. It connects your ag... |
| [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | `★ 292.3k` | `+594` | Autonomous Agents | `TypeScript` | DeepSeek Harness: Everything is a Plugin. |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `★ 269.3k` | `+426` | Autonomous Agents | `Python` | The agent that grows with you |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | `★ 231.8k` | `+346` | Developer Tools | `TypeScript` | The open source coding agent. |

## 🚀 Emerging AI & Community Launchpad (<500 Stars)

> 💡 **Building an indie AI tool?** [Submit your repository via GitHub Issue](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) to get featured.

| Repository | Stars | Last Commit | Category | Language | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [mstar-project/mstar](https://github.com/mstar-project/mstar) | `★ 129` | `2026-12-08` | Embodied AI | `Python` | A high-performance, universal serving framework for any-to-any models.  |
| [kaanozhan/Frame](https://github.com/kaanozhan/Frame) | `★ 463` | `2026-12-08` | Experimental Agent | `JavaScript` | ADE( Agentic Development Environment) The spec-driven environment for AI coding agent... |
| [Changan-Su/Forsion](https://github.com/Changan-Su/Forsion) | `★ 233` | `2026-12-08` | Local AI | `TypeScript` | Forsion is All You Need. A local-first second-brain workbench: your files on one desk... |
| [fangrui202575/muse-canvas-deploy](https://github.com/fangrui202575/muse-canvas-deploy) | `★ 191` | `2026-12-08` | Local AI | `PowerShell` | MuseCanvas local deployment package for Windows - give the one-line instruction to yo... |
| [ldbumble/taskuary](https://github.com/ldbumble/taskuary) | `★ 157` | `2026-12-08` | Experimental Agent | `Python` | Your AI work partner. Mail, chats and tickets become one list in the right order; you... |
| [taskade/awesome-vibe-coding](https://github.com/taskade/awesome-vibe-coding) | `★ 148` | `2026-12-08` | Indie Tool | `Python` | A curated list of vibe-coding tools and resources: build software with AI from plain-... |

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
| `2026-12-08` | AI Research | [Using Claude to find a new dwarf planet candidate in public telescope data](src/content/news/2026-12-09-using-claude-to-find-a-new.md) | Claude searched public telescope archives and found a bright new dwarf planet candidate beyond Neptune, the same ob... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-09-using-claude-to-find-a-new/) | [Anthropic Research](https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data) |
| `2026-12-08` | LLMs & Foundation Models | [Scaling a coordinated response to critical vulnerabilities](src/content/news/2026-12-09-scaling-a-coordinated-response-to-critical.md) | OpenAI utilizes Codex to coordinate vulnerability responses and assess risks across various software products. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-09-scaling-a-coordinated-response-to-critical/) | [OpenAI News](https://openai.com/index/vulnerability-response-with-ai) |
| `2026-12-08` | LLMs & Foundation Models | [Perplexity builds and secures AI search with Codex and Daybreak](src/content/news/2026-12-08-perplexity-builds-and-secures-ai-search.md) | Perplexity users are completing complex tasks using GPT-6 Astra and GPT-6 Sol. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-08-perplexity-builds-and-secures-ai-search/) | [OpenAI News](https://openai.com/business/customer-stories/perplexity-builds-and-secures-codex) |
| `2026-12-08` | LLMs & Foundation Models | [Millennium expands access to OpenAI models and expertise](src/content/news/2026-12-08-millennium-expands-access-to-openai-models.md) | Millennium is expanding its access to ChatGPT and Codex through a multiyear agreement. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-08-millennium-expands-access-to-openai-models/) | [OpenAI News](https://openai.com/index/millennium-expands-openai-access) |
| `2026-12-07` | LLMs & Foundation Models | [Join Google and Kaggle’s new AI Evaluation Intensive](src/content/news/2026-12-07-join-google-and-kaggles-new-ai.md) | Google is launching a new 5-Day AI Evaluation Intensive course in collaboration with Kaggle. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-07-join-google-and-kaggles-new-ai/) | [Google DeepMind](https://blog.google/innovation-and-ai/technology/developers-tools/kaggle-ai-evaluation-intensive-course-january-2027) |
| `2026-12-07` | AI Research | [Can coding agents accelerate social science?](src/content/news/2026-12-07-can-coding-agents-accelerate-social-science.md) | Researchers randomly provided 400 social scientists with access to Claude Code to observe its effects on their work... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-07-can-coding-agents-accelerate-social-science/) | [Anthropic Research](https://www.anthropic.com/research/social-science-rct) |
| `2026-12-07` | Robotics & Hardware | [American Manufacturing Needs You, NVIDIA’s Suppliers Say](src/content/news/2026-12-08-american-manufacturing-needs-you-nvidias-suppliers.md) | NVIDIA's suppliers indicate that a new industrial revolution is underway in American manufacturing. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-08-american-manufacturing-needs-you-nvidias-suppliers/) | [NVIDIA AI Blog](https://blogs.nvidia.com/blog/reindustrializing-america-advanced-semiconductors-supply-chains) |
| `2026-12-06` | Weekly Digest | 📋 **[Digest]** [Weekly AI Briefing (Week 48): 24 source-linked stories](src/content/news/2026-12-06-weekly-ai-briefing-w48.md) | A categorized digest of 24 AI developments across 3 domains, linked to primary sources. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-06-weekly-ai-briefing-w48/) | Neural Pulse |
| `2026-12-05` | LLMs & Foundation Models | [Joint statement from Anthropic and OpenAI on recent advances in cryptography](src/content/news/2026-12-05-joint-statement-from-anthropic-and-openai.md) | Anthropic and OpenAI issued a joint statement regarding recent advances in cryptography. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-05-joint-statement-from-anthropic-and-openai/) | [Anthropic Newsroom](https://www.anthropic.com/news/joint-statement-cryptography) |
| `2026-12-04` | LLMs & Foundation Models | [Sierra completes 3 months of work in 2 days with Codex](src/content/news/2026-12-04-sierra-completes-3-months-of-work.md) | Sierra utilized Codex to build and scale an internal AI platform. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-04-sierra-completes-3-months-of-work/) | [OpenAI News](https://openai.com/business/customer-stories/sierra-internal-ai-codex) |
| `2026-12-04` | AI Research | [Measuring model capabilities for pacing the frontier](src/content/news/2026-12-04-measuring-model-capabilities-for-pacing-the.md) | Jared Kaplan shares Anthropic's pretraining loss curve. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-04-measuring-model-capabilities-for-pacing-the/) | [Anthropic Research](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) |
| `2026-12-04` | LLMs & Foundation Models | [Expanding AI access for California’s public servants](src/content/news/2026-12-04-expanding-ai-access-for-californias-public.md) | Eligible California state and local agencies can now access ChatGPT Enterprise without paying a monthly platform us... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-04-expanding-ai-access-for-californias-public/) | [OpenAI News](https://openai.com/index/expanding-ai-access-california-government) |
| `2026-12-04` | AI Research | [Commitment tuning: Training reasoning models without annotated rationales](src/content/news/2026-12-07-commitment-tuning-training-reasoning-models-without.md) | Google Cloud engineers introduced commitment tuning, a family of post-training losses for reasoning models. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-07-commitment-tuning-training-reasoning-models-without/) | [Google Research](https://research.google/blog/commitment-tuning-training-reasoning-models-without-annotated-rationales) |
| `2026-12-03` | LLMs & Foundation Models | [The latest AI news we announced in November 2026](src/content/news/2026-12-06-the-latest-ai-news-we-announced.md) | Google recapped its major artificial intelligence updates from November 2026, which included launching Gemini 4 Neo... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-06-the-latest-ai-news-we-announced/) | [Google DeepMind](https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-november-2026) |
| `2026-12-03` | LLMs & Foundation Models | [Pillsbury is rethinking access to its collective legal knowledge](src/content/news/2026-12-05-pillsbury-is-rethinking-access-to-its.md) | Pillsbury is rethinking access to its collective legal knowledge using artificial intelligence. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-05-pillsbury-is-rethinking-access-to-its/) | [OpenAI News](https://openai.com/business/customer-stories/pillsbury) |
| `2026-12-03` | AI Research | [Looking back on the 2026 midterms](src/content/news/2026-12-05-looking-back-on-the-2026-midterms.md) | An analysis of Claude usage during the 2026 US midterms shows that about 10 percent of US Claude.ai conversations t... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-05-looking-back-on-the-2026-midterms/) | [Anthropic Research](https://www.anthropic.com/research/2026-midterms) |
| `2026-12-03` | LLMs & Foundation Models | [Intuit and OpenAI build NightFalcon to secure complex workflows](src/content/news/2026-12-03-intuit-and-openai-build-nightfalcon-to.md) | NightFalcon combines Intuit’s business context with OpenAI’s cyber capabilities to automate investigations and guid... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-03-intuit-and-openai-build-nightfalcon-to/) | [OpenAI News](https://openai.com/business/customer-stories/intuit) |
| `2026-12-03` | LLMs & Foundation Models | [Introducing mid-conversation instructions in the Gemini API](src/content/news/2026-12-06-introducing-mid-conversation-instructions-in-the-gemini.md) | The Gemini API now allows users to update system instructions and tools mid-conversation. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-06-introducing-mid-conversation-instructions-in-the-gemini/) | [Google AI Blog](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates) |
| `2026-12-03` | AI Research | [Introducing MedGemma 2: Our most capable open model for health AI developers](src/content/news/2026-12-07-introducing-medgemma-2-our-most-capable.md) | Google Research has introduced MedGemma 2, its most capable open model designed for health AI developers. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-07-introducing-medgemma-2-our-most-capable/) | [Google Research](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers) |
| `2026-12-03` | AI Research | [HyperTransport: Amortized Conditioning of T2I Generative Models](src/content/news/2026-12-08-hypertransport-amortized-conditioning-of-t2i-generative.md) | Foundation models require efficient and reliable behavior control as they grow in capability. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-08-hypertransport-amortized-conditioning-of-t2i-generative/) | [Apple ML Research](https://machinelearning.apple.com/research/hypertransport-amortized-conditioning) |

> 📚 Looking for older coverage? Browse all **419** indexed stories in [ARCHIVE.md](ARCHIVE.md) or search interactively on the [live website](https://emirfs.github.io/ai-news-hub/).

<details>
<summary>🇹🇷 <strong>Türkçe — En Son 20 Haber ve Özetler</strong></summary>

> **Ne İşe Yarar:** Neural Pulse 26 resmî kaynaktan yapay zekâ haberlerini otomatik tarar, kaynak bağlantısıyla yayımlar ve MCP + JSON API sunar. Toplam haber: `419` ([Tam Arşiv](ARCHIVE.md)).

| Tarih | Kategori | Haber Başlığı (.md Dosyası) | Özet | Canlı Okuma | Orijinal Kaynak |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-08` | AI Research | [Using Claude to find a new dwarf planet candidate in public telescope data](src/content/news/2026-12-09-using-claude-to-find-a-new.md) | Claude searched public telescope archives and found a bright new dwarf planet candidate beyond Neptune, the same ob... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-09-using-claude-to-find-a-new/) | [Anthropic Research](https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data) |
| `2026-12-08` | LLMs & Foundation Models | [Kritik zafiyetlere karşı koordine edilmiş bir yanıtın ölçeklendirilmesi](src/content/news/2026-12-09-scaling-a-coordinated-response-to-critical.md) | OpenAI'ın zafiyet yanıtını koordine etmek, yazılım ürünlerindeki riskleri değerlendirmek ve yamalar çıkmadan önce s... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-09-scaling-a-coordinated-response-to-critical/) | [OpenAI News](https://openai.com/index/vulnerability-response-with-ai) |
| `2026-12-08` | LLMs & Foundation Models | [Perplexity, Codex ve Daybreak ile Yapay Zeka Aramasını Geliştiriyor ve Güvenceye Alıyor](src/content/news/2026-12-08-perplexity-builds-and-secures-ai-search.md) | Perplexity kullanıcıları GPT-6 Astra ve GPT-6 Sol ile karmaşık görevleri tamamlarken, mühendisler Codex ve Daybreak... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-08-perplexity-builds-and-secures-ai-search/) | [OpenAI News](https://openai.com/business/customer-stories/perplexity-builds-and-secures-codex) |
| `2026-12-08` | LLMs & Foundation Models | [Millennium, OpenAI modellerine ve uzmanlığına erişimi genişletiyor](src/content/news/2026-12-08-millennium-expands-access-to-openai-models.md) | Millennium, çok yıllı bir anlaşma kapsamında ChatGPT ve Codex erişimini genişletiyor. OpenAI mühendisleri yatırım ş... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-08-millennium-expands-access-to-openai-models/) | [OpenAI News](https://openai.com/index/millennium-expands-openai-access) |
| `2026-12-07` | LLMs & Foundation Models | [Google ve Kaggle'ın Yeni Yapay Zeka Değerlendirme Yoğun Eğitim Programına Katılın](src/content/news/2026-12-07-join-google-and-kaggles-new-ai.md) | Google, Kaggle ile birlikte yeni bir 5 Günlük Yapay Zeka Değerlendirme Yoğun Kursu başlatıyor ve kayıtlar şu anda a... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-07-join-google-and-kaggles-new-ai/) | [Google DeepMind](https://blog.google/innovation-and-ai/technology/developers-tools/kaggle-ai-evaluation-intensive-course-january-2027) |
| `2026-12-07` | AI Research | [Kodlama ajanları sosyal bilimi hızlandırabilir mi?](src/content/news/2026-12-07-can-coding-agents-accelerate-social-science.md) | Rastgele seçilen 400 sosyal bilimciye Claude Code erişimi verilmiş ve altı ay sonunda kontrol grubuna kıyasla %14 d... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-07-can-coding-agents-accelerate-social-science/) | [Anthropic Research](https://www.anthropic.com/research/social-science-rct) |
| `2026-12-07` | Robotics & Hardware | [NVIDIA'nın Tedarikçilerine Göre Amerikan İmalatı](src/content/news/2026-12-08-american-manufacturing-needs-you-nvidias-suppliers.md) | Yeni bir sanayi devriminin yaşandığı Amerikan imalatında, fabrikalar inşa edilmeden önce simülasyonlarla planlanıyo... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-08-american-manufacturing-needs-you-nvidias-suppliers/) | [NVIDIA AI Blog](https://blogs.nvidia.com/blog/reindustrializing-america-advanced-semiconductors-supply-chains) |
| `2026-12-06` | Weekly Digest | 📋 **[Haftalık Bülten]** [Weekly AI Briefing (Week 48): 24 source-linked stories](src/content/news/2026-12-06-weekly-ai-briefing-w48.md) | A categorized digest of 24 AI developments across 3 domains, linked to primary sources. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-06-weekly-ai-briefing-w48/) | Neural Pulse |
| `2026-12-05` | LLMs & Foundation Models | [Anthropic ve OpenAI'dan kriptografi konulu ortak açıklama](src/content/news/2026-12-05-joint-statement-from-anthropic-and-openai.md) | Anthropic ve OpenAI, kriptografideki son gelişmeler üzerine ortak bir açıklama yayınladı. Anthropic, güvenilir, yor... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-05-joint-statement-from-anthropic-and-openai/) | [Anthropic Newsroom](https://www.anthropic.com/news/joint-statement-cryptography) |
| `2026-12-04` | LLMs & Foundation Models | [Sierra, Codex ile 3 aylık çalışmayı 2 günde tamamladı](src/content/news/2026-12-04-sierra-completes-3-months-of-work.md) | Sierra, çalışanların yanıt bulmasına, toplantılara hazırlanmasına ve kod göndermesine yardımcı olan dahili bir yapa... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-04-sierra-completes-3-months-of-work/) | [OpenAI News](https://openai.com/business/customer-stories/sierra-internal-ai-codex) |
| `2026-12-04` | AI Research | [Sınır Yapay Zekasını Hızlandırmak İçin Model Yeteneklerini Ölçmek](src/content/news/2026-12-04-measuring-model-capabilities-for-pacing-the.md) | Jared Kaplan, Anthropic'in ön eğitim kayıp eğrisini paylaşıyor ve kaybı sınır yapay zekasını hızlandırmak için kull... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-04-measuring-model-capabilities-for-pacing-the/) | [Anthropic Research](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) |
| `2026-12-04` | LLMs & Foundation Models | [California kamu çalışanları için yapay zeka erişiminin genişletilmesi](src/content/news/2026-12-04-expanding-ai-access-for-californias-public.md) | Uygun California eyalet ve yerel kurumları, kullanıcı başına aylık platform ücreti ödemeden ve kullanımda yüzde 50 ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-04-expanding-ai-access-for-californias-public/) | [OpenAI News](https://openai.com/index/expanding-ai-access-california-government) |
| `2026-12-04` | AI Research | [Taahhüt ayarı: Açıklamalı gerekçeler olmadan akıl yürütme modellerini eğitmek](src/content/news/2026-12-07-commitment-tuning-training-reasoning-models-without.md) | Google Cloud mühendisleri, modellerin açıklamalı gerekçelere ihtiyaç duymadan girdi-çıktı çiftlerinden karmaşık akı... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-07-commitment-tuning-training-reasoning-models-without/) | [Google Research](https://research.google/blog/commitment-tuning-training-reasoning-models-without-annotated-rationales) |
| `2026-12-03` | LLMs & Foundation Models | [Kasım 2026'da duyurulan en son yapay zeka haberlerimiz](src/content/news/2026-12-06-the-latest-ai-news-we-announced.md) | Google, Gemini 4 Neon, Carbon ve Hydrogen'in piyasaya sürülmesi de dahil olmak üzere Kasım ayındaki en büyük güncel... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-06-the-latest-ai-news-we-announced/) | [Google DeepMind](https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-november-2026) |
| `2026-12-03` | LLMs & Foundation Models | [Pillsbury kolektif yasal bilgiye erişimi yeniden düşünüyor](src/content/news/2026-12-05-pillsbury-is-rethinking-access-to-its.md) | Baş Yapay Zeka Sorumlusu Oz Benamram, yapay zekanın avukatların önceki çalışmalardan yararlanmasına nasıl yardımcı ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-05-pillsbury-is-rethinking-access-to-its/) | [OpenAI News](https://openai.com/business/customer-stories/pillsbury) |
| `2026-12-03` | AI Research | [2026 ara seçimlerine genel bakış](src/content/news/2026-12-05-looking-back-on-the-2026-midterms.md) | 2026 ABD ara seçimleri sırasında kişilerin Claude'u nasıl kullandığı incelendi ve Seçim Günü ABD'deki Claude.ai soh... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-05-looking-back-on-the-2026-midterms/) | [Anthropic Research](https://www.anthropic.com/research/2026-midterms) |
| `2026-12-03` | LLMs & Foundation Models | [Intuit and OpenAI build NightFalcon to secure complex workflows](src/content/news/2026-12-03-intuit-and-openai-build-nightfalcon-to.md) | NightFalcon combines Intuit’s business context with OpenAI’s cyber capabilities to automate investigations and guid... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-03-intuit-and-openai-build-nightfalcon-to/) | [OpenAI News](https://openai.com/business/customer-stories/intuit) |
| `2026-12-03` | LLMs & Foundation Models | [Gemini API'de Konuşma Ortasında Talimat Tanıtımı](src/content/news/2026-12-06-introducing-mid-conversation-instructions-in-the-gemini.md) | Gemini API, istem önbelleğini korurken konuşma sırasında sistem talimatlarının ve araçların güncellenmesine olanak ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-06-introducing-mid-conversation-instructions-in-the-gemini/) | [Google AI Blog](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates) |
| `2026-12-03` | AI Research | [MedGemma 2 Tanıtıldı: Sağlık Yapay Zekası Geliştiricileri İçin En Yetenekli Açık Modelimiz](src/content/news/2026-12-07-introducing-medgemma-2-our-most-capable.md) | Google Research, Gemma 4 üzerine inşa edilen ve yerel tıbbi araç çağırma özelliklerine sahip en yeni açık modeli Me... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-07-introducing-medgemma-2-our-most-capable/) | [Google Research](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers) |
| `2026-12-03` | AI Research | [HyperTransport: T2I Üretken Modellerin Amortize Koşullandırması](src/content/news/2026-12-08-hypertransport-amortized-conditioning-of-t2i-generative.md) | Temel modellerin yetenekleri arttıkça davranışlarını verimli bir şekilde kontrol etme ihtiyacı kritik hale gelmekte... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-08-hypertransport-amortized-conditioning-of-t2i-generative/) | [Apple ML Research](https://machinelearning.apple.com/research/hypertransport-amortized-conditioning) |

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
