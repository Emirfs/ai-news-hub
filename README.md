<div align="center">

<a href="https://emirfs.github.io/ai-news-hub/"><img src="public/og-image.svg" alt="Neural Pulse — Autonomous AI Newsroom & MCP Server" width="100%" /></a>

# ⚡ Neural Pulse — Autonomous AI Newsroom & MCP Server

**Zero-cost, source-linked AI newsroom, open-source repo radar, static JSON API, and MCP server — running 100% on GitHub Actions & Astro.**

[![Live Site](https://img.shields.io/badge/Live_Site-Neural_Pulse-b91c1c?style=for-the-badge&logo=astro&logoColor=white)](https://emirfs.github.io/ai-news-hub/)
[![CI](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/ci.yml?branch=main&label=CI&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/ci.yml)
[![Deploy Pages](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/deploy-pages.yml?branch=main&label=Pages&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/deploy-pages.yml)
[![Stories](https://img.shields.io/badge/Indexed_Stories-433-111827?style=for-the-badge)](ARCHIVE.md)
[![Official Feeds](https://img.shields.io/badge/Official_Feeds-26-0f766e?style=for-the-badge)](#architecture)
[![MCP Ready](https://img.shields.io/badge/MCP-Server_Ready-ea580c?style=for-the-badge)](#connect-via-mcp-claude-cursor-windsurf)
[![GitHub Stars](https://img.shields.io/github/stars/Emirfs/ai-news-hub?style=for-the-badge&color=f59e0b)](https://github.com/Emirfs/ai-news-hub/stargazers)

[🌐 Live Web App](https://emirfs.github.io/ai-news-hub/) · [📡 RSS Feed](https://emirfs.github.io/ai-news-hub/rss.xml) · [🔌 JSON API](https://emirfs.github.io/ai-news-hub/api/news.json) · [🤖 MCP Server](#connect-via-mcp-claude-cursor-windsurf) · [🚀 Submit Repo](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) · [📚 Full Archive (433)](ARCHIVE.md)

**Language Guides:** [English](README.en.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [中文](README.zh.md) · [Italiano](README.it.md) · [Deutsch](README.de.md)

</div>

---

## ✨ Why Neural Pulse?

- **26 Official Primary Feeds + Community Discovery** — Monitors Anthropic (`/news`, `/research`, `/engineering`), OpenAI, Google DeepMind & Research, Apple ML, Microsoft Research, Meta AI, AWS ML, NVIDIA, Qwen, Hugging Face, Ollama, Together AI, PyTorch, GitHub, Cloudflare, MIT, Stanford SAIL, Berkeley BAIR, arXiv (`cs.AI`, `cs.LG`, `cs.CL`, `cs.RO`), plus Hacker News, Reddit & X/Twitter.
- **Zero Server Cost (`$0/month`)** — Pure Python stdlib pipeline on GitHub Actions + static Astro site on GitHub Pages.
- **Built-in MCP Server & Static JSON API** — Query latest AI news, weekly digests, and trending GitHub repos directly inside Claude Desktop, Cursor, Windsurf, or any AI agent.
- **Open-Source Radar with 7-Day Star Velocity** — Tracks both major AI repos and indie `<500★` hidden gems with rolling 7-day star gains.
- **Fast Newspaper UX** — Light/Dark mode (system-aware), instant `Ctrl+K` search across articles & repos, category/source/date filters, bookmarks, clickable tag & source archives, and 6-language UI.

> **Transparency note:** Every story links directly to its dated original source. Latest indexed date: `2026-12-11` · Source availability does not constitute independent fact-checking.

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
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | `★ 321.3k` | `+3420` | Autonomous Agents | `JavaScript` | The agent harness performance optimization system. Skills, instincts, memory, security, an... |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `★ 209.2k` | `+3067` | Foundation Models | `JavaScript` | Makes your AI agent think like the laziest senior dev in the room. The best code is the co... |
| [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | `★ 293.6k` | `+1822` | Autonomous Agents | `TypeScript` | DeepSeek Harness: Everything is a Plugin. |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `★ 270.7k` | `+1808` | Autonomous Agents | `Python` | The agent that grows with you |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | `★ 219.4k` | `+1696` | Autonomous Agents | `TypeScript` | Firecrawl is the knowledge infrastructure to make your agents smarter. It connects your ag... |
| [koala73/worldmonitor](https://github.com/koala73/worldmonitor) | `★ 92.9k` | `+1289` | MCP Ecosystem | `TypeScript` | Open-source real-time global intelligence dashboard, REST API, and MCP server — live geopo... |

## 🚀 Emerging AI & Community Launchpad (<500 Stars)

> 💡 **Building an indie AI tool?** [Submit your repository via GitHub Issue](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) to get featured.

| Repository | Stars | Last Commit | Category | Language | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [ShuaixinHuang/awesome-robotics](https://github.com/ShuaixinHuang/awesome-robotics) | `★ 14` | `2026-12-11` | Embodied AI | `Python` | 🤖 A curated collection of robotics and embodied AI resources, covering VLA models, hu... |
| [agentclientprotocol/registry](https://github.com/agentclientprotocol/registry) | `★ 498` | `2026-12-11` | Experimental Agent | `Python` | Registry of agents implementing the Agent Client Protocol (ACP) |
| [initMAX/zabbix-mcp-server](https://github.com/initMAX/zabbix-mcp-server) | `★ 261` | `2026-12-11` | Indie Tool | `Python` | MCP server for the complete Zabbix API - 256 tools, Zabbix 5.0 to 8.0, multi-server, ... |
| [daniel3303/Equibles](https://github.com/daniel3303/Equibles) | `★ 258` | `2026-12-11` | Indie Tool | `C#` | Self-hosted, open-source financial data MCP server for AI agents — SEC filings, XBRL ... |
| [DexForce/EmbodiChain](https://github.com/DexForce/EmbodiChain) | `★ 247` | `2026-12-11` | Embodied AI | `Python` | Generative Simulation and Model Learning for Physical AI |
| [hivecommons/hive](https://github.com/hivecommons/hive) | `★ 102` | `2026-12-11` | Experimental Agent | `Go` | AI agent orchestration for open and closed source — a fully customizable fleet of AI ... |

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
| `2026-12-11` | LLMs & Foundation Models | [How Mozilla used GPT-6 Cyber to find 146 Firefox bugs](src/content/news/2026-12-11-how-mozilla-used-gpt-6-cyber-to.md) | Mozilla utilized GPT-6 Cyber to discover 146 Firefox bugs during approximately three weeks of testing. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-11-how-mozilla-used-gpt-6-cyber-to/) | [OpenAI News](https://openai.com/business/customer-stories/mozilla-firefox-security) |
| `2026-12-10` | LLMs & Foundation Models | [Updating the alignment and AI R&D risk assessments from our August Risk Report](src/content/news/2026-12-11-updating-the-alignment-and-ai-rd.md) | The organization published two updates to its August 2026 Risk Report. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-11-updating-the-alignment-and-ai-rd/) | [Anthropic Newsroom](https://www.anthropic.com/news/risk-report-updates) |
| `2026-12-10` | AI Research | [Understanding the acceleration in AI capabilities](src/content/news/2026-12-13-understanding-the-acceleration-in-ai-capabilities.md) | This article explores the circumstances that could cause the acceleration of artificial intelligence progress to co... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-13-understanding-the-acceleration-in-ai-capabilities/) | [Anthropic Research](https://www.anthropic.com/research/acceleration-in-ai-capabilities) |
| `2026-12-10` | LLMs & Foundation Models | [These organizations are applying AI to climate and nature solutions](src/content/news/2026-12-13-these-organizations-are-applying-ai-to.md) | Sixteen Asia-Pacific teams showcased climate and nature tools at the Google DeepMind Demo Day. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-13-these-organizations-are-applying-ai-to/) | [Google DeepMind](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/ai-planet-accelerator-demo-day-2026) |
| `2026-12-10` | AI Research | [Reconstructing molecular structures with AI](src/content/news/2026-12-12-reconstructing-molecular-structures-with-ai.md) | OpenAI and Ligo Biosciences created CryoAnalysisBench to evaluate artificial intelligence using 100 cryo-EM tasks. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-12-reconstructing-molecular-structures-with-ai/) | [OpenAI News](https://openai.com/index/reconstructing-molecular-structures-with-ai) |
| `2026-12-10` | LLMs & Foundation Models | [Investing in San Francisco](src/content/news/2026-12-11-investing-in-san-francisco.md) | OpenAI is committing up to $100 million in loans to the Housing Accelerator Fund. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-11-investing-in-san-francisco/) | [OpenAI News](https://openai.com/index/investing-in-san-francisco-housing) |
| `2026-12-10` | LLMs & Foundation Models | [Honoring human rights defenders](src/content/news/2026-12-11-honoring-human-rights-defenders.md) | On Human Rights Day, OpenAI has shared resources for human rights defenders using artificial intelligence. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-11-honoring-human-rights-defenders/) | [OpenAI News](https://openai.com/index/honoring-human-rights-defenders) |
| `2026-12-10` | LLMs & Foundation Models | [Additional privacy information for Australian users](src/content/news/2026-12-12-additional-privacy-information-for-australian-users.md) | Learn what personal information OpenAI’s computer programs may use to manage accounts and personalise services for ... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-12-additional-privacy-information-for-australian-users/) | [OpenAI News](https://openai.com/policies/au-privacy-information) |
| `2026-12-09` | LLMs & Foundation Models | [Try your Google AI Ultra plan in eligible coding agents](src/content/news/2026-12-13-try-your-google-ai-ultra-plan.md) | Users can now utilize their Google AI Ultra plan with Gemini 4 in various eligible coding agents. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-13-try-your-google-ai-ultra-plan/) | [Google DeepMind](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents) |
| `2026-12-09` | AI Research | [The political economy of multi-agent governance](src/content/news/2026-12-10-the-political-economy-of-multi-agent-governance.md) | Groups of AI agents can experience collective failure even when individual agents act sensibly. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-10-the-political-economy-of-multi-agent-governance/) | [Anthropic Research](https://www.anthropic.com/research/multi-agent-governance) |
| `2026-12-09` | LLMs & Foundation Models | [OpenAI and Moonshot partner to introduce earlier interventions to help prevent violence-related harm](src/content/news/2026-12-09-openai-and-moonshot-partner-to-introduce.md) | OpenAI and Moonshot are partnering to introduce earlier interventions aimed at preventing violence-related harm. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-09-openai-and-moonshot-partner-to-introduce/) | [OpenAI News](https://openai.com/index/violence-interventions-in-chatgpt) |
| `2026-12-09` | LLMs & Foundation Models | [How much water and electricity does AI use?](src/content/news/2026-12-10-how-much-water-and-electricity-does.md) | New research estimates the energy, water, and emissions consumed to answer queries for ChatGPT and Codex. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-10-how-much-water-and-electricity-does/) | [OpenAI News](https://openai.com/index/how-much-water-and-electricity-does-ai-use) |
| `2026-12-09` | LLMs & Foundation Models | [How Mazda and OpenAI are rethinking automotive design with Astra](src/content/news/2026-12-09-how-mazda-and-openai-are-rethinking.md) | Mazda and OpenAI are exploring the use of AI agents for automotive design. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-09-how-mazda-and-openai-are-rethinking/) | [OpenAI News](https://openai.com/index/mazda-openai-automotive-design-astra) |
| `2026-12-09` | LLMs & Foundation Models | [Google DeepMind and Cancer Research UK are launching a new fellowship for data science.](src/content/news/2026-12-13-google-deepmind-and-cancer-research-uk.md) | Google DeepMind and Cancer Research UK are launching a new fellowship focused on data science. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-13-google-deepmind-and-cancer-research-uk/) | [Google DeepMind](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cancer-research-uk-fellowship) |
| `2026-12-08` | AI Research | [Using Claude to find a new dwarf planet candidate in public telescope data](src/content/news/2026-12-09-using-claude-to-find-a-new.md) | Claude searched public telescope archives and found a bright new dwarf planet candidate beyond Neptune, the same ob... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-09-using-claude-to-find-a-new/) | [Anthropic Research](https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data) |
| `2026-12-08` | LLMs & Foundation Models | [Scaling a coordinated response to critical vulnerabilities](src/content/news/2026-12-09-scaling-a-coordinated-response-to-critical.md) | OpenAI utilizes Codex to coordinate vulnerability responses and assess risks across various software products. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-09-scaling-a-coordinated-response-to-critical/) | [OpenAI News](https://openai.com/index/vulnerability-response-with-ai) |
| `2026-12-08` | LLMs & Foundation Models | [Perplexity builds and secures AI search with Codex and Daybreak](src/content/news/2026-12-08-perplexity-builds-and-secures-ai-search.md) | Perplexity users are completing complex tasks using GPT-6 Astra and GPT-6 Sol. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-08-perplexity-builds-and-secures-ai-search/) | [OpenAI News](https://openai.com/business/customer-stories/perplexity-builds-and-secures-codex) |
| `2026-12-08` | LLMs & Foundation Models | [Millennium expands access to OpenAI models and expertise](src/content/news/2026-12-08-millennium-expands-access-to-openai-models.md) | Millennium is expanding its access to ChatGPT and Codex through a multiyear agreement. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-08-millennium-expands-access-to-openai-models/) | [OpenAI News](https://openai.com/index/millennium-expands-openai-access) |
| `2026-12-07` | LLMs & Foundation Models | [Join Google and Kaggle’s new AI Evaluation Intensive](src/content/news/2026-12-07-join-google-and-kaggles-new-ai.md) | Google is launching a new 5-Day AI Evaluation Intensive course in collaboration with Kaggle. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-07-join-google-and-kaggles-new-ai/) | [Google DeepMind](https://blog.google/innovation-and-ai/technology/developers-tools/kaggle-ai-evaluation-intensive-course-january-2027) |
| `2026-12-07` | AI Research | [Can coding agents accelerate social science?](src/content/news/2026-12-07-can-coding-agents-accelerate-social-science.md) | Researchers randomly provided 400 social scientists with access to Claude Code to observe its effects on their work... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-07-can-coding-agents-accelerate-social-science/) | [Anthropic Research](https://www.anthropic.com/research/social-science-rct) |

> 📚 Looking for older coverage? Browse all **433** indexed stories in [ARCHIVE.md](ARCHIVE.md) or search interactively on the [live website](https://emirfs.github.io/ai-news-hub/).

<details>
<summary>🇹🇷 <strong>Türkçe — En Son 20 Haber ve Özetler</strong></summary>

> **Ne İşe Yarar:** Neural Pulse 26 resmî kaynaktan yapay zekâ haberlerini otomatik tarar, kaynak bağlantısıyla yayımlar ve MCP + JSON API sunar. Toplam haber: `433` ([Tam Arşiv](ARCHIVE.md)).

| Tarih | Kategori | Haber Başlığı (.md Dosyası) | Özet | Canlı Okuma | Orijinal Kaynak |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-11` | LLMs & Foundation Models | [Mozilla, 146 Firefox Hatasını Bulmak İçin GPT-6 Cyber'ı Nasıl Kullandı](src/content/news/2026-12-11-how-mozilla-used-gpt-6-cyber-to.md) | Mozilla, GPT-6 Cyber ile yaptığı yaklaşık üç haftalık test süresince 146 Firefox hatası bulduğunu bildirdi. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-11-how-mozilla-used-gpt-6-cyber-to/) | [OpenAI News](https://openai.com/business/customer-stories/mozilla-firefox-security) |
| `2026-12-10` | LLMs & Foundation Models | [Ağustos Risk Raporu'ndaki hizalama ve yapay zeka Ar-Ge risk değerlendirmelerinin güncellenmesi](src/content/news/2026-12-11-updating-the-alignment-and-ai-rd.md) | Ağustos 2026 Risk Raporu için hizalama ve otomatik yapay zeka araştırma ve geliştirmesinden kaynaklanan felaket ris... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-11-updating-the-alignment-and-ai-rd/) | [Anthropic Newsroom](https://www.anthropic.com/news/risk-report-updates) |
| `2026-12-10` | AI Research | [Yapay zeka yeteneklerindeki ivmelenmeyi anlamak](src/content/news/2026-12-13-understanding-the-acceleration-in-ai-capabilities.md) | Yapay zeka gelişimindeki ivmelenmenin hangi koşullar altında devam etmesi gerektiği ve bu durumun dünyayı nereye gö... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-13-understanding-the-acceleration-in-ai-capabilities/) | [Anthropic Research](https://www.anthropic.com/research/acceleration-in-ai-capabilities) |
| `2026-12-10` | LLMs & Foundation Models | [These organizations are applying AI to climate and nature solutions](src/content/news/2026-12-13-these-organizations-are-applying-ai-to.md) | Sixteen Asia-Pacific teams showcased climate and nature tools at the Google DeepMind Demo Day. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-13-these-organizations-are-applying-ai-to/) | [Google DeepMind](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/ai-planet-accelerator-demo-day-2026) |
| `2026-12-10` | AI Research | [Yapay zeka ile moleküler yapıların yeniden oluşturulması](src/content/news/2026-12-12-reconstructing-molecular-structures-with-ai.md) | OpenAI ve Ligo Biosciences, 100 kriyoelektron mikroskopi görevi üzerinde yapay zekayı test etmek için CryoAnalysisB... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-12-reconstructing-molecular-structures-with-ai/) | [OpenAI News](https://openai.com/index/reconstructing-molecular-structures-with-ai) |
| `2026-12-10` | LLMs & Foundation Models | [San Francisco'ya Yatırım](src/content/news/2026-12-11-investing-in-san-francisco.md) | OpenAI, Konut Hızlandırıcı Fonu'na 100 milyon dolara kadar kredi taahhüdünde bulunuyor. Amaç, San Francisco'daki du... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-11-investing-in-san-francisco/) | [OpenAI News](https://openai.com/index/investing-in-san-francisco-housing) |
| `2026-12-10` | LLMs & Foundation Models | [İnsan hakları savunucuları onurlandırılıyor](src/content/news/2026-12-11-honoring-human-rights-defenders.md) | İnsan Hakları Günü'nde OpenAI, yapay zeka kullanan insan hakları savunucuları için kaynaklar paylaştı. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-11-honoring-human-rights-defenders/) | [OpenAI News](https://openai.com/index/honoring-human-rights-defenders) |
| `2026-12-10` | LLMs & Foundation Models | [Additional privacy information for Australian users](src/content/news/2026-12-12-additional-privacy-information-for-australian-users.md) | Learn what personal information OpenAI’s computer programs may use to manage accounts and personalise services for ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-12-additional-privacy-information-for-australian-users/) | [OpenAI News](https://openai.com/policies/au-privacy-information) |
| `2026-12-09` | LLMs & Foundation Models | [Uygun kodlama ajanlarında Google AI Ultra planınızı deneyin](src/content/news/2026-12-13-try-your-google-ai-ultra-plan.md) | Google AI Ultra planınızı Amp, Vercel'den fx, Hermes Agent, omp, OpenClaw, OpenCode ve Pi'de Gemini 4 ile kullanabi... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-13-try-your-google-ai-ultra-plan/) | [Google DeepMind](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents) |
| `2026-12-09` | AI Research | [Çok ajanlı yönetişimin politik ekonomisi](src/content/news/2026-12-10-the-political-economy-of-multi-agent-governance.md) | Yapay zeka ajan grupları, bireysel olarak mantıklı hareket etseler bile birlikte başarısız olabilirler. Araştırmacı... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-10-the-political-economy-of-multi-agent-governance/) | [Anthropic Research](https://www.anthropic.com/research/multi-agent-governance) |
| `2026-12-09` | LLMs & Foundation Models | [OpenAI ve Moonshot, şiddetle ilgili zararları önlemeye yardımcı olmak için erken müdahaleler sunmak üzere ortaklık kurdu](src/content/news/2026-12-09-openai-and-moonshot-partner-to-introduce.md) | OpenAI ve Moonshot, şiddetle ilgili zararları önlemeye yardımcı olmak için ChatGPT güvenlik önlemlerini sohbet içi ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-09-openai-and-moonshot-partner-to-introduce/) | [OpenAI News](https://openai.com/index/violence-interventions-in-chatgpt) |
| `2026-12-09` | LLMs & Foundation Models | [Yapay zeka ne kadar su ve elektrik kullanıyor?](src/content/news/2026-12-10-how-much-water-and-electricity-does.md) | Yeni araştırmalar, ChatGPT ve Codex sorgularını yanıtlamak için kullanılan enerjiyi, suyu ve emisyonları tahmin edi... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-10-how-much-water-and-electricity-does/) | [OpenAI News](https://openai.com/index/how-much-water-and-electricity-does-ai-use) |
| `2026-12-09` | LLMs & Foundation Models | [Mazda ve OpenAI Astra ile Otomotiv Tasarımını Yeniden Düşünüyor](src/content/news/2026-12-09-how-mazda-and-openai-are-rethinking.md) | Mazda ve OpenAI, otomotiv tasarımı için yapay zeka ajanlarını araştırıyor. Çarpışma bileşenlerini test etmek ve aer... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-09-how-mazda-and-openai-are-rethinking/) | [OpenAI News](https://openai.com/index/mazda-openai-automotive-design-astra) |
| `2026-12-09` | LLMs & Foundation Models | [Google DeepMind ve Cancer Research UK Veri Bilimi Bursu Başlatıyor](src/content/news/2026-12-13-google-deepmind-and-cancer-research-uk.md) | Google DeepMind ve Cancer Research UK, kanser araştırmalarında kullanılacak ajansal yapay zeka araçları geliştirmek... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-13-google-deepmind-and-cancer-research-uk/) | [Google DeepMind](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cancer-research-uk-fellowship) |
| `2026-12-08` | AI Research | [Using Claude to find a new dwarf planet candidate in public telescope data](src/content/news/2026-12-09-using-claude-to-find-a-new.md) | Claude searched public telescope archives and found a bright new dwarf planet candidate beyond Neptune, the same ob... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-09-using-claude-to-find-a-new/) | [Anthropic Research](https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data) |
| `2026-12-08` | LLMs & Foundation Models | [Kritik zafiyetlere karşı koordine edilmiş bir yanıtın ölçeklendirilmesi](src/content/news/2026-12-09-scaling-a-coordinated-response-to-critical.md) | OpenAI'ın zafiyet yanıtını koordine etmek, yazılım ürünlerindeki riskleri değerlendirmek ve yamalar çıkmadan önce s... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-09-scaling-a-coordinated-response-to-critical/) | [OpenAI News](https://openai.com/index/vulnerability-response-with-ai) |
| `2026-12-08` | LLMs & Foundation Models | [Perplexity, Codex ve Daybreak ile Yapay Zeka Aramasını Geliştiriyor ve Güvenceye Alıyor](src/content/news/2026-12-08-perplexity-builds-and-secures-ai-search.md) | Perplexity kullanıcıları GPT-6 Astra ve GPT-6 Sol ile karmaşık görevleri tamamlarken, mühendisler Codex ve Daybreak... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-08-perplexity-builds-and-secures-ai-search/) | [OpenAI News](https://openai.com/business/customer-stories/perplexity-builds-and-secures-codex) |
| `2026-12-08` | LLMs & Foundation Models | [Millennium, OpenAI modellerine ve uzmanlığına erişimi genişletiyor](src/content/news/2026-12-08-millennium-expands-access-to-openai-models.md) | Millennium, çok yıllı bir anlaşma kapsamında ChatGPT ve Codex erişimini genişletiyor. OpenAI mühendisleri yatırım ş... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-08-millennium-expands-access-to-openai-models/) | [OpenAI News](https://openai.com/index/millennium-expands-openai-access) |
| `2026-12-07` | LLMs & Foundation Models | [Google ve Kaggle'ın Yeni Yapay Zeka Değerlendirme Yoğun Eğitim Programına Katılın](src/content/news/2026-12-07-join-google-and-kaggles-new-ai.md) | Google, Kaggle ile birlikte yeni bir 5 Günlük Yapay Zeka Değerlendirme Yoğun Kursu başlatıyor ve kayıtlar şu anda a... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-07-join-google-and-kaggles-new-ai/) | [Google DeepMind](https://blog.google/innovation-and-ai/technology/developers-tools/kaggle-ai-evaluation-intensive-course-january-2027) |
| `2026-12-07` | AI Research | [Kodlama ajanları sosyal bilimi hızlandırabilir mi?](src/content/news/2026-12-07-can-coding-agents-accelerate-social-science.md) | Rastgele seçilen 400 sosyal bilimciye Claude Code erişimi verilmiş ve altı ay sonunda kontrol grubuna kıyasla %14 d... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-07-can-coding-agents-accelerate-social-science/) | [Anthropic Research](https://www.anthropic.com/research/social-science-rct) |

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
