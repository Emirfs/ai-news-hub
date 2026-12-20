---
title: "PhotoPeel: Decomposing Photos into Multiple Layers"
description: "PhotoPeel is a new method for image layer decomposition that separates photos into editable RGBA foreground layers and a background image."
pubDate: 2026-12-16
category: "AI Research"
tags: ["PhotoPeel", "Image Processing", "Diffusion Models"]
author: "Neural Pulse AI"
sourceUrl: "https://machinelearning.apple.com/research/photopeel-layer-decomposition"
sourceName: "Apple ML Research"
isWeeklyDigest: false
sourcePolicy: primary
keyTakeaways:
  - "Image layer decomposition converts images into editable RGBA foreground layers and a background."
  - "PhotoPeel adapts a pretrained diffusion transformer while keeping its original RGB-VAE frozen."
  - "Foreground alpha mattes are represented as grayscale images to utilize the existing VAE."
translations: {"tr": {"title": "PhotoPeel: Fotoğrafları Birden Fazla Katmana Ayırma", "description": "PhotoPeel, orijinal RGB-VAE'yi dondurulmuş halde tutarak önceden eğitilmiş bir difüzyon transformatörünü çok katmanlı ayrıştırma için uyarlar.", "keyTakeaways": ["Fotoğrafları düzenlenebilir RGBA ön plan katmanlarına ve bir arka plana ayırır.", "Ön plan alfa maskelerini gri tonlamalı görüntüler olarak temsil eder."]}}
---

### Source-attributed summary

This summary uses the published excerpt from Apple ML Research. It has not been independently fact-checked by Neural Pulse.

PhotoPeel is a new method for image layer decomposition that separates photos into editable RGBA foreground layers and a background image. It adapts a pretrained diffusion transformer for multi-layer decomposition while keeping its original RGB-VAE frozen by representing each foreground alpha matte as a grayscale image.

[Read the original source](https://machinelearning.apple.com/research/photopeel-layer-decomposition) for the full context.
