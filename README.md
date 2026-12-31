<div align="center">

<a href="https://emirfs.github.io/ai-news-hub/"><img src="public/og-image.svg" alt="Neural Pulse — Autonomous AI Newsroom & MCP Server" width="100%" /></a>

# ⚡ Neural Pulse — Autonomous AI Newsroom & MCP Server

**Zero-cost, source-linked AI newsroom, open-source repo radar, static JSON API, and MCP server — running 100% on GitHub Actions & Astro.**

[![Live Site](https://img.shields.io/badge/Live_Site-Neural_Pulse-b91c1c?style=for-the-badge&logo=astro&logoColor=white)](https://emirfs.github.io/ai-news-hub/)
[![CI](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/ci.yml?branch=main&label=CI&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/ci.yml)
[![Deploy Pages](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/deploy-pages.yml?branch=main&label=Pages&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/deploy-pages.yml)
[![Stories](https://img.shields.io/badge/Indexed_Stories-554-111827?style=for-the-badge)](ARCHIVE.md)
[![Official Feeds](https://img.shields.io/badge/Official_Feeds-26-0f766e?style=for-the-badge)](#architecture)
[![MCP Ready](https://img.shields.io/badge/MCP-Server_Ready-ea580c?style=for-the-badge)](#connect-via-mcp-claude-cursor-windsurf)
[![GitHub Stars](https://img.shields.io/github/stars/Emirfs/ai-news-hub?style=for-the-badge&color=f59e0b)](https://github.com/Emirfs/ai-news-hub/stargazers)

[🌐 Live Web App](https://emirfs.github.io/ai-news-hub/) · [📡 RSS Feed](https://emirfs.github.io/ai-news-hub/rss.xml) · [🔌 JSON API](https://emirfs.github.io/ai-news-hub/api/news.json) · [🤖 MCP Server](#connect-via-mcp-claude-cursor-windsurf) · [🚀 Submit Repo](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) · [📚 Full Archive (554)](ARCHIVE.md)

**Language Guides:** [English](README.en.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [中文](README.zh.md) · [Italiano](README.it.md) · [Deutsch](README.de.md)

</div>

---

## ✨ Why Neural Pulse?

- **26 Official Primary Feeds + Community Discovery** — Monitors Anthropic (`/news`, `/research`, `/engineering`), OpenAI, Google DeepMind & Research, Apple ML, Microsoft Research, Meta AI, AWS ML, NVIDIA, Qwen, Hugging Face, Ollama, Together AI, PyTorch, GitHub, Cloudflare, MIT, Stanford SAIL, Berkeley BAIR, arXiv (`cs.AI`, `cs.LG`, `cs.CL`, `cs.RO`), plus Hacker News, Reddit & X/Twitter.
- **Zero Server Cost (`$0/month`)** — Pure Python stdlib pipeline on GitHub Actions + static Astro site on GitHub Pages.
- **Built-in MCP Server & Static JSON API** — Query latest AI news, weekly digests, and trending GitHub repos directly inside Claude Desktop, Cursor, Windsurf, or any AI agent.
- **Open-Source Radar with 7-Day Star Velocity** — Tracks both major AI repos and indie `<500★` hidden gems with rolling 7-day star gains.
- **Fast Newspaper UX** — Light/Dark mode (system-aware), instant `Ctrl+K` search across articles & repos, category/source/date filters, bookmarks, clickable tag & source archives, and 6-language UI.

> **Transparency note:** Every story links directly to its dated original source. Latest indexed date: `2026-12-31` · Source availability does not constitute independent fact-checking.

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
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | `★ 332.1k` | `+3136` | Autonomous Agents | `JavaScript` | The agent harness performance optimization system. Skills, instincts, memory, security, an... |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `★ 222.4k` | `+2710` | Foundation Models | `JavaScript` | Makes your AI agent think like the laziest senior dev in the room. The best code is the co... |
| [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | `★ 302.9k` | `+2537` | Autonomous Agents | `TypeScript` | DeepSeek Harness: Everything is a Plugin. |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | `★ 226.0k` | `+2020` | Autonomous Agents | `TypeScript` | Firecrawl is the knowledge infrastructure to make your agents smarter. It connects your ag... |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | `★ 278.0k` | `+1770` | Autonomous Agents | `Python` | The agent that grows with you |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | `★ 237.9k` | `+1572` | Developer Tools | `Rust` | The open source coding agent. |

## 🚀 Emerging AI & Community Launchpad (<500 Stars)

> 💡 **Building an indie AI tool?** [Submit your repository via GitHub Issue](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) to get featured.

| Repository | Stars | Last Commit | Category | Language | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [rsasaki0109/worldmodels_ros2](https://github.com/rsasaki0109/worldmodels_ros2) | `★ 14` | `2026-12-30` | Embodied AI | `Python` | Run world models (V-JEPA 2, I-JEPA, or your own) on ROS 2 and Nav2: future occupancy,... |
| [Agentic-System-Lab/harness-relay](https://github.com/Agentic-System-Lab/harness-relay) | `★ 78` | `2026-12-30` | Local AI | `TypeScript` | Built for AI-native users. A local workspace where the real Claude Code, Codex, Grok,... |
| [bigduu/Bamboo-agent](https://github.com/bigduu/Bamboo-agent) | `★ 29` | `2026-12-30` | Indie Tool | `Rust` | Bamboo — a local-first Rust agent harness and runtime with sessions, tools, skills, M... |
| [juju35/ha-vacuum-card](https://github.com/juju35/ha-vacuum-card) | `★ 18` | `2026-12-30` | Embodied AI | `JavaScript` | Lovelace cards for Home Assistant robot vacuums: Roborock, Xiaomi / Mijia, Dreame, Ec... |
| [vivekchand/clawmetry](https://github.com/vivekchand/clawmetry) | `★ 447` | `2026-12-30` | Experimental Agent | `Python` | Observability and governance for digital agents and physical AI. Monitor Claude Code,... |
| [cssmagic/Awesome-AI](https://github.com/cssmagic/Awesome-AI) | `★ 333` | `2026-12-30` | Indie Tool | `Python` | A curated list of AI models, tools, and learning resources for coding, creative work,... |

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
| `2026-12-31` | Industry & Startups | [Samsung Account AIOps: Practical use cases and expanding autonomy with Amazon Bedrock AgentCore](src/content/news/2026-12-31-samsung-account-aiops-practical-use-cases.md) | Samsung Account's SRE team utilizes a multiagent AIOps system on Amazon Bedrock AgentCore to manage a service servi... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-31-samsung-account-aiops-practical-use-cases/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/samsung-account-aiops-practical-use-cases-and-expanding-autonomy-with-amazon-bedrock-agentcore) |
| `2026-12-31` | Industry & Startups | [Samsung Account AIOps: Multiagent operations automation journey with Amazon Bedrock AgentCore](src/content/news/2026-12-31-samsung-account-aiops-multiagent-operations-automation.md) | The Samsung Account SRE team has developed an agentic AIOps system utilizing Amazon Bedrock AgentCore to manage a s... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-31-samsung-account-aiops-multiagent-operations-automation/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/samsung-account-aiops-multiagent-operations-automation-journey-with-amazon-bedrock-agentcore) |
| `2026-12-31` | AI Research | [Benchmarks, Skills and Workflows: Agentic AI for Materials Simulations](src/content/news/2026-12-31-benchmarks-skills-and-workflows-agentic-ai.md) | Artificial intelligence agents are now capable of performing autonomous tasks ranging from software engineering to ... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-31-benchmarks-skills-and-workflows-agentic-ai/) | [arXiv (cs.AI)](https://arxiv.org/abs/2612.47202) |
| `2026-12-30` | AI Research | [Preference elicitation without a fixed method: inferring a multi-criteria method and its parameters with a prior-data fitted network](src/content/news/2026-12-30-preference-elicitation-without-a-fixed-method.md) | Researchers propose inferring both the multi-criteria decision method and its parameters using a prior-data fitted ... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-30-preference-elicitation-without-a-fixed-method/) | [arXiv (cs.AI)](https://arxiv.org/abs/2612.45468) |
| `2026-12-30` | Industry & Startups | [How Senpex built a logistics MCP server on Amazon Bedrock AgentCore](src/content/news/2026-12-30-how-senpex-built-a-logistics-mcp.md) | Senpex has developed a self-serve logistics agent on Amazon Bedrock AgentCore for its delivery platform operating a... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-30-how-senpex-built-a-logistics-mcp/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/how-senpex-built-a-logistics-mcp-server-on-amazon-bedrock-agentcore) |
| `2026-12-30` | AI Research | [How Many Agents Can an LLM Route Over? Accuracy, Latency, and Cost in a Production Multi-Agent Routing System](src/content/news/2026-12-30-how-many-agents-can-an-llm.md) | With the rapid increase in sub-agents (tools, or skills), routing at scale becomes a critical bottleneck in buildin... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-30-how-many-agents-can-an-llm/) | [arXiv (cs.AI)](https://arxiv.org/abs/2612.45484) |
| `2026-12-30` | Industry & Startups | [From first sign-in to working app: AWS Quick User Group – Bengaluru](src/content/news/2026-12-31-from-first-sign-in-to-working-app.md) | The first AWS Quick User Group meetup in India and the APAC region took place in Bengaluru on October 13, 2026. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-31-from-first-sign-in-to-working-app/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/from-first-sign-in-to-working-app-aws-quick-user-group-bengaluru) |
| `2026-12-30` | Open Source AI | [Faster Muse Spark Open decoding on AMD MI350X with TLX kernels](src/content/news/2026-12-30-faster-muse-spark-open-decoding-on.md) | TLX kernels significantly improve the time per output token for Muse Spark Open on AMD MI350X hardware. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-30-faster-muse-spark-open-decoding-on/) | [PyTorch Blog](https://pytorch.org/blog/faster-muse-spark-open-decoding-on-amd-mi350x-with-tlx-kernels) |
| `2026-12-30` | Industry & Startups | [Dropbox transforms product launch process with AWS Quick](src/content/news/2026-12-31-dropbox-transforms-product-launch-process-with.md) | Dropbox has transformed its product launch process by using AWS Quick to automate launch readiness. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-31-dropbox-transforms-product-launch-process-with/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/dropbox-transforms-product-launch-process-with-aws-quick) |
| `2026-12-30` | Robotics & Hardware | [An Interactive Self-driving Laboratory for Robot Component Discovery: Fingertip Design as a Case Study](src/content/news/2026-12-30-an-interactive-self-driving-laboratory-for-robot.md) | Researchers introduce Cooperative Robot Discovery and Synthesis (CRDS), an interactive expert-centered paradigm tha... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-30-an-interactive-self-driving-laboratory-for-robot/) | [arXiv (cs.RO)](https://arxiv.org/abs/2612.45486) |
| `2026-12-30` | Industry & Startups | [Amazon SageMaker Optimized Generative AI inference recommendations are now available on your Amazon SageMaker HyperPod clusters](src/content/news/2026-12-31-amazon-sagemaker-optimized-generative-ai-inference.md) | Amazon SageMaker AI inference recommendations are now available for Amazon SageMaker HyperPod clusters. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-31-amazon-sagemaker-optimized-generative-ai-inference/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/amazon-sagemaker-optimized-generative-ai-inference-recommendations-are-now-available-on-your-amazon-sagemaker-hyperpod-clusters) |
| `2026-12-29` | LLMs & Foundation Models | [The latest AI news we announced in December 2026](src/content/news/2026-12-29-the-latest-ai-news-we-announced.md) | Google announced its December 2026 AI news featuring the new Gemini Helium model and Gemini Titanium cyber defense. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-29-the-latest-ai-news-we-announced/) | [Google AI Blog](https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-december-2026) |
| `2026-12-29` | Industry & Startups | [Reuse Layer: What compounds when AI engineers leave the room](src/content/news/2026-12-30-reuse-layer-what-compounds-when-ai.md) | When forward-deployed AI engineers leave, the custom prompts, pipelines, and reviews they tuned often leave with th... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-30-reuse-layer-what-compounds-when-ai/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/reuse-layer-what-compounds-when-ai-engineers-leave-the-room) |
| `2026-12-29` | Industry & Startups | [No human, no browser, no problem: governed model access with Amazon Bedrock AgentCore](src/content/news/2026-12-30-no-human-no-browser-no-problem.md) | Coding agents increasingly run unattended, with no human present to complete a browser sign-in. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-30-no-human-no-browser-no-problem/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/no-human-no-browser-no-problem-governed-model-access-with-amazon-bedrock-agentcore) |
| `2026-12-29` | Open Source AI | [From Atomic Contention to 100x Speedups: Redesigning PyTorch’s index_select Backward on AMD GPUs](src/content/news/2026-12-30-from-atomic-contention-to-100x-speedups.md) | Meta and AMD contributors redesigned PyTorch's index_select backward path on AMD GPUs to eliminate severe atomic-ad... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-30-from-atomic-contention-to-100x-speedups/) | [PyTorch Blog](https://pytorch.org/blog/from-atomic-contention-to-100x-speedups-redesigning-pytorchs-index_select-backward-on-amd-gpus) |
| `2026-12-29` | LLMs & Foundation Models | [Compositional Gender Associations in Language Models](src/content/news/2026-12-29-compositional-gender-associations-in-language-models.md) | Gender association audits usually score cues in isolation, although the association expressed by a language model m... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-29-compositional-gender-associations-in-language-models/) | [arXiv (cs.CL)](https://arxiv.org/abs/2612.41493) |
| `2026-12-29` | LLMs & Foundation Models | [AutoResearch-SQL: Evaluating LLM Agents for Text-to-SQL Model Improvement](src/content/news/2026-12-29-autoresearch-sql-evaluating-llm-agents-for-text-to-sql.md) | AutoResearch-SQL is introduced to study how LLM agents make decisions when improving text-to-SQL models. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-29-autoresearch-sql-evaluating-llm-agents-for-text-to-sql/) | [arXiv (cs.CL)](https://arxiv.org/abs/2612.41495) |
| `2026-12-29` | LLMs & Foundation Models | [60 of our biggest announcements in 2026](src/content/news/2026-12-29-60-of-our-biggest-announcements-in.md) | Google has published a month-by-month timeline detailing 60 of its top AI launches for the year 2026. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-29-60-of-our-biggest-announcements-in/) | [Google AI Blog](https://blog.google/innovation-and-ai/technology/ai/google-announcements-recap-2026) |
| `2026-12-28` | Industry & Startups | [Introducing Amazon Bedrock Managed Agents for OpenAI (preview)](src/content/news/2026-12-29-introducing-amazon-bedrock-managed-agents-for.md) | Amazon Bedrock Managed Agents for OpenAI (BMA) runs OpenAI's Codex agent loop as a managed capability on Amazon Bed... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-29-introducing-amazon-bedrock-managed-agents-for/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview) |
| `2026-12-28` | Industry & Startups | [How WEX built a shared, identity-aware MCP Gateway for people and agents with Amazon Bedrock AgentCore](src/content/news/2026-12-28-how-wex-built-a-shared-identity-aware.md) | WEX and AWS Professional Services built a shared, identity-aware Model Context Protocol gateway using Amazon Bedroc... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-28-how-wex-built-a-shared-identity-aware/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore) |

> 📚 Looking for older coverage? Browse all **554** indexed stories in [ARCHIVE.md](ARCHIVE.md) or search interactively on the [live website](https://emirfs.github.io/ai-news-hub/).

<details>
<summary>🇹🇷 <strong>Türkçe — En Son 20 Haber ve Özetler</strong></summary>

> **Ne İşe Yarar:** Neural Pulse 26 resmî kaynaktan yapay zekâ haberlerini otomatik tarar, kaynak bağlantısıyla yayımlar ve MCP + JSON API sunar. Toplam haber: `554` ([Tam Arşiv](ARCHIVE.md)).

| Tarih | Kategori | Haber Başlığı (.md Dosyası) | Özet | Canlı Okuma | Orijinal Kaynak |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-31` | Industry & Startups | [Samsung Account AIOps: Pratik kullanım durumları ve Amazon Bedrock AgentCore ile artan otonomi](src/content/news/2026-12-31-samsung-account-aiops-practical-use-cases.md) | Samsung Account SRE ekibi, yaklaşık 2,1 milyar insan tarafından kullanılan bir servisi yönetmek için Amazon Bedrock... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-31-samsung-account-aiops-practical-use-cases/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/samsung-account-aiops-practical-use-cases-and-expanding-autonomy-with-amazon-bedrock-agentcore) |
| `2026-12-31` | Industry & Startups | [Samsung Account AIOps: Amazon Bedrock AgentCore ile Çoklu Ajan Operasyon Otomasyonu Yolculuğu](src/content/news/2026-12-31-samsung-account-aiops-multiagent-operations-automation.md) | Samsung Account SRE ekibi, 2,1 milyar kişi tarafından kullanılan bir servisi yönetmek amacıyla Amazon Bedrock Agent... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-31-samsung-account-aiops-multiagent-operations-automation/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/samsung-account-aiops-multiagent-operations-automation-journey-with-amazon-bedrock-agentcore) |
| `2026-12-31` | AI Research | [Kıyaslamalar, Beceriler ve İş Akışları: Malzeme Simülasyonları için Otonom Yapay Zeka](src/content/news/2026-12-31-benchmarks-skills-and-workflows-agentic-ai.md) | Araştırmacılar, malzeme özelliklerini tahmin etmek ve otonom keşif kampanyaları başlatmak için yapay zeka ajanların... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-31-benchmarks-skills-and-workflows-agentic-ai/) | [arXiv (cs.AI)](https://arxiv.org/abs/2612.47202) |
| `2026-12-30` | AI Research | [Sabit bir yöntem olmaksızın tercih tespiti: önceden verilerle eğitilmiş bir ağ ile çok kriterli bir yöntemin ve parametrelerinin çıkarımı](src/content/news/2026-12-30-preference-elicitation-without-a-fixed-method.md) | Araştırmacılar, simüle edilmiş karar vericiler üzerinde eğitilmiş bir sinir ağı kullanarak hem çok kriterli karar y... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-30-preference-elicitation-without-a-fixed-method/) | [arXiv (cs.AI)](https://arxiv.org/abs/2612.45468) |
| `2026-12-30` | Industry & Startups | [Senpex, Amazon Bedrock AgentCore Üzerinde Lojistik MCP Sunucusu İnşa Etti](src/content/news/2026-12-30-how-senpex-built-a-logistics-mcp.md) | Senpex, ABD ve Kanada'daki teslimat platformu için Amazon Bedrock AgentCore üzerinde kendi kendine hizmet veren bir... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-30-how-senpex-built-a-logistics-mcp/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/how-senpex-built-a-logistics-mcp-server-on-amazon-bedrock-agentcore) |
| `2026-12-30` | AI Research | [How Many Agents Can an LLM Route Over? Accuracy, Latency, and Cost in a Production Multi-Agent Routing System](src/content/news/2026-12-30-how-many-agents-can-an-llm.md) | With the rapid increase in sub-agents (tools, or skills), routing at scale becomes a critical bottleneck in buildin... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-30-how-many-agents-can-an-llm/) | [arXiv (cs.AI)](https://arxiv.org/abs/2612.45484) |
| `2026-12-30` | Industry & Startups | [İlk oturum açmadan çalışan uygulamaya: AWS Quick Kullanıcı Grubu – Bengaluru](src/content/news/2026-12-31-from-first-sign-in-to-working-app.md) | Hindistan ve APAC bölgesindeki ilk AWS Quick Kullanıcı Grubu buluşması 13 Ekim 2026'da Bengaluru'da gerçekleştirild... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-31-from-first-sign-in-to-working-app/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/from-first-sign-in-to-working-app-aws-quick-user-group-bengaluru) |
| `2026-12-30` | Open Source AI | [TLX çekirdekleri ile AMD MI350X üzerinde daha hızlı Muse Spark Open kod çözme](src/content/news/2026-12-30-faster-muse-spark-open-decoding-on.md) | TLX çekirdekleri, standart SGLang 1.0.0 ile karşılaştırıldığında AMD MI350X üzerinde Muse Spark Open'ın çıkış token... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-30-faster-muse-spark-open-decoding-on/) | [PyTorch Blog](https://pytorch.org/blog/faster-muse-spark-open-decoding-on-amd-mi350x-with-tlx-kernels) |
| `2026-12-30` | Industry & Startups | [Dropbox, AWS Quick ile Ürün Lansman Sürecini Dönüştürdü](src/content/news/2026-12-31-dropbox-transforms-product-launch-process-with.md) | Dropbox, ürün lansman hazırlığını otomatikleştirmek için AWS Quick kullanarak 40 saatlik manuel süreci yapay zeka t... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-31-dropbox-transforms-product-launch-process-with/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/dropbox-transforms-product-launch-process-with-aws-quick) |
| `2026-12-30` | Robotics & Hardware | [An Interactive Self-driving Laboratory for Robot Component Discovery: Fingertip Design as a Case Study](src/content/news/2026-12-30-an-interactive-self-driving-laboratory-for-robot.md) | Researchers introduce Cooperative Robot Discovery and Synthesis (CRDS), an interactive expert-centered paradigm tha... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-30-an-interactive-self-driving-laboratory-for-robot/) | [arXiv (cs.RO)](https://arxiv.org/abs/2612.45486) |
| `2026-12-30` | Industry & Startups | [Amazon SageMaker HyperPod Kümelemelerinde Optimize Edilmiş Üretken Yapay Zeka Çıkarım Önerileri Kullanıma Sunuldu](src/content/news/2026-12-31-amazon-sagemaker-optimized-generative-ai-inference.md) | Amazon SageMaker AI çıkarım önerileri artık SageMaker HyperPod kümelerinde çalışmaktadır. Önerilen işler, aday sunu... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-31-amazon-sagemaker-optimized-generative-ai-inference/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/amazon-sagemaker-optimized-generative-ai-inference-recommendations-are-now-available-on-your-amazon-sagemaker-hyperpod-clusters) |
| `2026-12-29` | LLMs & Foundation Models | [Aralık 2026'da duyurduğumuz en son yapay zeka haberleri](src/content/news/2026-12-29-the-latest-ai-news-we-announced.md) | Google'ın Aralık 2026 yapay zeka haberlerini, verimli Gemini Helium modeli ve Gemini Titanium siber savunmasını oku... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-29-the-latest-ai-news-we-announced/) | [Google AI Blog](https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-december-2026) |
| `2026-12-29` | Industry & Startups | [Yeniden Kullanım Katmanı: Yapay Zeka Mühendisleri Ayrıldığında Ne Birikiyor](src/content/news/2026-12-30-reuse-layer-what-compounds-when-ai.md) | Yapay zeka mühendisleri projeden ayrıldığında geride kalan bilgi kaybını önlemek için, onaylanmış yapı taşlarını am... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-30-reuse-layer-what-compounds-when-ai/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/reuse-layer-what-compounds-when-ai-engineers-leave-the-room) |
| `2026-12-29` | Industry & Startups | [No human, no browser, no problem: governed model access with Amazon Bedrock AgentCore](src/content/news/2026-12-30-no-human-no-browser-no-problem.md) | Coding agents increasingly run unattended, with no human present to complete a browser sign-in. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-30-no-human-no-browser-no-problem/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/no-human-no-browser-no-problem-governed-model-access-with-amazon-bedrock-agentcore) |
| `2026-12-29` | Open Source AI | [Atomik Çekişmeden 100 Kat Hızlanmaya: AMD GPU'larda PyTorch'un index_select Geri Yolu Yeniden Tasarlanıyor](src/content/news/2026-12-30-from-atomic-contention-to-100x-speedups.md) | Meta ve AMD katkıda bulunanları, yinelenen ağırlıklı öneri modeli gruplarındaki şiddetli atomik toplama çekişmesini... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-30-from-atomic-contention-to-100x-speedups/) | [PyTorch Blog](https://pytorch.org/blog/from-atomic-contention-to-100x-speedups-redesigning-pytorchs-index_select-backward-on-amd-gpus) |
| `2026-12-29` | LLMs & Foundation Models | [Compositional Gender Associations in Language Models](src/content/news/2026-12-29-compositional-gender-associations-in-language-models.md) | Gender association audits usually score cues in isolation, although the association expressed by a language model m... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-29-compositional-gender-associations-in-language-models/) | [arXiv (cs.CL)](https://arxiv.org/abs/2612.41493) |
| `2026-12-29` | LLMs & Foundation Models | [AutoResearch-SQL: Metin-SQL Model İyileştirme için LLM Ajanlarının Değerlendirilmesi](src/content/news/2026-12-29-autoresearch-sql-evaluating-llm-agents-for-text-to-sql.md) | AutoResearch-SQL, metin-SQL modellerini geliştirmede LLM ajanlarının kararlarını incelemek üzere tanıtıldı. Çalışma... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-29-autoresearch-sql-evaluating-llm-agents-for-text-to-sql/) | [arXiv (cs.CL)](https://arxiv.org/abs/2612.41495) |
| `2026-12-29` | LLMs & Foundation Models | [2026 Yılındaki En Büyük 60 Duyurumuz](src/content/news/2026-12-29-60-of-our-biggest-announcements-in.md) | Gemini 4, Gemini Omni ve Pixel 11 dahil olmak üzere, 2026 yılındaki en önemli 60 Google yapay zeka lansmanını içere... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-29-60-of-our-biggest-announcements-in/) | [Google AI Blog](https://blog.google/innovation-and-ai/technology/ai/google-announcements-recap-2026) |
| `2026-12-28` | Industry & Startups | [OpenAI için Amazon Bedrock Yönetilen Aracıları Tanıtıldı (Önizleme)](src/content/news/2026-12-29-introducing-amazon-bedrock-managed-agents-for.md) | Amazon Bedrock Yönetilen Aracıları için OpenAI (BMA), çıkarım ve oturum durumunu Amazon Bedrock'ta tutarken durum b... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-29-introducing-amazon-bedrock-managed-agents-for/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview) |
| `2026-12-28` | Industry & Startups | [WEX, Amazon Bedrock AgentCore Üzerinde Ortak MCP Ağ Geçidi Kurdu](src/content/news/2026-12-28-how-wex-built-a-shared-identity-aware.md) | WEX ve AWS Professional Services, yaklaşık 6.500 kişi ile yapay zeka ajanlarına Okta kimlik doğrulamalı kurumsal si... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-28-how-wex-built-a-shared-identity-aware/) | [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore) |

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
