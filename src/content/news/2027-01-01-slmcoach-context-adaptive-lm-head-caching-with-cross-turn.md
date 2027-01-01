---
title: "SLMCoach: Context-Adaptive LM-Head Caching with Cross-Turn Reuse for Efficient Small Language Model Inference"
description: "SLMCoach is a context-adaptive framework designed to improve multi-turn small language model inference on edge devices."
pubDate: 2027-01-01
category: "AI Research"
tags: ["SLMs", "Inference", "Edge Devices", "Caching"]
author: "Neural Pulse AI"
sourceUrl: "https://arxiv.org/abs/2612.49216"
sourceName: "arXiv (cs.AI)"
isWeeklyDigest: false
sourcePolicy: primary
keyTakeaways:
  - "The language modeling head constitutes a substantial bottleneck in small language model inference."
  - "SLMCoach exploits contextual continuity across dialogue turns to reduce redundant parameter movement."
  - "The framework selectively retains high-reuse LM-head rows within a budget-constrained cache."
translations: {"tr": {"title": "SLMCoach: Küçük Dil Modeli Çıkarımı İçin Bağlama Uyarlanabilir LM-Head Önbellekleme", "description": "SLMCoach, çok turlu diyaloglar sırasındaki bağlamsal süreklilikten yararlanarak küçük dil modellerinde bellek ve veri taşıma darboğazlarını azaltan yeni bir çerçevedir.", "keyTakeaways": ["Dil modelleme başlığı, küçük dil modeli çıkarımında önemli bir darboğaz oluşturur.", "SLMCoach, bütçe kısıtlı bir önbellek kullanarak yinelenen parametre hareketini azaltır."]}}
---

### Source-attributed summary

This summary uses the published excerpt from arXiv (cs.AI). It has not been independently fact-checked by Neural Pulse.

SLMCoach is a context-adaptive framework designed to improve multi-turn small language model inference on edge devices. It addresses the memory and data-movement bottleneck of the language modeling head by selectively caching and incrementally updating rows across dialogue turns.

[Read the original source](https://arxiv.org/abs/2612.49216) for the full context.
