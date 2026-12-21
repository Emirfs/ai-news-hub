---
title: "Performant Profiling: Mapping CUDA Graph Kernels to Fully Qualified PyTorch Layer Names"
description: "Tuning performance in frameworks like SGLang, TensorRT-LLM, or vLLM often results in profiler traces showing kernels without PyTorch layer names."
pubDate: 2026-12-16
category: "Open Source AI"
tags: ["PyTorch", "CUDA", "Performance Profiling"]
author: "Neural Pulse AI"
sourceUrl: "https://pytorch.org/blog/performant-profiling-mapping-cuda-graph-kernels-to-fully-qualified-pytorch-layer-names"
sourceName: "PyTorch Blog"
isWeeklyDigest: false
sourcePolicy: primary
keyTakeaways:
  - "Profiler traces for SGLang, TensorRT-LLM, and vLLM often lack PyTorch layer information for kernels."
  - "Mapping CUDA graph kernels to fully qualified PyTorch layer names addresses performance profiling challenges."
translations: {"tr": {"title": "Performans Profil Oluşturma: CUDA Grafik Çekirdeklerini Tam Nitelikli PyTorch Katman Adlarına Eşleme", "description": "SGLang, TensorRT-LLM veya vLLM'de performans ayarlaması yaparken, profiler izlemelerinde hangi çekirdeğin hangi PyTorch katmanından geldiği görünmeyebilir. Bu sorun, CUDA grafik çekirdeklerinin tam nitelikli PyTorch katman adlarına eşlenmesiyle ele alınmaktadır.", "keyTakeaways": ["SGLang, TensorRT-LLM ve vLLM profil izlemeleri genellikle çekirdekler için PyTorch katman bilgisi içermez.", "CUDA grafik çekirdeklerini tam nitelikli PyTorch katman adlarına eşlemek profil oluşturmayı geliştirir."]}}
---

### Source-attributed summary

This summary uses the published excerpt from PyTorch Blog. It has not been independently fact-checked by Neural Pulse.

Tuning performance in frameworks like SGLang, TensorRT-LLM, or vLLM often results in profiler traces showing kernels without PyTorch layer names. A new approach maps CUDA graph kernels to fully qualified PyTorch layer names to improve profiling.

[Read the original source](https://pytorch.org/blog/performant-profiling-mapping-cuda-graph-kernels-to-fully-qualified-pytorch-layer-names) for the full context.
