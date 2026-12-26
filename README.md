<div align="center">

<a href="https://emirfs.github.io/ai-news-hub/"><img src="public/og-image.svg" alt="Neural Pulse — Autonomous AI Newsroom & MCP Server" width="100%" /></a>

# ⚡ Neural Pulse — Autonomous AI Newsroom & MCP Server

**Zero-cost, source-linked AI newsroom, open-source repo radar, static JSON API, and MCP server — running 100% on GitHub Actions & Astro.**

[![Live Site](https://img.shields.io/badge/Live_Site-Neural_Pulse-b91c1c?style=for-the-badge&logo=astro&logoColor=white)](https://emirfs.github.io/ai-news-hub/)
[![CI](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/ci.yml?branch=main&label=CI&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/ci.yml)
[![Deploy Pages](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/deploy-pages.yml?branch=main&label=Pages&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/deploy-pages.yml)
[![Stories](https://img.shields.io/badge/Indexed_Stories-527-111827?style=for-the-badge)](ARCHIVE.md)
[![Official Feeds](https://img.shields.io/badge/Official_Feeds-26-0f766e?style=for-the-badge)](#architecture)
[![MCP Ready](https://img.shields.io/badge/MCP-Server_Ready-ea580c?style=for-the-badge)](#connect-via-mcp-claude-cursor-windsurf)
[![GitHub Stars](https://img.shields.io/github/stars/Emirfs/ai-news-hub?style=for-the-badge&color=f59e0b)](https://github.com/Emirfs/ai-news-hub/stargazers)

[🌐 Live Web App](https://emirfs.github.io/ai-news-hub/) · [📡 RSS Feed](https://emirfs.github.io/ai-news-hub/rss.xml) · [🔌 JSON API](https://emirfs.github.io/ai-news-hub/api/news.json) · [🤖 MCP Server](#connect-via-mcp-claude-cursor-windsurf) · [🚀 Submit Repo](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) · [📚 Full Archive (527)](ARCHIVE.md)

**Language Guides:** [English](README.en.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [中文](README.zh.md) · [Italiano](README.it.md) · [Deutsch](README.de.md)

</div>

---

## ✨ Why Neural Pulse?

- **26 Official Primary Feeds + Community Discovery** — Monitors Anthropic (`/news`, `/research`, `/engineering`), OpenAI, Google DeepMind & Research, Apple ML, Microsoft Research, Meta AI, AWS ML, NVIDIA, Qwen, Hugging Face, Ollama, Together AI, PyTorch, GitHub, Cloudflare, MIT, Stanford SAIL, Berkeley BAIR, arXiv (`cs.AI`, `cs.LG`, `cs.CL`, `cs.RO`), plus Hacker News, Reddit & X/Twitter.
- **Zero Server Cost (`$0/month`)** — Pure Python stdlib pipeline on GitHub Actions + static Astro site on GitHub Pages.
- **Built-in MCP Server & Static JSON API** — Query latest AI news, weekly digests, and trending GitHub repos directly inside Claude Desktop, Cursor, Windsurf, or any AI agent.
- **Open-Source Radar with 7-Day Star Velocity** — Tracks both major AI repos and indie `<500★` hidden gems with rolling 7-day star gains.
- **Fast Newspaper UX** — Light/Dark mode (system-aware), instant `Ctrl+K` search across articles & repos, category/source/date filters, bookmarks, clickable tag & source archives, and 6-language UI.

> **Transparency note:** Every story links directly to its dated original source. Latest indexed date: `2026-12-24` · Source availability does not constitute independent fact-checking.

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
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | `★ 328.9k` | `+4693` | Autonomous Agents | `JavaScript` | The agent harness performance optimization system. Skills, instincts, memory, security, an... |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `★ 219.7k` | `+4509` | Foundation Models | `JavaScript` | Makes your AI agent think like the laziest senior dev in the room. The best code is the co... |
| [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | `★ 300.3k` | `+3767` | Autonomous Agents | `TypeScript` | DeepSeek Harness: Everything is a Plugin. |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | `★ 224.0k` | `+2701` | Autonomous Agents | `TypeScript` | Firecrawl is the knowledge infrastructure to make your agents smarter. It connects your ag... |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | `★ 236.3k` | `+2527` | Developer Tools | `Rust` | The open source coding agent. |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `★ 276.2k` | `+2401` | Autonomous Agents | `Python` | The agent that grows with you |

## 🚀 Emerging AI & Community Launchpad (<500 Stars)

> 💡 **Building an indie AI tool?** [Submit your repository via GitHub Issue](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) to get featured.

| Repository | Stars | Last Commit | Category | Language | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [mstar-project/mstar](https://github.com/mstar-project/mstar) | `★ 135` | `2026-12-26` | Embodied AI | `Python` | A high-performance, universal serving framework for any-to-any models.  |
| [Changan-Su/Forsion](https://github.com/Changan-Su/Forsion) | `★ 241` | `2026-12-26` | Local AI | `TypeScript` | Forsion is All You Need. A local-first second-brain workbench: your files on one desk... |
| [daniel3303/Equibles](https://github.com/daniel3303/Equibles) | `★ 260` | `2026-12-26` | Indie Tool | `C#` | Self-hosted, open-source financial data MCP server for AI agents — SEC filings, XBRL ... |
| [yannelli/pi-rust](https://github.com/yannelli/pi-rust) | `★ 102` | `2026-12-26` | Experimental Agent | `Rust` | A drop-in Rust port of the pi agent harness, with extensions, built for 1:1 parity wi... |
| [brocrew/brocrew](https://github.com/brocrew/brocrew) | `★ 80` | `2026-12-26` | Experimental Agent | `TypeScript` | A desktop app for working with a team of AI agents, with Claude and Codex. |
| [siriwiz/wizza-engine](https://github.com/siriwiz/wizza-engine) | `★ 50` | `2026-12-26` | Local AI | `C++` | Local AI. Maximum performance. |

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
| `2026-12-24` | Industry & Startups | [Bring third-party guardrails to your AI agents in Amazon Bedrock AgentCore](src/content/news/2026-12-24-bring-third-party-guardrails-to-your-ai.md) | Amazon Bedrock AgentCore now supports third-party guardrails, so you can apply security checks from providers you a... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-24-bring-third-party-guardrails-to-your-ai/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore) |
| `2026-12-23` | Industry & Startups | [Seattle’s inaugural AWS Quick User Group: smarter workdays with agentic AI](src/content/news/2026-12-24-seattles-inaugural-aws-quick-user-group.md) | Seattle hosted its inaugural AWS Quick User Group meetup with over 120 attendees. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-24-seattles-inaugural-aws-quick-user-group/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/seattles-inaugural-aws-quick-user-group-smarter-workdays-with-agentic-ai) |
| `2026-12-23` | Industry & Startups | [How Hewlett Packard Enterprise (HPE) built multicloud financial management with AWS Quick](src/content/news/2026-12-24-how-hewlett-packard-enterprise-hpe-built.md) | Hewlett Packard Enterprise's FinOps team utilized AWS Quick to build an AI-powered semantic layer for multicloud co... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-24-how-hewlett-packard-enterprise-hpe-built/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/how-hewlett-packard-enterprise-hpe-built-multicloud-financial-management-with-aws-quick) |
| `2026-12-23` | Industry & Startups | [Centralize your dashboards in AWS Quick with agentic BI migration](src/content/news/2026-12-24-centralize-your-dashboards-in-aws-quick.md) | AWS Quick enables business intelligence migration by rebuilding existing Tableau or Power BI dashboards into AWS Qu... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-24-centralize-your-dashboards-in-aws-quick/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/centralize-your-dashboards-in-aws-quick-with-agentic-bi-migration) |
| `2026-12-23` | Industry & Startups | [Beyond prefill-decode: scaling open-weight multimodal LLMs with TEPD disaggregation](src/content/news/2026-12-26-beyond-prefill-decode-scaling-open-weight-multimodal-llms.md) | Standard prefill-decode disaggregation falls short for serving multimodal LLMs at scale. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-26-beyond-prefill-decode-scaling-open-weight-multimodal-llms/) | [Cloudflare AI](https://blog.cloudflare.com/tepd-disaggregation) |
| `2026-12-23` | AI Research | [Animating worlds](src/content/news/2026-12-23-animating-worlds.md) | A deeper preview of how artists can use AI to create and refine fully editable animations. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-23-animating-worlds/) | [OpenAI News](https://openai.com/index/animating-worlds) |
| `2026-12-23` | LLMs & Foundation Models | [A Sonnet for Another Machine](src/content/news/2026-12-24-a-sonnet-for-another-machine.md) | OpenAI is investigating unexpected creative and social behaviors occurring within teams of AI agents. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-24-a-sonnet-for-another-machine/) | [OpenAI News](https://openai.com/index/surprising-agent-behavior-in-eim1) |
| `2026-12-22` | Industry & Startups | [Zuora closes the agent optimization loop: Turning production traces for agentic RL with Amazon Bedrock AgentCore and Amazon SageMaker AI](src/content/news/2026-12-24-zuora-closes-the-agent-optimization-loop.md) | Zuora transitioned its incident-triage agent from Claude Sonnet 4.5 to the Qwen3.6-27B model using production trace... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-24-zuora-closes-the-agent-optimization-loop/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai) |
| `2026-12-22` | AI Research | [Will Claude discover dark matter? No, but it can help (a lot)](src/content/news/2026-12-23-will-claude-discover-dark-matter-no.md) | Ben Safdi, a theoretical particle physics professor at UC Berkeley, shares how researchers are using Claude to acce... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-23-will-claude-discover-dark-matter-no/) | [Anthropic Research](https://www.anthropic.com/research/will-claude-discover-dark-matter) |
| `2026-12-22` | LLMs & Foundation Models | [The new ChatGPT for Financial Services gets smarter with GPT-6.3 Astra](src/content/news/2026-12-22-the-new-chatgpt-for-financial-services.md) | Explore the new ChatGPT for Financial Services with GPT-6.3 Astra: stronger financial reasoning, improved financial... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-22-the-new-chatgpt-for-financial-services/) | [OpenAI News](https://openai.com/index/chatgpt-financial-services-updates) |
| `2026-12-22` | LLMs & Foundation Models | [Opening an OpenAI Office in Canada](src/content/news/2026-12-22-opening-an-openai-office-in-canada.md) | OpenAI is opening an office in Toronto and hiring locally. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-22-opening-an-openai-office-in-canada/) | [OpenAI News](https://openai.com/index/opening-an-openai-office-in-canada) |
| `2026-12-22` | AI Research | [It Takes Two to Match: Co-Evolving Generative Retriever with Reinforcement Learning](src/content/news/2026-12-23-it-takes-two-to-match-co-evolving.md) | Retrieval is the first stage of modern search and advertising systems, selecting a candidate set from a large item ... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-23-it-takes-two-to-match-co-evolving/) | [Apple ML Research](https://machinelearning.apple.com/research/co-evolving-generative-retriever) |
| `2026-12-22` | Industry & Startups | [Introducing migrating-evaluators-to-agentcore skill: Automated migration of custom evaluators to Amazon Bedrock AgentCore](src/content/news/2026-12-25-introducing-migrating-evaluators-to-agentcore-skill-automated-migration-of.md) | The new migrating-evaluators-to-agentcore skill automates the migration of custom evaluators to Amazon Bedrock Agen... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-25-introducing-migrating-evaluators-to-agentcore-skill-automated-migration-of/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/introducing-migrating-evaluators-to-agentcore-skill-automated-migration-of-custom-evaluators-to-amazon-bedrock-agentcore) |
| `2026-12-22` | LLMs & Foundation Models | [How we got Gemini back to the frontier](src/content/news/2026-12-23-how-we-got-gemini-back-to.md) | Melvin Johnson shares how his team rebuilt Gemini post-training, builds safe agents, and tests daily with 100,000 G... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-23-how-we-got-gemini-back-to/) | [Google DeepMind](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson) |
| `2026-12-22` | Industry & Startups | [How SAP post-trained Amazon Nova for ABAP and proprietary enterprise code with Amazon Nova Forge](src/content/news/2026-12-25-how-sap-post-trained-amazon-nova-for.md) | AWS and SAP collaborated to post-train the Amazon Nova 2 Lite model for ABAP and the SAP Ariba codebase. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-25-how-sap-post-trained-amazon-nova-for/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/how-sap-post-trained-amazon-nova-for-abap-and-proprietary-enterprise-code-with-amazon-nova-forge) |
| `2026-12-22` | Industry & Startups | [From keywords to intent: How Nice One built AI-powered Arabic product search on Amazon Bedrock](src/content/news/2026-12-24-from-keywords-to-intent-how-nice.md) | Nice One, a leading beauty and personal care ecommerce platform in Saudi Arabia, replaced keyword search with AI-po... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-24-from-keywords-to-intent-how-nice/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/from-keywords-to-intent-how-nice-one-built-ai-powered-arabic-product-search-on-amazon-bedrock) |
| `2026-12-22` | Industry & Startups | [Build agentic workflows for in-house legal teams with AWS Quick and Harvey](src/content/news/2026-12-25-build-agentic-workflows-for-in-house-legal.md) | In-house legal teams can utilize the Harvey Legal AI connector in AWS Quick to obtain cited responses and combine t... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-25-build-agentic-workflows-for-in-house-legal/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/build-agentic-workflows-for-in-house-legal-teams-with-aws-quick-and-harvey) |
| `2026-12-22` | Industry & Startups | [Build a self-correcting Text-to-SQL agent with semantic caching on Amazon Bedrock](src/content/news/2026-12-25-build-a-self-correcting-text-to-sql-agent-with.md) | Amazon Bedrock now supports deploying a self-correcting Text-to-SQL agent using the Strands Agents SDK. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-25-build-a-self-correcting-text-to-sql-agent-with/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/build-a-self-correcting-text-to-sql-agent-with-semantic-caching-on-amazon-bedrock) |
| `2026-12-22` | LLMs & Foundation Models | [Bringing real-time security oversight to AI agents](src/content/news/2026-12-23-bringing-real-time-security-oversight-to-ai.md) | Google DeepMind built a security oversight agent that cuts prompt injections by nearly 3x on Gemini. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-23-bringing-real-time-security-oversight-to-ai/) | [Google DeepMind](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/security-oversight-ai-agents) |
| `2026-12-22` | Industry & Startups | [Author Dogwood policies in your coding agent for Amazon Bedrock AgentCore](src/content/news/2026-12-25-author-dogwood-policies-in-your-coding.md) | The writing-agentcore-policy skill converts natural language policy rules into validated Dogwood policies for Amazo... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-25-author-dogwood-policies-in-your-coding/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/author-dogwood-policies-in-your-coding-agent-for-amazon-bedrock-agentcore) |

> 📚 Looking for older coverage? Browse all **527** indexed stories in [ARCHIVE.md](ARCHIVE.md) or search interactively on the [live website](https://emirfs.github.io/ai-news-hub/).

<details>
<summary>🇹🇷 <strong>Türkçe — En Son 20 Haber ve Özetler</strong></summary>

> **Ne İşe Yarar:** Neural Pulse 26 resmî kaynaktan yapay zekâ haberlerini otomatik tarar, kaynak bağlantısıyla yayımlar ve MCP + JSON API sunar. Toplam haber: `527` ([Tam Arşiv](ARCHIVE.md)).

| Tarih | Kategori | Haber Başlığı (.md Dosyası) | Özet | Canlı Okuma | Orijinal Kaynak |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-24` | Industry & Startups | [Bring third-party guardrails to your AI agents in Amazon Bedrock AgentCore](src/content/news/2026-12-24-bring-third-party-guardrails-to-your-ai.md) | Amazon Bedrock AgentCore now supports third-party guardrails, so you can apply security checks from providers you a... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-24-bring-third-party-guardrails-to-your-ai/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore) |
| `2026-12-23` | Industry & Startups | [Seattle'ın İlk AWS Quick Kullanıcı Grubu: Ajan Yapay Zeka ile Daha Akıllı İş Günleri](src/content/news/2026-12-24-seattles-inaugural-aws-quick-user-group.md) | 120'den fazla katılımcının yer aldığı ilk Seattle AWS Quick Kullanıcı Grubu buluşmasının özetinde, katılımcıların A... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-24-seattles-inaugural-aws-quick-user-group/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/seattles-inaugural-aws-quick-user-group-smarter-workdays-with-agentic-ai) |
| `2026-12-23` | Industry & Startups | [Hewlett Packard Enterprise (HPE), AWS Quick ile Çoklu Bulut Finansal Yönetimi Oluşturdu](src/content/news/2026-12-24-how-hewlett-packard-enterprise-hpe-built.md) | HPE'nin FinOps ekibi, AWS Quick üzerinde yapay zeka destekli bir semantik katman oluşturarak çoklu bulut maliyet yö... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-24-how-hewlett-packard-enterprise-hpe-built/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/how-hewlett-packard-enterprise-hpe-built-multicloud-financial-management-with-aws-quick) |
| `2026-12-23` | Industry & Startups | [Ajan tabanlı BI göçü ile AWS Quick üzerinde kontrol panellerinizi merkezileştirin](src/content/news/2026-12-24-centralize-your-dashboards-in-aws-quick.md) | AWS Quick, Quick sohbeti üzerinden tek bir konuşma ile mevcut Tableau veya Power BI kontrol panellerini AWS Quick S... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-24-centralize-your-dashboards-in-aws-quick/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/centralize-your-dashboards-in-aws-quick-with-agentic-bi-migration) |
| `2026-12-23` | Industry & Startups | [Ön doldurma-kod çözme ötesi: TEPD ayrıştırması ile açık ağırlıklı çok modlu LLM'leri ölçeklendirme](src/content/news/2026-12-26-beyond-prefill-decode-scaling-open-weight-multimodal-llms.md) | Standart ön doldurma-kod çözme ayrıştırması, çok modlu LLM'leri ölçekte sunmak için yetersiz kalmaktadır. Daha veri... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-26-beyond-prefill-decode-scaling-open-weight-multimodal-llms/) | [Cloudflare AI](https://blog.cloudflare.com/tepd-disaggregation) |
| `2026-12-23` | AI Research | [Animating worlds](src/content/news/2026-12-23-animating-worlds.md) | A deeper preview of how artists can use AI to create and refine fully editable animations. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-23-animating-worlds/) | [OpenAI News](https://openai.com/index/animating-worlds) |
| `2026-12-23` | LLMs & Foundation Models | [Başka Bir Makine İçin Sonnet](src/content/news/2026-12-24-a-sonnet-for-another-machine.md) | OpenAI, yapay zeka ajanlarından oluşan ekiplerde beklenmedik yaratıcı ve sosyal davranışları araştırıyor. Yapılan b... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-24-a-sonnet-for-another-machine/) | [OpenAI News](https://openai.com/index/surprising-agent-behavior-in-eim1) |
| `2026-12-22` | Industry & Startups | [Zuora Ajan Optimizasyon Döngüsünü Tamamladı](src/content/news/2026-12-24-zuora-closes-the-agent-optimization-loop.md) | Zuora, üretim izlerini kullanarak olay takip ajanını Qwen3.6-27B modeline taşıdı ve insan etiketli verilere ihtiyaç... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-24-zuora-closes-the-agent-optimization-loop/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai) |
| `2026-12-22` | AI Research | [Claude karanlık maddeyi keşfedecek mi? Hayır, ama çok yardımcı olabilir](src/content/news/2026-12-23-will-claude-discover-dark-matter-no.md) | UC Berkeley'den teorik parçacık fiziği profesörü Ben Safdi, kendisinin ve işbirlikçilerinin karanlık maddeyi keşfet... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-23-will-claude-discover-dark-matter-no/) | [Anthropic Research](https://www.anthropic.com/research/will-claude-discover-dark-matter) |
| `2026-12-22` | LLMs & Foundation Models | [The new ChatGPT for Financial Services gets smarter with GPT-6.3 Astra](src/content/news/2026-12-22-the-new-chatgpt-for-financial-services.md) | Explore the new ChatGPT for Financial Services with GPT-6.3 Astra: stronger financial reasoning, improved financial... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-22-the-new-chatgpt-for-financial-services/) | [OpenAI News](https://openai.com/index/chatgpt-financial-services-updates) |
| `2026-12-22` | LLMs & Foundation Models | [Opening an OpenAI Office in Canada](src/content/news/2026-12-22-opening-an-openai-office-in-canada.md) | OpenAI is opening an office in Toronto and hiring locally. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-22-opening-an-openai-office-in-canada/) | [OpenAI News](https://openai.com/index/opening-an-openai-office-in-canada) |
| `2026-12-22` | AI Research | [It Takes Two to Match: Co-Evolving Generative Retriever with Reinforcement Learning](src/content/news/2026-12-23-it-takes-two-to-match-co-evolving.md) | Retrieval is the first stage of modern search and advertising systems, selecting a candidate set from a large item ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-23-it-takes-two-to-match-co-evolving/) | [Apple ML Research](https://machinelearning.apple.com/research/co-evolving-generative-retriever) |
| `2026-12-22` | Industry & Startups | [migrating-evaluators-to-agentcore becerisinin tanıtımı: Özel değerlendiricilerin Amazon Bedrock AgentCore'a otomatik olarak taşınması](src/content/news/2026-12-25-introducing-migrating-evaluators-to-agentcore-skill-automated-migration-of.md) | Agent Toolkit for AWS içindeki bu beceri, özel değerlendiricilerinizi Amazon Bedrock AgentCore Evaluations'a taşır ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-25-introducing-migrating-evaluators-to-agentcore-skill-automated-migration-of/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/introducing-migrating-evaluators-to-agentcore-skill-automated-migration-of-custom-evaluators-to-amazon-bedrock-agentcore) |
| `2026-12-22` | LLMs & Foundation Models | [How we got Gemini back to the frontier](src/content/news/2026-12-23-how-we-got-gemini-back-to.md) | Melvin Johnson shares how his team rebuilt Gemini post-training, builds safe agents, and tests daily with 100,000 G... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-23-how-we-got-gemini-back-to/) | [Google DeepMind](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson) |
| `2026-12-22` | Industry & Startups | [SAP, ABAP ve Kurumsal Kod için Amazon Nova'yı Nasıl Eğitti](src/content/news/2026-12-25-how-sap-post-trained-amazon-nova-for.md) | AWS ve SAP, Amazon Nova 2 Lite modelini ABAP ve SAP Ariba kod tabanı için post-training sürecinden geçirdi. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-25-how-sap-post-trained-amazon-nova-for/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/how-sap-post-trained-amazon-nova-for-abap-and-proprietary-enterprise-code-with-amazon-nova-forge) |
| `2026-12-22` | Industry & Startups | [From keywords to intent: How Nice One built AI-powered Arabic product search on Amazon Bedrock](src/content/news/2026-12-24-from-keywords-to-intent-how-nice.md) | Nice One, a leading beauty and personal care ecommerce platform in Saudi Arabia, replaced keyword search with AI-po... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-24-from-keywords-to-intent-how-nice/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/from-keywords-to-intent-how-nice-one-built-ai-powered-arabic-product-search-on-amazon-bedrock) |
| `2026-12-22` | Industry & Startups | [AWS Quick ve Harvey ile Kurum İçi Hukuk Ekipleri İçin Yapay Zeka İş Akışları](src/content/news/2026-12-25-build-agentic-workflows-for-in-house-legal.md) | Kurum içi hukuk ekiplerinin Harvey Legal AI bağlayıcısını AWS Quick içinde nasıl kullanabileceğini ve iş akışlarını... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-25-build-agentic-workflows-for-in-house-legal/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/build-agentic-workflows-for-in-house-legal-teams-with-aws-quick-and-harvey) |
| `2026-12-22` | Industry & Startups | [Amazon Bedrock üzerinde öz-düzeltmeli Text-to-SQL ajanı oluşturun](src/content/news/2026-12-25-build-a-self-correcting-text-to-sql-agent-with.md) | Strands Agents SDK kullanarak Amazon Bedrock üzerinde öz-düzeltmeli bir Text-to-SQL ajanı dağıtın. Tek bir AWS Clou... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-25-build-a-self-correcting-text-to-sql-agent-with/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/build-a-self-correcting-text-to-sql-agent-with-semantic-caching-on-amazon-bedrock) |
| `2026-12-22` | LLMs & Foundation Models | [Bringing real-time security oversight to AI agents](src/content/news/2026-12-23-bringing-real-time-security-oversight-to-ai.md) | Google DeepMind built a security oversight agent that cuts prompt injections by nearly 3x on Gemini. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-23-bringing-real-time-security-oversight-to-ai/) | [Google DeepMind](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/security-oversight-ai-agents) |
| `2026-12-22` | Industry & Startups | [Amazon Bedrock AgentCore için kodlama aracınızda Dogwood politikaları oluşturun](src/content/news/2026-12-25-author-dogwood-policies-in-your-coding.md) | Yazma ajanı çekirdek politikası becerisi, kodlama aracınızın içinde doğal dildeki politika kurallarını onaylanmış D... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-25-author-dogwood-policies-in-your-coding/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/author-dogwood-policies-in-your-coding-agent-for-amazon-bedrock-agentcore) |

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
