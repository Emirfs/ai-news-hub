---
title: "How Many Agents Can an LLM Route Over? Accuracy, Latency, and Cost in a Production Multi-Agent Routing System"
description: "With the rapid increase in sub-agents (tools, or skills), routing at scale becomes a critical bottleneck in building effective multi-agent systems."
pubDate: 2026-12-30
category: "AI Research"
tags: ["Agents", "AWS", "Systems"]
author: "Neural Pulse AI"
sourceUrl: "https://arxiv.org/abs/2612.45484"
sourceName: "arXiv (cs.AI)"
isWeeklyDigest: false
sourcePolicy: primary
keyTakeaways:
  - "With the rapid increase in sub-agents (tools, or skills), routing at scale becomes a critical bottleneck in building effective multi-agent systems."
  - "Listing all sub-agents in the native function-calling interface or prompts fails at scale due to limited context length, attention degradation, and prohibitive latency and cost."
  - "Several work investigated finetuning retrieval models with a large collection of curated tool-use datasets or enriching embedded texts with agent pre-execution traces."
---

### Source-attributed summary

This summary uses the published excerpt from arXiv (cs.AI). It has not been independently fact-checked by Neural Pulse.

With the rapid increase in sub-agents (tools, or skills), routing at scale becomes a critical bottleneck in building effective multi-agent systems. Listing all sub-agents in the native function-calling interface or prompts fails at scale due to limited context length, attention degradation, and prohibitive latency and cost. Several work investigated finetuning retrieval models with a large collection of curated tool-use datasets or enriching embedded texts with agent pre-execution traces. However, these solutions are not deployment friendly in practical applications. The current work employs a three-staged, training-free approach that combines semantic search, cross-encoder reranker and LLM selection, all using the off-the-shelf models. The approach is validated on an internal, real-world enterprise routing dataset (1.2K+ sub-agents) curated from the production traffic at AWS Support. The results demonstrate that the three-stage approach strike balance between routing performance, latency and cost despite its simplicity, elevating the routing performance of the smaller Haiku 4.5 model to Opus 4.8 level with only 10% of the Opus model cost.

[Read the original source](https://arxiv.org/abs/2612.45484) for the full context.
