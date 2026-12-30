<div align="center">

<a href="https://emirfs.github.io/ai-news-hub/"><img src="public/og-image.svg" alt="Neural Pulse — Autonomous AI Newsroom & MCP Server" width="100%" /></a>

# ⚡ Neural Pulse — Autonomous AI Newsroom & MCP Server

**Zero-cost, source-linked AI newsroom, open-source repo radar, static JSON API, and MCP server — running 100% on GitHub Actions & Astro.**

[![Live Site](https://img.shields.io/badge/Live_Site-Neural_Pulse-b91c1c?style=for-the-badge&logo=astro&logoColor=white)](https://emirfs.github.io/ai-news-hub/)
[![CI](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/ci.yml?branch=main&label=CI&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/ci.yml)
[![Deploy Pages](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/deploy-pages.yml?branch=main&label=Pages&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/deploy-pages.yml)
[![Stories](https://img.shields.io/badge/Indexed_Stories-542-111827?style=for-the-badge)](ARCHIVE.md)
[![Official Feeds](https://img.shields.io/badge/Official_Feeds-26-0f766e?style=for-the-badge)](#architecture)
[![MCP Ready](https://img.shields.io/badge/MCP-Server_Ready-ea580c?style=for-the-badge)](#connect-via-mcp-claude-cursor-windsurf)
[![GitHub Stars](https://img.shields.io/github/stars/Emirfs/ai-news-hub?style=for-the-badge&color=f59e0b)](https://github.com/Emirfs/ai-news-hub/stargazers)

[🌐 Live Web App](https://emirfs.github.io/ai-news-hub/) · [📡 RSS Feed](https://emirfs.github.io/ai-news-hub/rss.xml) · [🔌 JSON API](https://emirfs.github.io/ai-news-hub/api/news.json) · [🤖 MCP Server](#connect-via-mcp-claude-cursor-windsurf) · [🚀 Submit Repo](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) · [📚 Full Archive (542)](ARCHIVE.md)

**Language Guides:** [English](README.en.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [中文](README.zh.md) · [Italiano](README.it.md) · [Deutsch](README.de.md)

</div>

---

## ✨ Why Neural Pulse?

- **26 Official Primary Feeds + Community Discovery** — Monitors Anthropic (`/news`, `/research`, `/engineering`), OpenAI, Google DeepMind & Research, Apple ML, Microsoft Research, Meta AI, AWS ML, NVIDIA, Qwen, Hugging Face, Ollama, Together AI, PyTorch, GitHub, Cloudflare, MIT, Stanford SAIL, Berkeley BAIR, arXiv (`cs.AI`, `cs.LG`, `cs.CL`, `cs.RO`), plus Hacker News, Reddit & X/Twitter.
- **Zero Server Cost (`$0/month`)** — Pure Python stdlib pipeline on GitHub Actions + static Astro site on GitHub Pages.
- **Built-in MCP Server & Static JSON API** — Query latest AI news, weekly digests, and trending GitHub repos directly inside Claude Desktop, Cursor, Windsurf, or any AI agent.
- **Open-Source Radar with 7-Day Star Velocity** — Tracks both major AI repos and indie `<500★` hidden gems with rolling 7-day star gains.
- **Fast Newspaper UX** — Light/Dark mode (system-aware), instant `Ctrl+K` search across articles & repos, category/source/date filters, bookmarks, clickable tag & source archives, and 6-language UI.

> **Transparency note:** Every story links directly to its dated original source. Latest indexed date: `2026-12-29` · Source availability does not constitute independent fact-checking.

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
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | `★ 331.7k` | `+2818` | Autonomous Agents | `JavaScript` | The agent harness performance optimization system. Skills, instincts, memory, security, an... |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `★ 221.9k` | `+2178` | Foundation Models | `JavaScript` | Makes your AI agent think like the laziest senior dev in the room. The best code is the co... |
| [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | `★ 302.4k` | `+2020` | Autonomous Agents | `TypeScript` | DeepSeek Harness: Everything is a Plugin. |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | `★ 225.5k` | `+1504` | Autonomous Agents | `TypeScript` | Firecrawl is the knowledge infrastructure to make your agents smarter. It connects your ag... |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | `★ 237.6k` | `+1306` | Developer Tools | `Rust` | The open source coding agent. |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `★ 277.5k` | `+1282` | Autonomous Agents | `Python` | The agent that grows with you |

## 🚀 Emerging AI & Community Launchpad (<500 Stars)

> 💡 **Building an indie AI tool?** [Submit your repository via GitHub Issue](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) to get featured.

| Repository | Stars | Last Commit | Category | Language | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [llm4s/llm4s](https://github.com/llm4s/llm4s) | `★ 302` | `2026-12-30` | Indie Tool | `Scala` | Scala 3 and JVM toolkit for LLM applications: one client for OpenAI, Anthropic, Gemin... |
| [hivecommons/hive](https://github.com/hivecommons/hive) | `★ 110` | `2026-12-30` | Experimental Agent | `Go` | AI agent orchestration for open and closed source — a fully customizable fleet of AI ... |
| [Changan-Su/Forsion](https://github.com/Changan-Su/Forsion) | `★ 243` | `2026-12-30` | Local AI | `TypeScript` | Forsion is All You Need. A local-first second-brain workbench: your files on one desk... |
| [mstar-project/mstar](https://github.com/mstar-project/mstar) | `★ 136` | `2026-12-30` | Embodied AI | `Python` | A high-performance, universal serving framework for any-to-any models.  |
| [jentic/jentic-public-apis](https://github.com/jentic/jentic-public-apis) | `★ 280` | `2026-12-30` | Experimental Agent | `Python` | Directory of OpenAPI specifications for thousands of public APIs. Every API is machin... |
| [armpro24-blip/cad-cae-copilot](https://github.com/armpro24-blip/cad-cae-copilot) | `★ 118` | `2026-12-30` | Experimental Agent | `Python` | CAD/CAE Copilot — an AI-native CAD/CAE/CAX workbench for AI agents. Text-to-CAD, text... |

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
| `2026-12-29` | LLMs & Foundation Models | [The latest AI news we announced in December 2026](src/content/news/2026-12-29-the-latest-ai-news-we-announced.md) | Google announced its December 2026 AI news featuring the new Gemini Helium model and Gemini Titanium cyber defense. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-29-the-latest-ai-news-we-announced/) | [Google AI Blog](https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-december-2026) |
| `2026-12-29` | Industry & Startups | [Reuse Layer: What compounds when AI engineers leave the room](src/content/news/2026-12-30-reuse-layer-what-compounds-when-ai.md) | When forward-deployed AI engineers leave, the custom prompts, pipelines, and reviews they tuned often leave with th... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-30-reuse-layer-what-compounds-when-ai/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/reuse-layer-what-compounds-when-ai-engineers-leave-the-room) |
| `2026-12-29` | Open Source AI | [From Atomic Contention to 100x Speedups: Redesigning PyTorch’s index_select Backward on AMD GPUs](src/content/news/2026-12-30-from-atomic-contention-to-100x-speedups.md) | Meta and AMD contributors redesigned PyTorch's index_select backward path on AMD GPUs to eliminate severe atomic-ad... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-30-from-atomic-contention-to-100x-speedups/) | [PyTorch Blog](https://pytorch.org/blog/from-atomic-contention-to-100x-speedups-redesigning-pytorchs-index_select-backward-on-amd-gpus) |
| `2026-12-29` | LLMs & Foundation Models | [Compositional Gender Associations in Language Models](src/content/news/2026-12-29-compositional-gender-associations-in-language-models.md) | Gender association audits usually score cues in isolation, although the association expressed by a language model m... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-29-compositional-gender-associations-in-language-models/) | [arXiv (cs.CL)](https://arxiv.org/abs/2612.41493) |
| `2026-12-29` | LLMs & Foundation Models | [AutoResearch-SQL: Evaluating LLM Agents for Text-to-SQL Model Improvement](src/content/news/2026-12-29-autoresearch-sql-evaluating-llm-agents-for-text-to-sql.md) | AutoResearch-SQL is introduced to study how LLM agents make decisions when improving text-to-SQL models. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-29-autoresearch-sql-evaluating-llm-agents-for-text-to-sql/) | [arXiv (cs.CL)](https://arxiv.org/abs/2612.41495) |
| `2026-12-29` | LLMs & Foundation Models | [60 of our biggest announcements in 2026](src/content/news/2026-12-29-60-of-our-biggest-announcements-in.md) | Google has published a month-by-month timeline detailing 60 of its top AI launches for the year 2026. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-29-60-of-our-biggest-announcements-in/) | [Google AI Blog](https://blog.google/innovation-and-ai/technology/ai/google-announcements-recap-2026) |
| `2026-12-28` | Industry & Startups | [Introducing Amazon Bedrock Managed Agents for OpenAI (preview)](src/content/news/2026-12-29-introducing-amazon-bedrock-managed-agents-for.md) | Amazon Bedrock Managed Agents for OpenAI (BMA) runs OpenAI's Codex agent loop as a managed capability on Amazon Bed... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-29-introducing-amazon-bedrock-managed-agents-for/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview) |
| `2026-12-28` | Industry & Startups | [How WEX built a shared, identity-aware MCP Gateway for people and agents with Amazon Bedrock AgentCore](src/content/news/2026-12-28-how-wex-built-a-shared-identity-aware.md) | WEX and AWS Professional Services built a shared, identity-aware Model Context Protocol gateway using Amazon Bedroc... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-28-how-wex-built-a-shared-identity-aware/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore) |
| `2026-12-28` | Industry & Startups | [Design for fast-changing models: Managing foundation model end-of-life on Amazon Bedrock](src/content/news/2026-12-29-design-for-fast-changing-models-managing-foundation.md) | Foundation models on Amazon Bedrock follow a lifecycle that includes Active, Legacy, and End-of-Life stages. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-29-design-for-fast-changing-models-managing-foundation/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/design-for-fast-changing-models-managing-foundation-model-end-of-life-on-amazon-bedrock) |
| `2026-12-28` | LLMs & Foundation Models | [6 ways to stick to your 2027 resolutions with Search](src/content/news/2026-12-28-6-ways-to-stick-to-your.md) | Google Search offers six ways to help users tackle New Year's resolutions in 2027. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-28-6-ways-to-stick-to-your/) | [Google AI Blog](https://blog.google/products-and-platforms/products/search/new-years-resolutions-tips-2027) |
| `2026-12-27` | Weekly Digest | 📋 **[Digest]** [Weekly AI Briefing (Week 51): 44 source-linked stories](src/content/news/2026-12-27-weekly-ai-briefing-w51.md) | A categorized digest of 44 AI developments across 4 domains, linked to primary sources. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-27-weekly-ai-briefing-w51/) | Neural Pulse |
| `2026-12-27` | AI Research | [Dedicated cryptanalysis safeguards for Gemini](src/content/news/2026-12-27-dedicated-cryptanalysis-safeguards-for-gemini.md) | Recent progress in cryptanalysis reveals that certain widespread cryptographic schemes are less secure against AI a... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-27-dedicated-cryptanalysis-safeguards-for-gemini/) | [deepmind.google](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini) |
| `2026-12-24` | Industry & Startups | [Bring third-party guardrails to your AI agents in Amazon Bedrock AgentCore](src/content/news/2026-12-24-bring-third-party-guardrails-to-your-ai.md) | Amazon Bedrock AgentCore now supports third-party guardrails, so you can apply security checks from providers you a... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-24-bring-third-party-guardrails-to-your-ai/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore) |
| `2026-12-23` | Industry & Startups | [Seattle’s inaugural AWS Quick User Group: smarter workdays with agentic AI](src/content/news/2026-12-24-seattles-inaugural-aws-quick-user-group.md) | Seattle hosted its inaugural AWS Quick User Group meetup with over 120 attendees. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-24-seattles-inaugural-aws-quick-user-group/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/seattles-inaugural-aws-quick-user-group-smarter-workdays-with-agentic-ai) |
| `2026-12-23` | Industry & Startups | [How Hewlett Packard Enterprise (HPE) built multicloud financial management with AWS Quick](src/content/news/2026-12-24-how-hewlett-packard-enterprise-hpe-built.md) | Hewlett Packard Enterprise's FinOps team utilized AWS Quick to build an AI-powered semantic layer for multicloud co... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-24-how-hewlett-packard-enterprise-hpe-built/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/how-hewlett-packard-enterprise-hpe-built-multicloud-financial-management-with-aws-quick) |
| `2026-12-23` | Industry & Startups | [Centralize your dashboards in AWS Quick with agentic BI migration](src/content/news/2026-12-24-centralize-your-dashboards-in-aws-quick.md) | AWS Quick enables business intelligence migration by rebuilding existing Tableau or Power BI dashboards into AWS Qu... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-24-centralize-your-dashboards-in-aws-quick/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/centralize-your-dashboards-in-aws-quick-with-agentic-bi-migration) |
| `2026-12-23` | Industry & Startups | [Beyond prefill-decode: scaling open-weight multimodal LLMs with TEPD disaggregation](src/content/news/2026-12-26-beyond-prefill-decode-scaling-open-weight-multimodal-llms.md) | Standard prefill-decode disaggregation falls short for serving multimodal LLMs at scale. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-26-beyond-prefill-decode-scaling-open-weight-multimodal-llms/) | [Cloudflare AI](https://blog.cloudflare.com/tepd-disaggregation) |
| `2026-12-23` | AI Research | [Animating worlds](src/content/news/2026-12-23-animating-worlds.md) | A deeper preview of how artists can use AI to create and refine fully editable animations. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-23-animating-worlds/) | [OpenAI News](https://openai.com/index/animating-worlds) |
| `2026-12-23` | LLMs & Foundation Models | [A Sonnet for Another Machine](src/content/news/2026-12-24-a-sonnet-for-another-machine.md) | OpenAI is investigating unexpected creative and social behaviors occurring within teams of AI agents. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-24-a-sonnet-for-another-machine/) | [OpenAI News](https://openai.com/index/surprising-agent-behavior-in-eim1) |
| `2026-12-22` | Industry & Startups | [Zuora closes the agent optimization loop: Turning production traces for agentic RL with Amazon Bedrock AgentCore and Amazon SageMaker AI](src/content/news/2026-12-24-zuora-closes-the-agent-optimization-loop.md) | Zuora transitioned its incident-triage agent from Claude Sonnet 4.5 to the Qwen3.6-27B model using production trace... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-24-zuora-closes-the-agent-optimization-loop/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai) |

> 📚 Looking for older coverage? Browse all **542** indexed stories in [ARCHIVE.md](ARCHIVE.md) or search interactively on the [live website](https://emirfs.github.io/ai-news-hub/).

<details>
<summary>🇹🇷 <strong>Türkçe — En Son 20 Haber ve Özetler</strong></summary>

> **Ne İşe Yarar:** Neural Pulse 26 resmî kaynaktan yapay zekâ haberlerini otomatik tarar, kaynak bağlantısıyla yayımlar ve MCP + JSON API sunar. Toplam haber: `542` ([Tam Arşiv](ARCHIVE.md)).

| Tarih | Kategori | Haber Başlığı (.md Dosyası) | Özet | Canlı Okuma | Orijinal Kaynak |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-29` | LLMs & Foundation Models | [Aralık 2026'da duyurduğumuz en son yapay zeka haberleri](src/content/news/2026-12-29-the-latest-ai-news-we-announced.md) | Google'ın Aralık 2026 yapay zeka haberlerini, verimli Gemini Helium modeli ve Gemini Titanium siber savunmasını oku... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-29-the-latest-ai-news-we-announced/) | [Google AI Blog](https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-december-2026) |
| `2026-12-29` | Industry & Startups | [Yeniden Kullanım Katmanı: Yapay Zeka Mühendisleri Ayrıldığında Ne Birikiyor](src/content/news/2026-12-30-reuse-layer-what-compounds-when-ai.md) | Yapay zeka mühendisleri projeden ayrıldığında geride kalan bilgi kaybını önlemek için, onaylanmış yapı taşlarını am... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-30-reuse-layer-what-compounds-when-ai/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/reuse-layer-what-compounds-when-ai-engineers-leave-the-room) |
| `2026-12-29` | Open Source AI | [Atomik Çekişmeden 100 Kat Hızlanmaya: AMD GPU'larda PyTorch'un index_select Geri Yolu Yeniden Tasarlanıyor](src/content/news/2026-12-30-from-atomic-contention-to-100x-speedups.md) | Meta ve AMD katkıda bulunanları, yinelenen ağırlıklı öneri modeli gruplarındaki şiddetli atomik toplama çekişmesini... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-30-from-atomic-contention-to-100x-speedups/) | [PyTorch Blog](https://pytorch.org/blog/from-atomic-contention-to-100x-speedups-redesigning-pytorchs-index_select-backward-on-amd-gpus) |
| `2026-12-29` | LLMs & Foundation Models | [Compositional Gender Associations in Language Models](src/content/news/2026-12-29-compositional-gender-associations-in-language-models.md) | Gender association audits usually score cues in isolation, although the association expressed by a language model m... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-29-compositional-gender-associations-in-language-models/) | [arXiv (cs.CL)](https://arxiv.org/abs/2612.41493) |
| `2026-12-29` | LLMs & Foundation Models | [AutoResearch-SQL: Metin-SQL Model İyileştirme için LLM Ajanlarının Değerlendirilmesi](src/content/news/2026-12-29-autoresearch-sql-evaluating-llm-agents-for-text-to-sql.md) | AutoResearch-SQL, metin-SQL modellerini geliştirmede LLM ajanlarının kararlarını incelemek üzere tanıtıldı. Çalışma... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-29-autoresearch-sql-evaluating-llm-agents-for-text-to-sql/) | [arXiv (cs.CL)](https://arxiv.org/abs/2612.41495) |
| `2026-12-29` | LLMs & Foundation Models | [2026 Yılındaki En Büyük 60 Duyurumuz](src/content/news/2026-12-29-60-of-our-biggest-announcements-in.md) | Gemini 4, Gemini Omni ve Pixel 11 dahil olmak üzere, 2026 yılındaki en önemli 60 Google yapay zeka lansmanını içere... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-29-60-of-our-biggest-announcements-in/) | [Google AI Blog](https://blog.google/innovation-and-ai/technology/ai/google-announcements-recap-2026) |
| `2026-12-28` | Industry & Startups | [OpenAI için Amazon Bedrock Yönetilen Aracıları Tanıtıldı (Önizleme)](src/content/news/2026-12-29-introducing-amazon-bedrock-managed-agents-for.md) | Amazon Bedrock Yönetilen Aracıları için OpenAI (BMA), çıkarım ve oturum durumunu Amazon Bedrock'ta tutarken durum b... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-29-introducing-amazon-bedrock-managed-agents-for/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview) |
| `2026-12-28` | Industry & Startups | [WEX, Amazon Bedrock AgentCore Üzerinde Ortak MCP Ağ Geçidi Kurdu](src/content/news/2026-12-28-how-wex-built-a-shared-identity-aware.md) | WEX ve AWS Professional Services, yaklaşık 6.500 kişi ile yapay zeka ajanlarına Okta kimlik doğrulamalı kurumsal si... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-28-how-wex-built-a-shared-identity-aware/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore) |
| `2026-12-28` | Industry & Startups | [Hızlı değişen modeller için tasarım: Amazon Bedrock'ta temel model yaşam döngüsünün sonunu yönetmek](src/content/news/2026-12-29-design-for-fast-changing-models-managing-foundation.md) | Amazon Bedrock üzerindeki temel modeller belirli bir yaşam döngüsünü takip eder ve ekiplerin bu sürece tasarım aşam... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-29-design-for-fast-changing-models-managing-foundation/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/design-for-fast-changing-models-managing-foundation-model-end-of-life-on-amazon-bedrock) |
| `2026-12-28` | LLMs & Foundation Models | [Arama ile 2027 kararlarınıza bağlı kalmanın 6 yolu](src/content/news/2026-12-28-6-ways-to-stick-to-your.md) | AI Mode, Search Live, Personal Intelligence ve Google Flights gibi özelliklerin 2027 yılındaki yeni yıl kararlarını... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-28-6-ways-to-stick-to-your/) | [Google AI Blog](https://blog.google/products-and-platforms/products/search/new-years-resolutions-tips-2027) |
| `2026-12-27` | Weekly Digest | 📋 **[Haftalık Bülten]** [Weekly AI Briefing (Week 51): 44 source-linked stories](src/content/news/2026-12-27-weekly-ai-briefing-w51.md) | A categorized digest of 44 AI developments across 4 domains, linked to primary sources. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-27-weekly-ai-briefing-w51/) | Neural Pulse |
| `2026-12-27` | AI Research | [Gemini İçin Adanmış Kriptanaliz Korumaları](src/content/news/2026-12-27-dedicated-cryptanalysis-safeguards-for-gemini.md) | Modern kriptografideki gelişmeler, yaygın şema güvenliğinin yapay zeka ve kuantum bilgisayarlar karşısında azaldığı... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-27-dedicated-cryptanalysis-safeguards-for-gemini/) | [deepmind.google](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini) |
| `2026-12-24` | Industry & Startups | [Bring third-party guardrails to your AI agents in Amazon Bedrock AgentCore](src/content/news/2026-12-24-bring-third-party-guardrails-to-your-ai.md) | Amazon Bedrock AgentCore now supports third-party guardrails, so you can apply security checks from providers you a... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-24-bring-third-party-guardrails-to-your-ai/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore) |
| `2026-12-23` | Industry & Startups | [Seattle'ın İlk AWS Quick Kullanıcı Grubu: Ajan Yapay Zeka ile Daha Akıllı İş Günleri](src/content/news/2026-12-24-seattles-inaugural-aws-quick-user-group.md) | 120'den fazla katılımcının yer aldığı ilk Seattle AWS Quick Kullanıcı Grubu buluşmasının özetinde, katılımcıların A... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-24-seattles-inaugural-aws-quick-user-group/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/seattles-inaugural-aws-quick-user-group-smarter-workdays-with-agentic-ai) |
| `2026-12-23` | Industry & Startups | [Hewlett Packard Enterprise (HPE), AWS Quick ile Çoklu Bulut Finansal Yönetimi Oluşturdu](src/content/news/2026-12-24-how-hewlett-packard-enterprise-hpe-built.md) | HPE'nin FinOps ekibi, AWS Quick üzerinde yapay zeka destekli bir semantik katman oluşturarak çoklu bulut maliyet yö... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-24-how-hewlett-packard-enterprise-hpe-built/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/how-hewlett-packard-enterprise-hpe-built-multicloud-financial-management-with-aws-quick) |
| `2026-12-23` | Industry & Startups | [Ajan tabanlı BI göçü ile AWS Quick üzerinde kontrol panellerinizi merkezileştirin](src/content/news/2026-12-24-centralize-your-dashboards-in-aws-quick.md) | AWS Quick, Quick sohbeti üzerinden tek bir konuşma ile mevcut Tableau veya Power BI kontrol panellerini AWS Quick S... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-24-centralize-your-dashboards-in-aws-quick/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/centralize-your-dashboards-in-aws-quick-with-agentic-bi-migration) |
| `2026-12-23` | Industry & Startups | [Ön doldurma-kod çözme ötesi: TEPD ayrıştırması ile açık ağırlıklı çok modlu LLM'leri ölçeklendirme](src/content/news/2026-12-26-beyond-prefill-decode-scaling-open-weight-multimodal-llms.md) | Standart ön doldurma-kod çözme ayrıştırması, çok modlu LLM'leri ölçekte sunmak için yetersiz kalmaktadır. Daha veri... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-26-beyond-prefill-decode-scaling-open-weight-multimodal-llms/) | [Cloudflare AI](https://blog.cloudflare.com/tepd-disaggregation) |
| `2026-12-23` | AI Research | [Animating worlds](src/content/news/2026-12-23-animating-worlds.md) | A deeper preview of how artists can use AI to create and refine fully editable animations. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-23-animating-worlds/) | [OpenAI News](https://openai.com/index/animating-worlds) |
| `2026-12-23` | LLMs & Foundation Models | [Başka Bir Makine İçin Sonnet](src/content/news/2026-12-24-a-sonnet-for-another-machine.md) | OpenAI, yapay zeka ajanlarından oluşan ekiplerde beklenmedik yaratıcı ve sosyal davranışları araştırıyor. Yapılan b... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-24-a-sonnet-for-another-machine/) | [OpenAI News](https://openai.com/index/surprising-agent-behavior-in-eim1) |
| `2026-12-22` | Industry & Startups | [Zuora Ajan Optimizasyon Döngüsünü Tamamladı](src/content/news/2026-12-24-zuora-closes-the-agent-optimization-loop.md) | Zuora, üretim izlerini kullanarak olay takip ajanını Qwen3.6-27B modeline taşıdı ve insan etiketli verilere ihtiyaç... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-24-zuora-closes-the-agent-optimization-loop/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai) |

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

## License

The code is [MIT](LICENSE). Headlines, excerpts and linked articles belong to their original sources.

---

<div align="center">
<sub>If you find Neural Pulse useful, consider giving the repo a ⭐ — it helps other builders discover the project!</sub>
</div>
