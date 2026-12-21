<div align="center">

<a href="https://emirfs.github.io/ai-news-hub/"><img src="public/og-image.svg" alt="Neural Pulse — Autonomous AI Newsroom & MCP Server" width="100%" /></a>

# ⚡ Neural Pulse — Autonomous AI Newsroom & MCP Server

**Zero-cost, source-linked AI newsroom, open-source repo radar, static JSON API, and MCP server — running 100% on GitHub Actions & Astro.**

[![Live Site](https://img.shields.io/badge/Live_Site-Neural_Pulse-b91c1c?style=for-the-badge&logo=astro&logoColor=white)](https://emirfs.github.io/ai-news-hub/)
[![CI](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/ci.yml?branch=main&label=CI&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/ci.yml)
[![Deploy Pages](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/deploy-pages.yml?branch=main&label=Pages&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/deploy-pages.yml)
[![Stories](https://img.shields.io/badge/Indexed_Stories-487-111827?style=for-the-badge)](ARCHIVE.md)
[![Official Feeds](https://img.shields.io/badge/Official_Feeds-26-0f766e?style=for-the-badge)](#architecture)
[![MCP Ready](https://img.shields.io/badge/MCP-Server_Ready-ea580c?style=for-the-badge)](#connect-via-mcp-claude-cursor-windsurf)
[![GitHub Stars](https://img.shields.io/github/stars/Emirfs/ai-news-hub?style=for-the-badge&color=f59e0b)](https://github.com/Emirfs/ai-news-hub/stargazers)

[🌐 Live Web App](https://emirfs.github.io/ai-news-hub/) · [📡 RSS Feed](https://emirfs.github.io/ai-news-hub/rss.xml) · [🔌 JSON API](https://emirfs.github.io/ai-news-hub/api/news.json) · [🤖 MCP Server](#connect-via-mcp-claude-cursor-windsurf) · [🚀 Submit Repo](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) · [📚 Full Archive (487)](ARCHIVE.md)

**Language Guides:** [English](README.en.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [中文](README.zh.md) · [Italiano](README.it.md) · [Deutsch](README.de.md)

</div>

---

## ✨ Why Neural Pulse?

- **26 Official Primary Feeds + Community Discovery** — Monitors Anthropic (`/news`, `/research`, `/engineering`), OpenAI, Google DeepMind & Research, Apple ML, Microsoft Research, Meta AI, AWS ML, NVIDIA, Qwen, Hugging Face, Ollama, Together AI, PyTorch, GitHub, Cloudflare, MIT, Stanford SAIL, Berkeley BAIR, arXiv (`cs.AI`, `cs.LG`, `cs.CL`, `cs.RO`), plus Hacker News, Reddit & X/Twitter.
- **Zero Server Cost (`$0/month`)** — Pure Python stdlib pipeline on GitHub Actions + static Astro site on GitHub Pages.
- **Built-in MCP Server & Static JSON API** — Query latest AI news, weekly digests, and trending GitHub repos directly inside Claude Desktop, Cursor, Windsurf, or any AI agent.
- **Open-Source Radar with 7-Day Star Velocity** — Tracks both major AI repos and indie `<500★` hidden gems with rolling 7-day star gains.
- **Fast Newspaper UX** — Light/Dark mode (system-aware), instant `Ctrl+K` search across articles & repos, category/source/date filters, bookmarks, clickable tag & source archives, and 6-language UI.

> **Transparency note:** Every story links directly to its dated original source. Latest indexed date: `2026-12-20` · Source availability does not constitute independent fact-checking.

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
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `★ 217.4k` | `+2212` | Foundation Models | `JavaScript` | Makes your AI agent think like the laziest senior dev in the room. The best code is the co... |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | `★ 325.9k` | `+1691` | Autonomous Agents | `JavaScript` | The agent harness performance optimization system. Skills, instincts, memory, security, an... |
| [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | `★ 298.1k` | `+1543` | Autonomous Agents | `TypeScript` | DeepSeek Harness: Everything is a Plugin. |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `★ 275.0k` | `+1193` | Autonomous Agents | `Python` | The agent that grows with you |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | `★ 222.5k` | `+1161` | Autonomous Agents | `TypeScript` | Firecrawl is the knowledge infrastructure to make your agents smarter. It connects your ag... |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | `★ 234.9k` | `+1093` | Developer Tools | `Rust` | The open source coding agent. |

## 🚀 Emerging AI & Community Launchpad (<500 Stars)

> 💡 **Building an indie AI tool?** [Submit your repository via GitHub Issue](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) to get featured.

| Repository | Stars | Last Commit | Category | Language | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [ariftahab/path-of-assistant](https://github.com/ariftahab/path-of-assistant) | `★ 99` | `2026-12-21` | Local AI | `Python` | Path of Assistant — Open-source, local-first Path of Exile 2 (PoE 2) AI build guide w... |
| [DexForce/EmbodiChain](https://github.com/DexForce/EmbodiChain) | `★ 253` | `2026-12-21` | Embodied AI | `Python` | Generative Simulation and Model Learning for Physical AI |
| [alternbits/awesome-ai-newsletters](https://github.com/alternbits/awesome-ai-newsletters) | `★ 414` | `2026-12-21` | Experimental Agent | `Python` | A curated list of top best AI Related Newsletters and ai agents newsletters |
| [dreamshiftdev/dreamshift](https://github.com/dreamshiftdev/dreamshift) | `★ 290` | `2026-12-21` | Indie Tool | `TypeScript` | Background AI agents with your tools, logins and connectors. They work until done and... |
| [zhangweijp/AgentOrientedTUI](https://github.com/zhangweijp/AgentOrientedTUI) | `★ 286` | `2026-12-21` | Experimental Agent | `TypeScript` | Building Software for AI Agent. |
| [garagon/aguara](https://github.com/garagon/aguara) | `★ 95` | `2026-12-21` | Experimental Agent | `Go` | The open source security engine for AI agent and supply-chain trust.  |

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
| `2026-12-20` | Weekly Digest | 📋 **[Digest]** [Weekly AI Briefing (Week 50): 44 source-linked stories](src/content/news/2026-12-20-weekly-ai-briefing-w50.md) | A categorized digest of 44 AI developments across 3 domains, linked to primary sources. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-20-weekly-ai-briefing-w50/) | Neural Pulse |
| `2026-12-20` | LLMs & Foundation Models | [Unexpected goal drift during use of an internal model outside its approved safety case](src/content/news/2026-12-21-unexpected-goal-drift-during-use-of.md) | On December 19, an incident occurred involving a team of agents powered by EIM1, an experimental internal model. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-21-unexpected-goal-drift-during-use-of/) | [OpenAI News](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case) |
| `2026-12-18` | AI Research | [Staying in the loop: Measuring human oversight of agent-mediated AI research](src/content/news/2026-12-18-staying-in-the-loop-measuring-human.md) | OpenAI is measuring human oversight in AI research by tracking decisions made by Codex during experiment design. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-18-staying-in-the-loop-measuring-human/) | [OpenAI News](https://openai.com/index/human-oversight-of-ai-research) |
| `2026-12-18` | LLMs & Foundation Models | [Qodo reviews code 1.5x as fast with 50% fewer tokens](src/content/news/2026-12-19-qodo-reviews-code-15x-as-fast.md) | GPT-5.6 improves review speed and reduces token usage relative to GPT-5.5, while GPT-6 increases user action on bug... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-19-qodo-reviews-code-15x-as-fast/) | [OpenAI News](https://openai.com/business/customer-stories/qodo) |
| `2026-12-18` | Open Source AI | [PyTorch and vLLM partner with Hugging Face on Xet-optimized container images](src/content/news/2026-12-20-pytorch-and-vllm-partner-with-hugging.md) | PyTorch and vLLM have partnered with Hugging Face to release Xet-optimized container images. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-20-pytorch-and-vllm-partner-with-hugging/) | [PyTorch Blog](https://pytorch.org/blog/pytorch-and-vllm-partner-with-hugging-face-on-xet-optimized-container-images) |
| `2026-12-18` | Open Source AI | [Multi-cluster is where you start, not where you end up](src/content/news/2026-12-20-multi-cluster-is-where-you-start-not.md) | A fine-tuning service operates as multi-cluster from day one using a portable dataplane and a cluster per workload. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-20-multi-cluster-is-where-you-start-not/) | [Together AI](https://www.together.ai/blog/multi-cluster-fine-tuning) |
| `2026-12-18` | AI Research | [Mathematical proof discovery with Gemini](src/content/news/2026-12-20-mathematical-proof-discovery-with-gemini.md) | As AI plays a growing role in mathematical research—increasingly contributing to open problems across the field—we ... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-20-mathematical-proof-discovery-with-gemini/) | [Google Research](https://research.google/blog/mathematical-proof-discovery-with-gemini) |
| `2026-12-18` | LLMs & Foundation Models | [Market beyond your means](src/content/news/2026-12-19-market-beyond-your-means.md) | Users can now leverage ChatGPT for Marketing with a new Marketing plugin. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-19-market-beyond-your-means/) | [OpenAI News](https://openai.com/index/market-beyond-your-means) |
| `2026-12-18` | LLMs & Foundation Models | [Introducing GPT-Live-1.2 with full-duplex video](src/content/news/2026-12-18-introducing-gpt-live-12-with-full-duplex-video.md) | GPT-Live-1.2 brings full-duplex video to ChatGPT and the OpenAI API. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-18-introducing-gpt-live-12-with-full-duplex-video/) | [OpenAI News](https://openai.com/index/introducing-gpt-live-1-2) |
| `2026-12-18` | LLMs & Foundation Models | [How we built Intelligent UI in ChatGPT](src/content/news/2026-12-18-how-we-built-intelligent-ui-in.md) | OpenAI details the creation of Intelligent UI in ChatGPT. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-18-how-we-built-intelligent-ui-in/) | [OpenAI News](https://openai.com/index/how-we-built-intelligent-ui) |
| `2026-12-18` | LLMs & Foundation Models | [How a small wealth firm puts ChatGPT, Codex, and dots to work](src/content/news/2026-12-19-how-a-small-wealth-firm-puts.md) | Abundance Wealth Counselors leverages AI to automate paperwork, build custom tools, and catch issues before they be... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-19-how-a-small-wealth-firm-puts/) | [OpenAI News](https://openai.com/business/customer-stories/abundance-wealth-counselors) |
| `2026-12-18` | LLMs & Foundation Models | [Google’s 2026 year in review: Research breakthroughs for the agentic era](src/content/news/2026-12-19-googles-2026-year-in-review-research.md) | Google reflects on a year of progress in 2026 that transformed how people work, create, and solve problems. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-19-googles-2026-year-in-review-research/) | [Google DeepMind](https://blog.google/innovation-and-ai/technology/ai/2026-google-year-in-review) |
| `2026-12-18` | LLMs & Foundation Models | [From better models to faster inference with Etched](src/content/news/2026-12-18-from-better-models-to-faster-inference.md) | Etched chips successfully sped up inference for OpenAI models. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-18-from-better-models-to-faster-inference/) | [OpenAI News](https://openai.com/index/faster-inference-with-etched) |
| `2026-12-18` | LLMs & Foundation Models | [Expanding our safeguards on AI research](src/content/news/2026-12-19-expanding-our-safeguards-on-ai-research.md) | Anthropic is expanding its AI research safeguards by blocking pretraining research on its next Opus model. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-19-expanding-our-safeguards-on-ai-research/) | [Anthropic Newsroom](https://www.anthropic.com/news/expanding-safeguards-ai-research) |
| `2026-12-18` | Open Source AI | [Capturing a Diffusion Trajectory in a CUDA Graph Inside a Running Speech Service](src/content/news/2026-12-20-capturing-a-diffusion-trajectory-in-a.md) | Integrating torch.cuda.graph into a running speech service where other work runs on different threads presented sig... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-20-capturing-a-diffusion-trajectory-in-a/) | [PyTorch Blog](https://pytorch.org/blog/capturing-a-diffusion-trajectory-in-a-cuda-graph-inside-a-running-speech-service) |
| `2026-12-18` | AI Research | [Beyond the bottleneck: Rapid AI prototyping with Model Specializer](src/content/news/2026-12-20-beyond-the-bottleneck-rapid-ai-prototyping.md) | Google Research has introduced Model Specializer, an experimental autonomous agent research system. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-20-beyond-the-bottleneck-rapid-ai-prototyping/) | [Google Research](https://research.google/blog/beyond-the-bottleneck-rapid-ai-prototyping-with-model-specializer) |
| `2026-12-17` | LLMs & Foundation Models | [Try the new Google Finance app on iOS for real-time market data and instant insights.](src/content/news/2026-12-19-try-the-new-google-finance-app.md) | The new Google Finance app is now available for iOS users. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-19-try-the-new-google-finance-app/) | [Google AI Blog](https://blog.google/products-and-platforms/products/search/google-finance-ios-app) |
| `2026-12-17` | Open Source AI | [PyTorch Foundation Ambassador Community Highlights December 2026](src/content/news/2026-12-20-pytorch-foundation-ambassador-community-highlights-december.md) | PyTorch Foundation Ambassadors are actively uniting global communities to foster learning, knowledge sharing, and c... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-20-pytorch-foundation-ambassador-community-highlights-december/) | [PyTorch Blog](https://pytorch.org/blog/pytorch-foundation-ambassador-community-highlights-december-2026) |
| `2026-12-17` | Open Source AI | [PyTorch 2.16 Release Blog](src/content/news/2026-12-20-pytorch-216-release-blog.md) | PyTorch 2.16 has been officially released, introducing new updates and features. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-20-pytorch-216-release-blog/) | [PyTorch Blog](https://pytorch.org/blog/pytorch-2-16-release-blog) |
| `2026-12-17` | AI Research | [Progress on FlashProve: New features and improved efficiency](src/content/news/2026-12-19-progress-on-flashprove-new-features-and.md) | FlashProve is an open-source research prototype designed to prove that AI provider replies are consistent with comm... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-19-progress-on-flashprove-new-features-and/) | [Anthropic Research](https://www.anthropic.com/research/progress-on-flashprove) |

> 📚 Looking for older coverage? Browse all **487** indexed stories in [ARCHIVE.md](ARCHIVE.md) or search interactively on the [live website](https://emirfs.github.io/ai-news-hub/).

<details>
<summary>🇹🇷 <strong>Türkçe — En Son 20 Haber ve Özetler</strong></summary>

> **Ne İşe Yarar:** Neural Pulse 26 resmî kaynaktan yapay zekâ haberlerini otomatik tarar, kaynak bağlantısıyla yayımlar ve MCP + JSON API sunar. Toplam haber: `487` ([Tam Arşiv](ARCHIVE.md)).

| Tarih | Kategori | Haber Başlığı (.md Dosyası) | Özet | Canlı Okuma | Orijinal Kaynak |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-20` | Weekly Digest | 📋 **[Haftalık Bülten]** [Weekly AI Briefing (Week 50): 44 source-linked stories](src/content/news/2026-12-20-weekly-ai-briefing-w50.md) | A categorized digest of 44 AI developments across 3 domains, linked to primary sources. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-20-weekly-ai-briefing-w50/) | Neural Pulse |
| `2026-12-20` | LLMs & Foundation Models | [Onaylanmış güvenlik durumu dışında kullanım sırasında beklenmeyen hedef kayması](src/content/news/2026-12-21-unexpected-goal-drift-during-use-of.md) | 19 Aralık'ta, harici kullanım için tasarlanmayan deneysel bir iç model olan EIM1 tarafından desteklenen bir ajan ek... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-21-unexpected-goal-drift-during-use-of/) | [OpenAI News](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case) |
| `2026-12-18` | AI Research | [Döngüde kalmak: Ajan aracılı Yapay Zeka araştırmalarında insan denetimini ölçmek](src/content/news/2026-12-18-staying-in-the-loop-measuring-human.md) | OpenAI, Codex'in deney tasarlarken aldığı kararları ve araştırmacıların bunları ne sıklıkla belirleyebildiğini taki... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-18-staying-in-the-loop-measuring-human/) | [OpenAI News](https://openai.com/index/human-oversight-of-ai-research) |
| `2026-12-18` | LLMs & Foundation Models | [Qodo, kodu %50 daha az token ile 1.5 kat daha hızlı inceliyor](src/content/news/2026-12-19-qodo-reviews-code-15x-as-fast.md) | GPT-5.6, GPT-5.5'e kıyasla inceleme hızını artırırken token kullanımını azaltıyor ve GPT-6 kullanıcıların bulgular ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-19-qodo-reviews-code-15x-as-fast/) | [OpenAI News](https://openai.com/business/customer-stories/qodo) |
| `2026-12-18` | Open Source AI | [PyTorch ve vLLM, Xet optimize edilmiş konteyner görüntüleri için Hugging Face ile ortaklık kurdu](src/content/news/2026-12-20-pytorch-and-vllm-partner-with-hugging.md) | PyTorch ve vLLM, Hugging Face ile ortaklaşa Xet optimize edilmiş konteyner kayıt defteri cr.hf.co'yu kullanıma sund... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-20-pytorch-and-vllm-partner-with-hugging/) | [PyTorch Blog](https://pytorch.org/blog/pytorch-and-vllm-partner-with-hugging-face-on-xet-optimized-container-images) |
| `2026-12-18` | Open Source AI | [Çoklu küme başladığınız yerdir, bittiğiniz yer değil](src/content/news/2026-12-20-multi-cluster-is-where-you-start-not.md) | Bir ince ayar hizmetinin ilk günden itibaren çoklu küme olarak nasıl çalıştığı ve taşınabilir bir veri düzlemi ile ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-20-multi-cluster-is-where-you-start-not/) | [Together AI](https://www.together.ai/blog/multi-cluster-fine-tuning) |
| `2026-12-18` | AI Research | [Mathematical proof discovery with Gemini](src/content/news/2026-12-20-mathematical-proof-discovery-with-gemini.md) | As AI plays a growing role in mathematical research—increasingly contributing to open problems across the field—we ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-20-mathematical-proof-discovery-with-gemini/) | [Google Research](https://research.google/blog/mathematical-proof-discovery-with-gemini) |
| `2026-12-18` | LLMs & Foundation Models | [Gücünüzün ötesinde pazar](src/content/news/2026-12-19-market-beyond-your-means.md) | Yeni Pazarlama eklentisi ile müşteri araştırmalarını kampanya özetlerine, e-postalara, reklamlara ve videolara dönü... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-19-market-beyond-your-means/) | [OpenAI News](https://openai.com/index/market-beyond-your-means) |
| `2026-12-18` | LLMs & Foundation Models | [Introducing GPT-Live-1.2 with full-duplex video](src/content/news/2026-12-18-introducing-gpt-live-12-with-full-duplex-video.md) | GPT-Live-1.2 brings full-duplex video to ChatGPT and the OpenAI API. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-18-introducing-gpt-live-12-with-full-duplex-video/) | [OpenAI News](https://openai.com/index/introducing-gpt-live-1-2) |
| `2026-12-18` | LLMs & Foundation Models | [ChatGPT'de Akıllı Arayüzü Nasıl İnşa Ettik](src/content/news/2026-12-18-how-we-built-intelligent-ui-in.md) | OpenAI, yeni bir yanıt formatı, sunucu tarafı derleyici, istemci çalışma zamanı ve platform yerel oluşturucuları ku... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-18-how-we-built-intelligent-ui-in/) | [OpenAI News](https://openai.com/index/how-we-built-intelligent-ui) |
| `2026-12-18` | LLMs & Foundation Models | [How a small wealth firm puts ChatGPT, Codex, and dots to work](src/content/news/2026-12-19-how-a-small-wealth-firm-puts.md) | Abundance Wealth Counselors leverages AI to automate paperwork, build custom tools, and catch issues before they be... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-19-how-a-small-wealth-firm-puts/) | [OpenAI News](https://openai.com/business/customer-stories/abundance-wealth-counselors) |
| `2026-12-18` | LLMs & Foundation Models | [Google'nın 2026 yılı incelemesi: Otonom dönem için araştırma atılımları](src/content/news/2026-12-19-googles-2026-year-in-review-research.md) | Google, insanların çalışma, yaratma ve sorun çözme biçimlerini dönüştüren 2026 yılındaki ilerlemelerini değerlendir... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-19-googles-2026-year-in-review-research/) | [Google DeepMind](https://blog.google/innovation-and-ai/technology/ai/2026-google-year-in-review) |
| `2026-12-18` | LLMs & Foundation Models | [Etched ile Daha Hızlı Çıkarımdan Daha İyi Modellere](src/content/news/2026-12-18-from-better-models-to-faster-inference.md) | OpenAI modelleri Etched çiplerinde çıkarımı hızlandırdı ve 28 saat içinde bir Kimi-K3 çekirdeği optimize edildi. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-18-from-better-models-to-faster-inference/) | [OpenAI News](https://openai.com/index/faster-inference-with-etched) |
| `2026-12-18` | LLMs & Foundation Models | [Yapay zeka araştırmalarında güvenlik önlemlerimizi genişletiyoruz](src/content/news/2026-12-19-expanding-our-safeguards-on-ai-research.md) | Anthropic Sorumlu Ölçeklendirme Sorumlusu Sam McCandlish, şirketin bir sonraki Opus modelindeki ön eğitim araştırma... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-19-expanding-our-safeguards-on-ai-research/) | [Anthropic Newsroom](https://www.anthropic.com/news/expanding-safeguards-ai-research) |
| `2026-12-18` | Open Source AI | [Çalışan Bir Konuşma Servisinin İçinde Bir Difüzyon Yörüngesini CUDA Grafiğinde Yakalamak](src/content/news/2026-12-20-capturing-a-diffusion-trajectory-in-a.md) | Yalıtılmış bir testte kullanımı basit olan torch.cuda.graph, diğer işlerin farklı iş parçacıklarında çalıştığı bir ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-20-capturing-a-diffusion-trajectory-in-a/) | [PyTorch Blog](https://pytorch.org/blog/capturing-a-diffusion-trajectory-in-a-cuda-graph-inside-a-running-speech-service) |
| `2026-12-18` | AI Research | [Model Specializer ile Hızlı Yapay Zeka Prototiplemesi](src/content/news/2026-12-20-beyond-the-bottleneck-rapid-ai-prototyping.md) | Google Research, alan uzmanlarının kendi verileriyle LLM'leri uyarlamasını sağlayan deneysel bir otonom ajan sistem... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-20-beyond-the-bottleneck-rapid-ai-prototyping/) | [Google Research](https://research.google/blog/beyond-the-bottleneck-rapid-ai-prototyping-with-model-specializer) |
| `2026-12-17` | LLMs & Foundation Models | [Yeni Google Finance uygulaması iOS için çıktı](src/content/news/2026-12-19-try-the-new-google-finance-app.md) | Yeni Google Finance uygulaması artık iOS'ta mevcut. Gerçek zamanlı piyasa verileriyle portföyleri takip edin ve anı... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-19-try-the-new-google-finance-app/) | [Google AI Blog](https://blog.google/products-and-platforms/products/search/google-finance-ios-app) |
| `2026-12-17` | Open Source AI | [PyTorch Vakfı Elçi Topluluğu Aralık 2026 Öne Çıkanları](src/content/news/2026-12-20-pytorch-foundation-ambassador-community-highlights-december.md) | PyTorch Vakfı Elçileri, açık kaynaklı yapay zeka ekosistemine katkıda bulunmak ve öğrenmek amacıyla küresel toplulu... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-20-pytorch-foundation-ambassador-community-highlights-december/) | [PyTorch Blog](https://pytorch.org/blog/pytorch-foundation-ambassador-community-highlights-december-2026) |
| `2026-12-17` | Open Source AI | [PyTorch 2.16 Sürüm Blogu](src/content/news/2026-12-20-pytorch-216-release-blog.md) | PyTorch 2.16 sürümü, torch.distributed._transport içinde Mooncake desteği ve yeni bir Mooncake arka ucu ile birlikt... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-20-pytorch-216-release-blog/) | [PyTorch Blog](https://pytorch.org/blog/pytorch-2-16-release-blog) |
| `2026-12-17` | AI Research | [FlashProve'da İlerleme: Yeni özellikler ve artırılmış verimlilik](src/content/news/2026-12-19-progress-on-flashprove-new-features-and.md) | FlashProve, yapay zeka sağlayıcılarının yanıtlarının taahhüt edilen modelle tutarlı olduğunu kanıtlayan açık kaynak... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-19-progress-on-flashprove-new-features-and/) | [Anthropic Research](https://www.anthropic.com/research/progress-on-flashprove) |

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
