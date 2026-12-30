---
title: "Faster Muse Spark Open decoding on AMD MI350X with TLX kernels"
description: "TLX kernels significantly improve the time per output token for Muse Spark Open on AMD MI350X hardware."
pubDate: 2026-12-30
category: "Open Source AI"
tags: ["AMD MI350X", "TLX Kernels", "PyTorch", "Muse Spark Open"]
author: "Neural Pulse AI"
sourceUrl: "https://pytorch.org/blog/faster-muse-spark-open-decoding-on-amd-mi350x-with-tlx-kernels"
sourceName: "PyTorch Blog"
isWeeklyDigest: false
sourcePolicy: primary
keyTakeaways:
  - "TLX kernels improve time per output token for Muse Spark Open on 8x AMD MI350X."
  - "Performance increases by 19–61% at batch sizes 1–64 compared to stock SGLang 1.0.0."
translations: {"tr": {"title": "TLX çekirdekleri ile AMD MI350X üzerinde daha hızlı Muse Spark Open kod çözme", "description": "TLX çekirdekleri, standart SGLang 1.0.0 ile karşılaştırıldığında AMD MI350X üzerinde Muse Spark Open'ın çıkış tokeni başına süresini 1 ila 64 toplu iş boyutunda yüzde 19 ile 61 arasında iyileştiriyor.", "keyTakeaways": ["TLX çekirdekleri 8x AMD MI350X üzerinde Muse Spark Open'ın performansını artırır.", "Standart SGLang 1.0.0'a göre yüzde 19-61 oranında iyileşme sağlanır."]}}
---

### Source-attributed summary

This summary uses the published excerpt from PyTorch Blog. It has not been independently fact-checked by Neural Pulse.

TLX kernels significantly improve the time per output token for Muse Spark Open on AMD MI350X hardware. The optimization yields performance gains ranging from 19 to 61 percent at batch sizes between 1 and 64 compared to stock SGLang 1.0.0.

[Read the original source](https://pytorch.org/blog/faster-muse-spark-open-decoding-on-amd-mi350x-with-tlx-kernels) for the full context.
