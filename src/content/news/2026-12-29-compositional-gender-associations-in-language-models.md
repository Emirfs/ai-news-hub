---
title: "Compositional Gender Associations in Language Models"
description: "Gender association audits usually score cues in isolation, although the association expressed by a language model may depend on how cues are combined."
pubDate: 2026-12-29
category: "LLMs & Foundation Models"
tags: ["Open Source"]
author: "Neural Pulse AI"
sourceUrl: "https://arxiv.org/abs/2612.41493"
sourceName: "arXiv (cs.CL)"
isWeeklyDigest: false
sourcePolicy: primary
keyTakeaways:
  - "Gender association audits usually score cues in isolation, although the association expressed by a language model may depend on how cues are combined."
  - "We ask whether isolated cue effects suffice to predict the realized association in a joint context."
  - "We introduce Midpoint-to-Contrast (M2C), which separates cue-conditioned association from additive effects shared by matched texts and predicts their representation contrast from their midpoint."
---

### Source-attributed summary

This summary uses the published excerpt from arXiv (cs.CL). It has not been independently fact-checked by Neural Pulse.

Gender association audits usually score cues in isolation, although the association expressed by a language model may depend on how cues are combined. We ask whether isolated cue effects suffice to predict the realized association in a joint context. We introduce Midpoint-to-Contrast (M2C), which separates cue-conditioned association from additive effects shared by matched texts and predicts their representation contrast from their midpoint. Across six instruction-tuned models and 138 unseen cue compositions, we find that cue conflict exposes the limitations of isolated measurements. Aligned cues are often close to additive, whereas in conflicting occupation--hobby combinations a cue with weaker isolated association can prevail over a stronger one. Learned cue weights explain much of this directional pattern, but even after calibration on composition training folds, predictions from joint representations outperform weighted and quadratic models of isolated scores. Across all six models, the improvement in $R^2$ over learned weighted addition ranges from 0.045 to 0.311.

[Read the original source](https://arxiv.org/abs/2612.41493) for the full context.
