---
title: "From Atomic Contention to 100x Speedups: Redesigning PyTorch’s index_select Backward on AMD GPUs"
description: "Meta and AMD contributors redesigned PyTorch's index_select backward path on AMD GPUs to eliminate severe atomic-addition contention."
pubDate: 2026-12-29
category: "Open Source AI"
tags: ["PyTorch", "AMD", "GPUs", "Meta"]
author: "Neural Pulse AI"
sourceUrl: "https://pytorch.org/blog/from-atomic-contention-to-100x-speedups-redesigning-pytorchs-index_select-backward-on-amd-gpus"
sourceName: "PyTorch Blog"
isWeeklyDigest: false
sourcePolicy: primary
keyTakeaways:
  - "Meta and AMD contributors redesigned PyTorch's index_select backward path on AMD GPUs."
  - "The update eliminates severe atomic-addition contention on duplicate-heavy recommendation model batches."
translations: {"tr": {"title": "Atomik Çekişmeden 100 Kat Hızlanmaya: AMD GPU'larda PyTorch'un index_select Geri Yolu Yeniden Tasarlanıyor", "description": "Meta ve AMD katkıda bulunanları, yinelenen ağırlıklı öneri modeli gruplarındaki şiddetli atomik toplama çekişmesini ortadan kaldırmak için PyTorch'un index_select geri yolunu AMD GPU'larda yeniden tasarladı.", "keyTakeaways": ["Meta ve AMD katkıda bulunanları PyTorch'un index_select geri yolunu AMD GPU'larda yeniden tasarladı.", "Bu çalışma, yinelenen ağırlıklı öneri modeli gruplarındaki şiddetli atomik toplama çekişmesini ortadan kaldırmayı amaçlıyor."]}}
---

### Source-attributed summary

This summary uses the published excerpt from PyTorch Blog. It has not been independently fact-checked by Neural Pulse.

Meta and AMD contributors redesigned PyTorch&#x27;s index_select backward path on AMD GPUs to eliminate severe atomic-addition contention. This redesign targets duplicate-heavy recommendation model batches on AMD Instinct MI300X and MI350X hardware.

[Read the original source](https://pytorch.org/blog/from-atomic-contention-to-100x-speedups-redesigning-pytorchs-index_select-backward-on-amd-gpus) for the full context.
