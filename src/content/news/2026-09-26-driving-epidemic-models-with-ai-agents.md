---
title: "Driving Epidemic Models with AI Agents: the Epydemix Agent Framework"
description: "Artificial Intelligence agents based on large language models provide convenient natural language interfaces to scientific software, but reliability is not automatic."
pubDate: 2026-09-25
category: "AI Research"
tags: ["Agents", "Open Source"]
author: "Neural Pulse AI"
sourceUrl: "https://arxiv.org/abs/2609.28692"
sourceName: "arXiv (cs.AI)"
isWeeklyDigest: false
sourcePolicy: primary
keyTakeaways:
  - "Artificial Intelligence agents based on large language models provide convenient natural language interfaces to scientific software, but reliability is not automatic."
  - "Here we introduce the Epydemix Agent Framework, an additive layer over Epydemix, an open-source Python library for stochastic compartmental epidemic modeling."
  - "The framework extends the library with four capabilities to facilitate interaction with an AI agent: discovery of available models and parameters, preventive validation of a declarative scenario specification, execution through tested library code, and inspectability of results."
---

### Source-attributed summary

This summary uses the published excerpt from arXiv (cs.AI). It has not been independently fact-checked by Neural Pulse.

Artificial Intelligence agents based on large language models provide convenient natural language interfaces to scientific software, but reliability is not automatic. Here we introduce the Epydemix Agent Framework, an additive layer over Epydemix, an open-source Python library for stochastic compartmental epidemic modeling. The framework extends the library with four capabilities to facilitate interaction with an AI agent: discovery of available models and parameters, preventive validation of a declarative scenario specification, execution through tested library code, and inspectability of results. These capabilities let an agent handle the entire modeling process, from the natural-language description of the scenario to quantitative results, figures, and interpretation of findings without writing custom code. Each step reads input files and saves results in a separate output bundle, making the process auditable and reproducible. First, we show the end-to-end workflow with a case study comparing vaccination strategies for a novel respiratory virus.

[Read the original source](https://arxiv.org/abs/2609.28692) for the full context.
