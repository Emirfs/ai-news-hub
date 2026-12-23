---
title: "It Takes Two to Match: Co-Evolving Generative Retriever with Reinforcement Learning"
description: "Retrieval is the first stage of modern search and advertising systems, selecting a candidate set from a large item universe for downstream ranking and auction."
pubDate: 2026-12-22
category: "AI Research"
tags: ["AI Research"]
author: "Neural Pulse AI"
sourceUrl: "https://machinelearning.apple.com/research/co-evolving-generative-retriever"
sourceName: "Apple ML Research"
isWeeklyDigest: false
sourcePolicy: primary
keyTakeaways:
  - "Retrieval is the first stage of modern search and advertising systems, selecting a candidate set from a large item universe for downstream ranking and auction."
  - "Recent work increasingly leverages LLMs to improve retrieval through query expansion, data synthesis, and retrieval-feedback training."
  - "However, the generative component is typically used for query-side augmentation, while final matching is still delegated to a downstream retriever."
---

### Source-attributed summary

This summary uses the published excerpt from Apple ML Research. It has not been independently fact-checked by Neural Pulse.

Retrieval is the first stage of modern search and advertising systems, selecting a candidate set from a large item universe for downstream ranking and auction. Recent work increasingly leverages LLMs to improve retrieval through query expansion, data synthesis, and retrieval-feedback training. However, the generative component is typically used for query-side augmentation, while final matching is still delegated to a downstream retriever. We introduce CoGR, a retrieval framework that instead trains LLMs to directly construct retrieval representations on both query and item sides. Each…

[Read the original source](https://machinelearning.apple.com/research/co-evolving-generative-retriever) for the full context.
