<div align="center">

<a href="https://emirfs.github.io/ai-news-hub/"><img src="public/og-image.svg" alt="Neural Pulse — Autonomous AI Newsroom & MCP Server" width="100%" /></a>

# ⚡ Neural Pulse — Autonomous AI Newsroom & MCP Server

**Zero-cost, source-linked AI newsroom, open-source repo radar, static JSON API, and MCP server — running 100% on GitHub Actions & Astro.**

[![Live Site](https://img.shields.io/badge/Live_Site-Neural_Pulse-b91c1c?style=for-the-badge&logo=astro&logoColor=white)](https://emirfs.github.io/ai-news-hub/)
[![CI](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/ci.yml?branch=main&label=CI&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/ci.yml)
[![Deploy Pages](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/deploy-pages.yml?branch=main&label=Pages&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/deploy-pages.yml)
[![Stories](https://img.shields.io/badge/Indexed_Stories-408-111827?style=for-the-badge)](ARCHIVE.md)
[![Official Feeds](https://img.shields.io/badge/Official_Feeds-26-0f766e?style=for-the-badge)](#architecture)
[![MCP Ready](https://img.shields.io/badge/MCP-Server_Ready-ea580c?style=for-the-badge)](#connect-via-mcp-claude-cursor-windsurf)
[![GitHub Stars](https://img.shields.io/github/stars/Emirfs/ai-news-hub?style=for-the-badge&color=f59e0b)](https://github.com/Emirfs/ai-news-hub/stargazers)

[🌐 Live Web App](https://emirfs.github.io/ai-news-hub/) · [📡 RSS Feed](https://emirfs.github.io/ai-news-hub/rss.xml) · [🔌 JSON API](https://emirfs.github.io/ai-news-hub/api/news.json) · [🤖 MCP Server](#connect-via-mcp-claude-cursor-windsurf) · [🚀 Submit Repo](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) · [📚 Full Archive (408)](ARCHIVE.md)

**Language Guides:** [English](README.en.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [中文](README.zh.md) · [Italiano](README.it.md) · [Deutsch](README.de.md)

</div>

---

## ✨ Why Neural Pulse?

- **26 Official Primary Feeds + Community Discovery** — Monitors Anthropic (`/news`, `/research`, `/engineering`), OpenAI, Google DeepMind & Research, Apple ML, Microsoft Research, Meta AI, AWS ML, NVIDIA, Qwen, Hugging Face, Ollama, Together AI, PyTorch, GitHub, Cloudflare, MIT, Stanford SAIL, Berkeley BAIR, arXiv (`cs.AI`, `cs.LG`, `cs.CL`, `cs.RO`), plus Hacker News, Reddit & X/Twitter.
- **Zero Server Cost (`$0/month`)** — Pure Python stdlib pipeline on GitHub Actions + static Astro site on GitHub Pages.
- **Built-in MCP Server & Static JSON API** — Query latest AI news, weekly digests, and trending GitHub repos directly inside Claude Desktop, Cursor, Windsurf, or any AI agent.
- **Open-Source Radar with 7-Day Star Velocity** — Tracks both major AI repos and indie `<500★` hidden gems with rolling 7-day star gains.
- **Fast Newspaper UX** — Light/Dark mode (system-aware), instant `Ctrl+K` search across articles & repos, category/source/date filters, bookmarks, clickable tag & source archives, and 6-language UI.

> **Transparency note:** Every story links directly to its dated original source. Latest indexed date: `2026-12-05` · Source availability does not constitute independent fact-checking.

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
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | `★ 315.8k` | `—` | Autonomous Agents | `JavaScript` | The agent harness performance optimization system. Skills, instincts, memory, security, an... |
| [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | `★ 290.6k` | `—` | Autonomous Agents | `TypeScript` | DeepSeek Harness: Everything is a Plugin. |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `★ 268.0k` | `—` | Autonomous Agents | `Python` | The agent that grows with you |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | `★ 230.8k` | `—` | Developer Tools | `TypeScript` | The open source coding agent. |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | `★ 216.1k` | `—` | Autonomous Agents | `TypeScript` | Firecrawl is the knowledge infrastructure to make your agents smarter. It connects your ag... |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `★ 204.2k` | `—` | Foundation Models | `JavaScript` | Makes your AI agent think like the laziest senior dev in the room. The best code is the co... |

## 🚀 Emerging AI & Community Launchpad (<500 Stars)

> 💡 **Building an indie AI tool?** [Submit your repository via GitHub Issue](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) to get featured.

| Repository | Stars | Last Commit | Category | Language | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [schmitech/orbit](https://github.com/schmitech/orbit) | `★ 369` | `2026-12-03` | Indie Tool | `Python` | Self-hosted AI gateway for private RAG, natural-language data access, and tool-callin... |
| [Sagargupta16/awesome-mcp-servers](https://github.com/Sagargupta16/awesome-mcp-servers) | `★ 288` | `2026-12-03` | Indie Tool | `Python` | A curated list of MCP (Model Context Protocol) servers, tools, frameworks, and resour... |
| [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents) | `★ 283` | `2026-12-03` | Experimental Agent | `Lean` | Collaborative registry of open mathematical problems and AI-solved problems for multi... |
| [open-nvr/open-nvr](https://github.com/open-nvr/open-nvr) | `★ 230` | `2026-12-03` | Embodied AI | `Python` | Open vision AI platform for the cameras you already have. Records like an NVR, runs a... |
| [HiveForensics-AI/knolo-core](https://github.com/HiveForensics-AI/knolo-core) | `★ 176` | `2026-12-03` | Local AI | `JavaScript` | The open framework AI agents use to share knowledge with one another. Pack knowledge ... |
| [basetenlabs/baseten-switch](https://github.com/basetenlabs/baseten-switch) | `★ 103` | `2026-12-03` | Local AI | `Go` | Local macOS app and gateway for routing AI coding harnesses through Baseten |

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
| `2026-12-05` | LLMs & Foundation Models | [Joint statement from Anthropic and OpenAI on recent advances in cryptography](src/content/news/2026-12-05-joint-statement-from-anthropic-and-openai.md) | Anthropic and OpenAI issued a joint statement regarding recent advances in cryptography. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-05-joint-statement-from-anthropic-and-openai/) | [Anthropic Newsroom](https://www.anthropic.com/news/joint-statement-cryptography) |
| `2026-12-04` | LLMs & Foundation Models | [Sierra completes 3 months of work in 2 days with Codex](src/content/news/2026-12-04-sierra-completes-3-months-of-work.md) | Sierra utilized Codex to build and scale an internal AI platform. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-04-sierra-completes-3-months-of-work/) | [OpenAI News](https://openai.com/business/customer-stories/sierra-internal-ai-codex) |
| `2026-12-04` | AI Research | [Measuring model capabilities for pacing the frontier](src/content/news/2026-12-04-measuring-model-capabilities-for-pacing-the.md) | Jared Kaplan shares Anthropic's pretraining loss curve. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-04-measuring-model-capabilities-for-pacing-the/) | [Anthropic Research](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) |
| `2026-12-04` | LLMs & Foundation Models | [Expanding AI access for California’s public servants](src/content/news/2026-12-04-expanding-ai-access-for-californias-public.md) | Eligible California state and local agencies can now access ChatGPT Enterprise without paying a monthly platform us... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-04-expanding-ai-access-for-californias-public/) | [OpenAI News](https://openai.com/index/expanding-ai-access-california-government) |
| `2026-12-03` | LLMs & Foundation Models | [The latest AI news we announced in November 2026](src/content/news/2026-12-06-the-latest-ai-news-we-announced.md) | Google recapped its major artificial intelligence updates from November 2026, which included launching Gemini 4 Neo... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-06-the-latest-ai-news-we-announced/) | [Google DeepMind](https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-november-2026) |
| `2026-12-03` | LLMs & Foundation Models | [Pillsbury is rethinking access to its collective legal knowledge](src/content/news/2026-12-05-pillsbury-is-rethinking-access-to-its.md) | Pillsbury is rethinking access to its collective legal knowledge using artificial intelligence. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-05-pillsbury-is-rethinking-access-to-its/) | [OpenAI News](https://openai.com/business/customer-stories/pillsbury) |
| `2026-12-03` | AI Research | [Looking back on the 2026 midterms](src/content/news/2026-12-05-looking-back-on-the-2026-midterms.md) | An analysis of Claude usage during the 2026 US midterms shows that about 10 percent of US Claude.ai conversations t... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-05-looking-back-on-the-2026-midterms/) | [Anthropic Research](https://www.anthropic.com/research/2026-midterms) |
| `2026-12-03` | LLMs & Foundation Models | [Intuit and OpenAI build NightFalcon to secure complex workflows](src/content/news/2026-12-03-intuit-and-openai-build-nightfalcon-to.md) | NightFalcon combines Intuit’s business context with OpenAI’s cyber capabilities to automate investigations and guid... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-03-intuit-and-openai-build-nightfalcon-to/) | [OpenAI News](https://openai.com/business/customer-stories/intuit) |
| `2026-12-03` | LLMs & Foundation Models | [Introducing mid-conversation instructions in the Gemini API](src/content/news/2026-12-06-introducing-mid-conversation-instructions-in-the-gemini.md) | The Gemini API now allows users to update system instructions and tools mid-conversation. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-06-introducing-mid-conversation-instructions-in-the-gemini/) | [Google AI Blog](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates) |
| `2026-12-03` | LLMs & Foundation Models | [3 Gemini holiday trends — and prompts to try](src/content/news/2026-12-06-3-gemini-holiday-trends-and-prompts.md) | Gemini trends reveal insights into 2026 holiday gift shopping, travel plans, and kitchen swaps. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-06-3-gemini-holiday-trends-and-prompts/) | [Google AI Blog](https://blog.google/innovation-and-ai/products/gemini-app/holiday-trends-tips-prompts-2026) |
| `2026-12-02` | AI Research | [Wellbeing and AI use: a study of 2,000 Claude users](src/content/news/2026-12-06-wellbeing-and-ai-use-a-study.md) | A study examined how the wellbeing of approximately 2,000 Claude users relates to their artificial intelligence use... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-06-wellbeing-and-ai-use-a-study/) | [Anthropic Research](https://www.anthropic.com/research/wellbeing-ai-use) |
| `2026-12-02` | AI Research | [The demand for frontier intelligence](src/content/news/2026-12-03-the-demand-for-frontier-intelligence.md) | OpenAI Economic Research examines how business use of frontier reasoning models is growing and how usage varies acr... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-03-the-demand-for-frontier-intelligence/) | [OpenAI News](https://openai.com/index/the-demand-for-frontier-intelligence) |
| `2026-12-02` | LLMs & Foundation Models | [OpenAI and Salesforce expand partnership to bring Salesforce workflows to ChatGPT and dots](src/content/news/2026-12-05-openai-and-salesforce-expand-partnership-to.md) | OpenAI and Salesforce are expanding their partnership to integrate various business workflows into ChatGPT and dots... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-05-openai-and-salesforce-expand-partnership-to/) | [OpenAI News](https://openai.com/index/expanding-our-salesforce-partnership) |
| `2026-12-02` | Robotics & Hardware | [NVIDIA’s Rev Lebaredian: America’s Factory Comeback Pairs Humans With Machines](src/content/news/2026-12-02-nvidias-rev-lebaredian-americas-factory-comeback.md) | The last few technology waves were digital. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-02-nvidias-rev-lebaredian-americas-factory-comeback/) | [NVIDIA AI Blog](https://blogs.nvidia.com/blog/gtc-washington-dc-rev-lebaredian) |
| `2026-12-02` | LLMs & Foundation Models | [Momentic builds software tests that adapt as products change](src/content/news/2026-12-05-momentic-builds-software-tests-that-adapt.md) | Momentic has developed software testing tools that adapt as products undergo changes. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-05-momentic-builds-software-tests-that-adapt/) | [OpenAI News](https://openai.com/business/customer-stories/momentic) |
| `2026-12-02` | LLMs & Foundation Models | [Joint statement on transition to post-quantum cryptography](src/content/news/2026-12-04-joint-statement-on-transition-to-post-quantum.md) | Anthropic is an AI safety and research company focused on developing reliable, interpretable, and steerable artific... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-04-joint-statement-on-transition-to-post-quantum/) | [Anthropic Newsroom](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) |
| `2026-12-02` | LLMs & Foundation Models | [How GoDaddy brings OpenAI Daybreak into everyday security work](src/content/news/2026-12-05-how-godaddy-brings-openai-daybreak-into.md) | GoDaddy is utilizing OpenAI Daybreak to speed up code reviews and vulnerability triage. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-05-how-godaddy-brings-openai-daybreak-into/) | [OpenAI News](https://openai.com/business/customer-stories/godaddy) |
| `2026-12-02` | LLMs & Foundation Models | [Bringing dots to more people in ChatGPT](src/content/news/2026-12-02-bringing-dots-to-more-people-in.md) | Dots are now available with ChatGPT Plus worldwide. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-02-bringing-dots-to-more-people-in/) | [OpenAI News](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt) |
| `2026-12-01` | LLMs & Foundation Models | [OpenAI and AWS expand partnership at re:Invent](src/content/news/2026-12-01-openai-and-aws-expand-partnership-at.md) | OpenAI and AWS are expanding their partnership to help enterprises strengthen cyber defenses and bring AI into prod... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-01-openai-and-aws-expand-partnership-at/) | [OpenAI News](https://openai.com/index/openai-aws-reinvent-2026) |
| `2026-12-01` | Robotics & Hardware | [NVIDIA and AWS Bring Vera Rubin to General Availability on Amazon EC2, Advancing Agentic and Physical AI](src/content/news/2026-12-01-nvidia-and-aws-bring-vera-rubin.md) | Amazon EC2 P7 UltraServers and instances powered by NVIDIA Vera Rubin become generally available, while software in... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-01-nvidia-and-aws-bring-vera-rubin/) | [NVIDIA AI Blog](https://blogs.nvidia.com/blog/aws-vera-rubin-general-availability-amazon-ec2-agentic-physical-ai) |

> 📚 Looking for older coverage? Browse all **408** indexed stories in [ARCHIVE.md](ARCHIVE.md) or search interactively on the [live website](https://emirfs.github.io/ai-news-hub/).

<details>
<summary>🇹🇷 <strong>Türkçe — En Son 20 Haber ve Özetler</strong></summary>

> **Ne İşe Yarar:** Neural Pulse 26 resmî kaynaktan yapay zekâ haberlerini otomatik tarar, kaynak bağlantısıyla yayımlar ve MCP + JSON API sunar. Toplam haber: `408` ([Tam Arşiv](ARCHIVE.md)).

| Tarih | Kategori | Haber Başlığı (.md Dosyası) | Özet | Canlı Okuma | Orijinal Kaynak |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-05` | LLMs & Foundation Models | [Anthropic ve OpenAI'dan kriptografi konulu ortak açıklama](src/content/news/2026-12-05-joint-statement-from-anthropic-and-openai.md) | Anthropic ve OpenAI, kriptografideki son gelişmeler üzerine ortak bir açıklama yayınladı. Anthropic, güvenilir, yor... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-05-joint-statement-from-anthropic-and-openai/) | [Anthropic Newsroom](https://www.anthropic.com/news/joint-statement-cryptography) |
| `2026-12-04` | LLMs & Foundation Models | [Sierra, Codex ile 3 aylık çalışmayı 2 günde tamamladı](src/content/news/2026-12-04-sierra-completes-3-months-of-work.md) | Sierra, çalışanların yanıt bulmasına, toplantılara hazırlanmasına ve kod göndermesine yardımcı olan dahili bir yapa... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-04-sierra-completes-3-months-of-work/) | [OpenAI News](https://openai.com/business/customer-stories/sierra-internal-ai-codex) |
| `2026-12-04` | AI Research | [Sınır Yapay Zekasını Hızlandırmak İçin Model Yeteneklerini Ölçmek](src/content/news/2026-12-04-measuring-model-capabilities-for-pacing-the.md) | Jared Kaplan, Anthropic'in ön eğitim kayıp eğrisini paylaşıyor ve kaybı sınır yapay zekasını hızlandırmak için kull... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-04-measuring-model-capabilities-for-pacing-the/) | [Anthropic Research](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) |
| `2026-12-04` | LLMs & Foundation Models | [California kamu çalışanları için yapay zeka erişiminin genişletilmesi](src/content/news/2026-12-04-expanding-ai-access-for-californias-public.md) | Uygun California eyalet ve yerel kurumları, kullanıcı başına aylık platform ücreti ödemeden ve kullanımda yüzde 50 ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-04-expanding-ai-access-for-californias-public/) | [OpenAI News](https://openai.com/index/expanding-ai-access-california-government) |
| `2026-12-03` | LLMs & Foundation Models | [Kasım 2026'da duyurulan en son yapay zeka haberlerimiz](src/content/news/2026-12-06-the-latest-ai-news-we-announced.md) | Google, Gemini 4 Neon, Carbon ve Hydrogen'in piyasaya sürülmesi de dahil olmak üzere Kasım ayındaki en büyük güncel... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-06-the-latest-ai-news-we-announced/) | [Google DeepMind](https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-november-2026) |
| `2026-12-03` | LLMs & Foundation Models | [Pillsbury kolektif yasal bilgiye erişimi yeniden düşünüyor](src/content/news/2026-12-05-pillsbury-is-rethinking-access-to-its.md) | Baş Yapay Zeka Sorumlusu Oz Benamram, yapay zekanın avukatların önceki çalışmalardan yararlanmasına nasıl yardımcı ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-05-pillsbury-is-rethinking-access-to-its/) | [OpenAI News](https://openai.com/business/customer-stories/pillsbury) |
| `2026-12-03` | AI Research | [2026 ara seçimlerine genel bakış](src/content/news/2026-12-05-looking-back-on-the-2026-midterms.md) | 2026 ABD ara seçimleri sırasında kişilerin Claude'u nasıl kullandığı incelendi ve Seçim Günü ABD'deki Claude.ai soh... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-05-looking-back-on-the-2026-midterms/) | [Anthropic Research](https://www.anthropic.com/research/2026-midterms) |
| `2026-12-03` | LLMs & Foundation Models | [Intuit and OpenAI build NightFalcon to secure complex workflows](src/content/news/2026-12-03-intuit-and-openai-build-nightfalcon-to.md) | NightFalcon combines Intuit’s business context with OpenAI’s cyber capabilities to automate investigations and guid... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-03-intuit-and-openai-build-nightfalcon-to/) | [OpenAI News](https://openai.com/business/customer-stories/intuit) |
| `2026-12-03` | LLMs & Foundation Models | [Gemini API'de Konuşma Ortasında Talimat Tanıtımı](src/content/news/2026-12-06-introducing-mid-conversation-instructions-in-the-gemini.md) | Gemini API, istem önbelleğini korurken konuşma sırasında sistem talimatlarının ve araçların güncellenmesine olanak ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-06-introducing-mid-conversation-instructions-in-the-gemini/) | [Google AI Blog](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates) |
| `2026-12-03` | LLMs & Foundation Models | [3 Gemini tatil trendi ve denenecek komutlar](src/content/news/2026-12-06-3-gemini-holiday-trends-and-prompts.md) | Gemini trendlerinin 2026 tatil alışverişi, seyahat planları ve mutfak değişimleri hakkında neler ortaya koyduğunu k... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-06-3-gemini-holiday-trends-and-prompts/) | [Google AI Blog](https://blog.google/innovation-and-ai/products/gemini-app/holiday-trends-tips-prompts-2026) |
| `2026-12-02` | AI Research | [İyi oluş ve yapay zeka kullanımı: 2.000 Claude kullanıcısı üzerine bir araştırma](src/content/news/2026-12-06-wellbeing-and-ai-use-a-study.md) | Yaklaşık 2.000 Claude kullanıcısının yapay zeka kullanımı ile iyi oluşları arasındaki ilişki incelendi. Araştırma, ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-06-wellbeing-and-ai-use-a-study/) | [Anthropic Research](https://www.anthropic.com/research/wellbeing-ai-use) |
| `2026-12-02` | AI Research | [The demand for frontier intelligence](src/content/news/2026-12-03-the-demand-for-frontier-intelligence.md) | OpenAI Economic Research examines how business use of frontier reasoning models is growing and how usage varies acr... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-03-the-demand-for-frontier-intelligence/) | [OpenAI News](https://openai.com/index/the-demand-for-frontier-intelligence) |
| `2026-12-02` | LLMs & Foundation Models | [OpenAI ve Salesforce ortaklıklarını genişletiyor](src/content/news/2026-12-05-openai-and-salesforce-expand-partnership-to.md) | OpenAI ve Salesforce, satış, pazarlama ve gelir operasyonları iş akışlarını ChatGPT ve dots'a taşımak için ortaklık... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-05-openai-and-salesforce-expand-partnership-to/) | [OpenAI News](https://openai.com/index/expanding-our-salesforce-partnership) |
| `2026-12-02` | Robotics & Hardware | [NVIDIA’s Rev Lebaredian: America’s Factory Comeback Pairs Humans With Machines](src/content/news/2026-12-02-nvidias-rev-lebaredian-americas-factory-comeback.md) | The last few technology waves were digital. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-02-nvidias-rev-lebaredian-americas-factory-comeback/) | [NVIDIA AI Blog](https://blogs.nvidia.com/blog/gtc-washington-dc-rev-lebaredian) |
| `2026-12-02` | LLMs & Foundation Models | [Momentic, ürünler değiştikçe uyum sağlayan yazılım testleri geliştiriyor](src/content/news/2026-12-05-momentic-builds-software-tests-that-adapt.md) | Momentic'in yapay zeka ajanları, iş akışlarını test etmek, uygulamalardaki hataları ayıklamak ve arızaları teşhis e... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-05-momentic-builds-software-tests-that-adapt/) | [OpenAI News](https://openai.com/business/customer-stories/momentic) |
| `2026-12-02` | LLMs & Foundation Models | [Kuantum sonrası kriptografiye geçiş üzerine ortak bildiri](src/content/news/2026-12-04-joint-statement-on-transition-to-post-quantum.md) | Anthropic, güvenilir, yorumlanabilir ve yönlendirilebilir yapay zeka sistemleri inşa etmek için çalışan bir yapay z... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-04-joint-statement-on-transition-to-post-quantum/) | [Anthropic Newsroom](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) |
| `2026-12-02` | LLMs & Foundation Models | [GoDaddy, OpenAI Daybreak'i Güvenlik Çalışmalarına Nasıl Dahil Ediyor](src/content/news/2026-12-05-how-godaddy-brings-openai-daybreak-into.md) | GoDaddy, kod incelemesini ve güvenlik açığı önceliklendirmesini hızlandırmak, sızma testlerini güçlendirmek ve güve... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-05-how-godaddy-brings-openai-daybreak-into/) | [OpenAI News](https://openai.com/business/customer-stories/godaddy) |
| `2026-12-02` | LLMs & Foundation Models | [Bringing dots to more people in ChatGPT](src/content/news/2026-12-02-bringing-dots-to-more-people-in.md) | Dots are now available with ChatGPT Plus worldwide. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-02-bringing-dots-to-more-people-in/) | [OpenAI News](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt) |
| `2026-12-01` | LLMs & Foundation Models | [OpenAI and AWS expand partnership at re:Invent](src/content/news/2026-12-01-openai-and-aws-expand-partnership-at.md) | OpenAI and AWS are expanding their partnership to help enterprises strengthen cyber defenses and bring AI into prod... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-01-openai-and-aws-expand-partnership-at/) | [OpenAI News](https://openai.com/index/openai-aws-reinvent-2026) |
| `2026-12-01` | Robotics & Hardware | [NVIDIA and AWS Bring Vera Rubin to General Availability on Amazon EC2, Advancing Agentic and Physical AI](src/content/news/2026-12-01-nvidia-and-aws-bring-vera-rubin.md) | Amazon EC2 P7 UltraServers and instances powered by NVIDIA Vera Rubin become generally available, while software in... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-01-nvidia-and-aws-bring-vera-rubin/) | [NVIDIA AI Blog](https://blogs.nvidia.com/blog/aws-vera-rubin-general-availability-amazon-ec2-agentic-physical-ai) |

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
