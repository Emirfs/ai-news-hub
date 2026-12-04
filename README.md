<div align="center">

<a href="https://emirfs.github.io/ai-news-hub/"><img src="public/og-image.svg" alt="Neural Pulse — Autonomous AI Newsroom & MCP Server" width="100%" /></a>

# ⚡ Neural Pulse — Autonomous AI Newsroom & MCP Server

**Zero-cost, source-linked AI newsroom, open-source repo radar, static JSON API, and MCP server — running 100% on GitHub Actions & Astro.**

[![Live Site](https://img.shields.io/badge/Live_Site-Neural_Pulse-b91c1c?style=for-the-badge&logo=astro&logoColor=white)](https://emirfs.github.io/ai-news-hub/)
[![CI](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/ci.yml?branch=main&label=CI&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/ci.yml)
[![Deploy Pages](https://img.shields.io/github/actions/workflow/status/Emirfs/ai-news-hub/deploy-pages.yml?branch=main&label=Pages&style=for-the-badge)](https://github.com/Emirfs/ai-news-hub/actions/workflows/deploy-pages.yml)
[![Stories](https://img.shields.io/badge/Indexed_Stories-392-111827?style=for-the-badge)](ARCHIVE.md)
[![Official Feeds](https://img.shields.io/badge/Official_Feeds-26-0f766e?style=for-the-badge)](#architecture)
[![MCP Ready](https://img.shields.io/badge/MCP-Server_Ready-ea580c?style=for-the-badge)](#connect-via-mcp-claude-cursor-windsurf)
[![GitHub Stars](https://img.shields.io/github/stars/Emirfs/ai-news-hub?style=for-the-badge&color=f59e0b)](https://github.com/Emirfs/ai-news-hub/stargazers)

[🌐 Live Web App](https://emirfs.github.io/ai-news-hub/) · [📡 RSS Feed](https://emirfs.github.io/ai-news-hub/rss.xml) · [🔌 JSON API](https://emirfs.github.io/ai-news-hub/api/news.json) · [🤖 MCP Server](#connect-via-mcp-claude-cursor-windsurf) · [🚀 Submit Repo](https://github.com/Emirfs/ai-news-hub/issues/new?title=%5BProject+Submission%5D+Your+AI+Repo&body=%2A%2ARepository+URL%3A%2A%2A+https%3A%2F%2Fgithub.com%2F...%0A%2A%2AProject+Description%3A%2A%2A+What+does+your+AI+project+do%3F) · [📚 Full Archive (392)](ARCHIVE.md)

**Language Guides:** [English](README.en.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [中文](README.zh.md) · [Italiano](README.it.md) · [Deutsch](README.de.md)

</div>

---

## ✨ Why Neural Pulse?

- **26 Official Primary Feeds + Community Discovery** — Monitors Anthropic (`/news`, `/research`, `/engineering`), OpenAI, Google DeepMind & Research, Apple ML, Microsoft Research, Meta AI, AWS ML, NVIDIA, Qwen, Hugging Face, Ollama, Together AI, PyTorch, GitHub, Cloudflare, MIT, Stanford SAIL, Berkeley BAIR, arXiv (`cs.AI`, `cs.LG`, `cs.CL`, `cs.RO`), plus Hacker News, Reddit & X/Twitter.
- **Zero Server Cost (`$0/month`)** — Pure Python stdlib pipeline on GitHub Actions + static Astro site on GitHub Pages.
- **Built-in MCP Server & Static JSON API** — Query latest AI news, weekly digests, and trending GitHub repos directly inside Claude Desktop, Cursor, Windsurf, or any AI agent.
- **Open-Source Radar with 7-Day Star Velocity** — Tracks both major AI repos and indie `<500★` hidden gems with rolling 7-day star gains.
- **Fast Newspaper UX** — Light/Dark mode (system-aware), instant `Ctrl+K` search across articles & repos, category/source/date filters, bookmarks, clickable tag & source archives, and 6-language UI.

> **Transparency note:** Every story links directly to its dated original source. Latest indexed date: `2026-12-03` · Source availability does not constitute independent fact-checking.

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
| `2026-12-03` | LLMs & Foundation Models | [Intuit and OpenAI build NightFalcon to secure complex workflows](src/content/news/2026-12-03-intuit-and-openai-build-nightfalcon-to.md) | NightFalcon combines Intuit’s business context with OpenAI’s cyber capabilities to automate investigations and guid... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-03-intuit-and-openai-build-nightfalcon-to/) | [OpenAI News](https://openai.com/business/customer-stories/intuit) |
| `2026-12-02` | AI Research | [The demand for frontier intelligence](src/content/news/2026-12-03-the-demand-for-frontier-intelligence.md) | OpenAI Economic Research examines how business use of frontier reasoning models is growing and how usage varies acr... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-03-the-demand-for-frontier-intelligence/) | [OpenAI News](https://openai.com/index/the-demand-for-frontier-intelligence) |
| `2026-12-02` | Robotics & Hardware | [NVIDIA’s Rev Lebaredian: America’s Factory Comeback Pairs Humans With Machines](src/content/news/2026-12-02-nvidias-rev-lebaredian-americas-factory-comeback.md) | The last few technology waves were digital. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-02-nvidias-rev-lebaredian-americas-factory-comeback/) | [NVIDIA AI Blog](https://blogs.nvidia.com/blog/gtc-washington-dc-rev-lebaredian) |
| `2026-12-02` | LLMs & Foundation Models | [Bringing dots to more people in ChatGPT](src/content/news/2026-12-02-bringing-dots-to-more-people-in.md) | Dots are now available with ChatGPT Plus worldwide. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-02-bringing-dots-to-more-people-in/) | [OpenAI News](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt) |
| `2026-12-01` | LLMs & Foundation Models | [OpenAI and AWS expand partnership at re:Invent](src/content/news/2026-12-01-openai-and-aws-expand-partnership-at.md) | OpenAI and AWS are expanding their partnership to help enterprises strengthen cyber defenses and bring AI into prod... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-01-openai-and-aws-expand-partnership-at/) | [OpenAI News](https://openai.com/index/openai-aws-reinvent-2026) |
| `2026-12-01` | Robotics & Hardware | [NVIDIA and AWS Bring Vera Rubin to General Availability on Amazon EC2, Advancing Agentic and Physical AI](src/content/news/2026-12-01-nvidia-and-aws-bring-vera-rubin.md) | Amazon EC2 P7 UltraServers and instances powered by NVIDIA Vera Rubin become generally available, while software in... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-01-nvidia-and-aws-bring-vera-rubin/) | [NVIDIA AI Blog](https://blogs.nvidia.com/blog/aws-vera-rubin-general-availability-amazon-ec2-agentic-physical-ai) |
| `2026-11-30` | LLMs & Foundation Models | [People must remain in control of the future](src/content/news/2026-12-01-people-must-remain-in-control-of.md) | OpenAI proposes a starting point for shared AI safety standards to help ensure people remain in control as AI becom... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-01-people-must-remain-in-control-of/) | [OpenAI News](https://openai.com/index/people-must-remain-in-control-of-the-future) |
| `2026-11-30` | LLMs & Foundation Models | [Netomi unlocks the agentic web for the enterprise](src/content/news/2026-12-01-netomi-unlocks-the-agentic-web-for.md) | Netomi’s Agentic Digital Experience Studio uses OpenAI’s frontier intelligence to shape a brand’s digital world as ... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-12-01-netomi-unlocks-the-agentic-web-for/) | [OpenAI News](https://openai.com/business/customer-stories/netomi-2026) |
| `2026-11-29` | Weekly Digest | 📋 **[Digest]** [AI news this week: 17 source-linked stories](src/content/news/2026-11-29-weekly-ai-briefing-w47.md) | A dated list of 17 AI stories with links to their original sources. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-11-29-weekly-ai-briefing-w47/) | Neural Pulse |
| `2026-11-27` | AI Research | [What, Who, and When: Structured Harm Assessment for Mental Health Safety via Short Reasoning](src/content/news/2026-11-27-what-who-and-when-structured-harm.md) | The growing use of large language models (LLMs) for mental health support raises important safety concerns. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-11-27-what-who-and-when-structured-harm/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.33263) |
| `2026-11-27` | AI Research | [General-Purpose Decision Models for AI Configuration Tuning](src/content/news/2026-11-27-general-purpose-decision-models-for-ai-configuration.md) | AI configuration tuning searches for settings that improve the performance of AI systems under a limited budget. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-11-27-general-purpose-decision-models-for-ai-configuration/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.33190) |
| `2026-11-27` | AI Research | [Context Scaling: A New Frontier of AI Scaling](src/content/news/2026-11-27-context-scaling-a-new-frontier-of.md) | Many failures of deployed AI arise not from weak inference but from a mismatch between the state a task depends on ... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-11-27-context-scaling-a-new-frontier-of/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.33160) |
| `2026-11-27` | AI Research | [Constraint-Aware Test-Time Scoring for LLM and VLM Candidate Selection](src/content/news/2026-11-27-constraint-aware-test-time-scoring-for-llm-and.md) | When an LLM or VLM produces several candidate answers, picking the best one usually relies on the model&#x27;s own ... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-11-27-constraint-aware-test-time-scoring-for-llm-and/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.33161) |
| `2026-11-27` | AI Research | [Certify What You Plant: Shortcut-Free Proof Depth in Logical Reasoning Data](src/content/news/2026-11-27-certify-what-you-plant-shortcut-free-proof.md) | Abstract page for arXiv paper 2611.33303: Certify What You Plant: Shortcut-Free Proof Depth in Logical Reasoning Da... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-11-27-certify-what-you-plant-shortcut-free-proof/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.33303) |
| `2026-11-27` | AI Research | [AutoformBench: A Lean Formalization Benchmark for Advanced Mathematics](src/content/news/2026-11-27-autoformbench-a-lean-formalization-benchmark-for.md) | Abstract page for arXiv paper 2611.33165: AutoformBench: A Lean Formalization Benchmark for Advanced Mathematics | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-11-27-autoformbench-a-lean-formalization-benchmark-for/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.33165) |
| `2026-11-26` | AI Research | [MOZAIC: An Audio-Video Deepfake Benchmark for Telling What Is Fake](src/content/news/2026-11-26-mozaic-an-audio-video-deepfake-benchmark-for.md) | Audio-video (AV) deepfakes can fake the face, the voice, or both. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-11-26-mozaic-an-audio-video-deepfake-benchmark-for/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.31301) |
| `2026-11-26` | AI Research | [Irreducible Governance Structure for Autonomous Agent Systems: Fair Allocation, Strategy-Proofness, and Multi-Scale Composition](src/content/news/2026-11-26-irreducible-governance-structure-for-autonomous-agent.md) | Autonomous agent governance is commonly framed as a problem of enforcing correct execution. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-11-26-irreducible-governance-structure-for-autonomous-agent/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.31284) |
| `2026-11-26` | AI Research | [Conservative Overlap Fuzzy Rough Sets for Incomplete Data](src/content/news/2026-11-26-conservative-overlap-fuzzy-rough-sets-for.md) | Attribute reduction in incomplete information systems is difficult because missing values break the equivalence-cla... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-11-26-conservative-overlap-fuzzy-rough-sets-for/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.31329) |
| `2026-11-26` | AI Research | [Beyond Static Charts: Benchmarking Interactive Chart-to-Code Generation for MLLMs](src/content/news/2026-11-26-beyond-static-charts-benchmarking-interactive-chart-to-code.md) | In recent years, multimodal large language models (MLLMs) have achieved significant progress in chart-to-code gener... | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-11-26-beyond-static-charts-benchmarking-interactive-chart-to-code/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.31345) |
| `2026-11-24` | LLMs & Foundation Models | [GPT-6 models demonstrate intrinsic protein-design capabilities](src/content/news/2026-11-25-gpt-6-models-demonstrate-intrinsic-protein-design-capabilities.md) | GPT-6 models design protein structures and sequences using reasoning and code. | [Read Online](https://emirfs.github.io/ai-news-hub/news/2026-11-25-gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/) | [OpenAI News](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities) |

> 📚 Looking for older coverage? Browse all **392** indexed stories in [ARCHIVE.md](ARCHIVE.md) or search interactively on the [live website](https://emirfs.github.io/ai-news-hub/).

<details>
<summary>🇹🇷 <strong>Türkçe — En Son 20 Haber ve Özetler</strong></summary>

> **Ne İşe Yarar:** Neural Pulse 26 resmî kaynaktan yapay zekâ haberlerini otomatik tarar, kaynak bağlantısıyla yayımlar ve MCP + JSON API sunar. Toplam haber: `392` ([Tam Arşiv](ARCHIVE.md)).

| Tarih | Kategori | Haber Başlığı (.md Dosyası) | Özet | Canlı Okuma | Orijinal Kaynak |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-03` | LLMs & Foundation Models | [Intuit and OpenAI build NightFalcon to secure complex workflows](src/content/news/2026-12-03-intuit-and-openai-build-nightfalcon-to.md) | NightFalcon combines Intuit’s business context with OpenAI’s cyber capabilities to automate investigations and guid... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-03-intuit-and-openai-build-nightfalcon-to/) | [OpenAI News](https://openai.com/business/customer-stories/intuit) |
| `2026-12-02` | AI Research | [The demand for frontier intelligence](src/content/news/2026-12-03-the-demand-for-frontier-intelligence.md) | OpenAI Economic Research examines how business use of frontier reasoning models is growing and how usage varies acr... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-03-the-demand-for-frontier-intelligence/) | [OpenAI News](https://openai.com/index/the-demand-for-frontier-intelligence) |
| `2026-12-02` | Robotics & Hardware | [NVIDIA’s Rev Lebaredian: America’s Factory Comeback Pairs Humans With Machines](src/content/news/2026-12-02-nvidias-rev-lebaredian-americas-factory-comeback.md) | The last few technology waves were digital. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-02-nvidias-rev-lebaredian-americas-factory-comeback/) | [NVIDIA AI Blog](https://blogs.nvidia.com/blog/gtc-washington-dc-rev-lebaredian) |
| `2026-12-02` | LLMs & Foundation Models | [Bringing dots to more people in ChatGPT](src/content/news/2026-12-02-bringing-dots-to-more-people-in.md) | Dots are now available with ChatGPT Plus worldwide. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-02-bringing-dots-to-more-people-in/) | [OpenAI News](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt) |
| `2026-12-01` | LLMs & Foundation Models | [OpenAI and AWS expand partnership at re:Invent](src/content/news/2026-12-01-openai-and-aws-expand-partnership-at.md) | OpenAI and AWS are expanding their partnership to help enterprises strengthen cyber defenses and bring AI into prod... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-01-openai-and-aws-expand-partnership-at/) | [OpenAI News](https://openai.com/index/openai-aws-reinvent-2026) |
| `2026-12-01` | Robotics & Hardware | [NVIDIA and AWS Bring Vera Rubin to General Availability on Amazon EC2, Advancing Agentic and Physical AI](src/content/news/2026-12-01-nvidia-and-aws-bring-vera-rubin.md) | Amazon EC2 P7 UltraServers and instances powered by NVIDIA Vera Rubin become generally available, while software in... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-01-nvidia-and-aws-bring-vera-rubin/) | [NVIDIA AI Blog](https://blogs.nvidia.com/blog/aws-vera-rubin-general-availability-amazon-ec2-agentic-physical-ai) |
| `2026-11-30` | LLMs & Foundation Models | [People must remain in control of the future](src/content/news/2026-12-01-people-must-remain-in-control-of.md) | OpenAI proposes a starting point for shared AI safety standards to help ensure people remain in control as AI becom... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-01-people-must-remain-in-control-of/) | [OpenAI News](https://openai.com/index/people-must-remain-in-control-of-the-future) |
| `2026-11-30` | LLMs & Foundation Models | [Netomi unlocks the agentic web for the enterprise](src/content/news/2026-12-01-netomi-unlocks-the-agentic-web-for.md) | Netomi’s Agentic Digital Experience Studio uses OpenAI’s frontier intelligence to shape a brand’s digital world as ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-12-01-netomi-unlocks-the-agentic-web-for/) | [OpenAI News](https://openai.com/business/customer-stories/netomi-2026) |
| `2026-11-29` | Weekly Digest | 📋 **[Haftalık Bülten]** [AI news this week: 17 source-linked stories](src/content/news/2026-11-29-weekly-ai-briefing-w47.md) | A dated list of 17 AI stories with links to their original sources. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-11-29-weekly-ai-briefing-w47/) | Neural Pulse |
| `2026-11-27` | AI Research | [What, Who, and When: Structured Harm Assessment for Mental Health Safety via Short Reasoning](src/content/news/2026-11-27-what-who-and-when-structured-harm.md) | The growing use of large language models (LLMs) for mental health support raises important safety concerns. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-11-27-what-who-and-when-structured-harm/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.33263) |
| `2026-11-27` | AI Research | [General-Purpose Decision Models for AI Configuration Tuning](src/content/news/2026-11-27-general-purpose-decision-models-for-ai-configuration.md) | AI configuration tuning searches for settings that improve the performance of AI systems under a limited budget. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-11-27-general-purpose-decision-models-for-ai-configuration/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.33190) |
| `2026-11-27` | AI Research | [Context Scaling: A New Frontier of AI Scaling](src/content/news/2026-11-27-context-scaling-a-new-frontier-of.md) | Many failures of deployed AI arise not from weak inference but from a mismatch between the state a task depends on ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-11-27-context-scaling-a-new-frontier-of/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.33160) |
| `2026-11-27` | AI Research | [Constraint-Aware Test-Time Scoring for LLM and VLM Candidate Selection](src/content/news/2026-11-27-constraint-aware-test-time-scoring-for-llm-and.md) | When an LLM or VLM produces several candidate answers, picking the best one usually relies on the model&#x27;s own ... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-11-27-constraint-aware-test-time-scoring-for-llm-and/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.33161) |
| `2026-11-27` | AI Research | [Certify What You Plant: Shortcut-Free Proof Depth in Logical Reasoning Data](src/content/news/2026-11-27-certify-what-you-plant-shortcut-free-proof.md) | Abstract page for arXiv paper 2611.33303: Certify What You Plant: Shortcut-Free Proof Depth in Logical Reasoning Da... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-11-27-certify-what-you-plant-shortcut-free-proof/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.33303) |
| `2026-11-27` | AI Research | [AutoformBench: A Lean Formalization Benchmark for Advanced Mathematics](src/content/news/2026-11-27-autoformbench-a-lean-formalization-benchmark-for.md) | Abstract page for arXiv paper 2611.33165: AutoformBench: A Lean Formalization Benchmark for Advanced Mathematics | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-11-27-autoformbench-a-lean-formalization-benchmark-for/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.33165) |
| `2026-11-26` | AI Research | [MOZAIC: An Audio-Video Deepfake Benchmark for Telling What Is Fake](src/content/news/2026-11-26-mozaic-an-audio-video-deepfake-benchmark-for.md) | Audio-video (AV) deepfakes can fake the face, the voice, or both. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-11-26-mozaic-an-audio-video-deepfake-benchmark-for/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.31301) |
| `2026-11-26` | AI Research | [Irreducible Governance Structure for Autonomous Agent Systems: Fair Allocation, Strategy-Proofness, and Multi-Scale Composition](src/content/news/2026-11-26-irreducible-governance-structure-for-autonomous-agent.md) | Autonomous agent governance is commonly framed as a problem of enforcing correct execution. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-11-26-irreducible-governance-structure-for-autonomous-agent/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.31284) |
| `2026-11-26` | AI Research | [Conservative Overlap Fuzzy Rough Sets for Incomplete Data](src/content/news/2026-11-26-conservative-overlap-fuzzy-rough-sets-for.md) | Attribute reduction in incomplete information systems is difficult because missing values break the equivalence-cla... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-11-26-conservative-overlap-fuzzy-rough-sets-for/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.31329) |
| `2026-11-26` | AI Research | [Beyond Static Charts: Benchmarking Interactive Chart-to-Code Generation for MLLMs](src/content/news/2026-11-26-beyond-static-charts-benchmarking-interactive-chart-to-code.md) | In recent years, multimodal large language models (MLLMs) have achieved significant progress in chart-to-code gener... | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-11-26-beyond-static-charts-benchmarking-interactive-chart-to-code/) | [arXiv (cs.AI)](https://arxiv.org/abs/2611.31345) |
| `2026-11-24` | LLMs & Foundation Models | [GPT-6 models demonstrate intrinsic protein-design capabilities](src/content/news/2026-11-25-gpt-6-models-demonstrate-intrinsic-protein-design-capabilities.md) | GPT-6 models design protein structures and sequences using reasoning and code. | [Web'de Oku](https://emirfs.github.io/ai-news-hub/news/2026-11-25-gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/) | [OpenAI News](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities) |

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
