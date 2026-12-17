---
permalink: /
title: "Yunzhe Xu"
author_profile: true
redirect_from:
  - /about/
  - /about.html
---

# Yunzhe Xu (徐云哲) {#about-me}

I am a master's student at the [School of Intelligence Science and Technology](https://is.nju.edu.cn/is_en/), Nanjing University, advised by [Prof. Ying Tai](https://tyshiwo.github.io/). I received my bachelor's degree from the same school in 2026.

My research interests include **multimodal generation and understanding**, with a particular focus on **multimodal large language models (MLLMs)**. I am especially interested in **post-training MLLMs**, building on my work on reward modeling and on-policy distillation for image editing in [MoRE-OPD](#more-opd-mixture-of-reward-experts-with-on-policy-distillation-for-image-editing).

## Projects {#projects}

<div class="paper-box paper-box--project">
  <a class="paper-box-image" href="{{ '/images/projects/bluepixel-figure-1.webp' | relative_url }}" target="_blank" rel="noopener">
    <img src="{{ '/images/projects/bluepixel-figure-1-poster.webp' | relative_url }}" width="1155" height="436" loading="lazy" decoding="async" alt="BluePixel Figure 1 before-and-after comparison: a man in an Iron Man mask is recast in an action movie poster. Open the full figure.">
  </a>
  <div class="paper-box-text" markdown="1">

### [BluePixel: Toward Native 4K Agentic Image Editing](https://tech.vivo.com/BluePixel/)

*vivo BluePixel Team · Research Internship*

BluePixel is an instruction-driven image editor that takes native 4K images as input and produces native 4K edits.

**My contribution.** I handled the **50-to-4-step distillation and post-training** and trained the released **BluePixel-Turbo** checkpoint end to end.

[Hugging Face Model](https://huggingface.co/openvivo/BluePixel-Turbo) · [Project & Demo](https://tech.vivo.com/BluePixel/) · [Technical Report](https://arxiv.org/abs/2610.19882) · [Code](https://github.com/vivo/BluePixel)

  </div>
</div>

## Publications {#publications}

<small><sup>&#42;</sup> Equal contribution.</small>

<div class="paper-box">
  <a class="paper-box-image" href="{{ '/images/publications/more-opd.webp' | relative_url }}" target="_blank" rel="noopener">
    <img src="{{ '/images/publications/more-opd.webp' | relative_url }}" width="1210" height="588" loading="lazy" decoding="async" alt="MoRE-OPD Figure 2 showing task-specific reward experts and privileged on-policy distillation">
  </a>
  <div class="paper-box-text" markdown="1">

### [MoRE-OPD: Mixture of Reward Experts with On-Policy Distillation for Image Editing](https://openreview.net/forum?id=VhgZyX2wwP)

Xin Li<sup>&#42;</sup>, **Yunzhe Xu**<sup>&#42;</sup>, Yanhao Ge, Wei Li, Shuning Xu, Ying Tai, Shanyan Guan<br>
*International Conference on Learning Representations (ICLR), 2027*<br>
[OpenReview](https://openreview.net/forum?id=VhgZyX2wwP)

MoRE-OPD distills task-specific reward experts into a single image editing evaluator through on-policy distillation, with oracle-generated rationales guiding the experts during training.

  </div>
</div>

<div class="paper-box">
  <a class="paper-box-image" href="{{ '/images/publications/omnisf.webp' | relative_url }}" target="_blank" rel="noopener">
    <img src="{{ '/images/publications/omnisf.webp' | relative_url }}" width="1200" height="620" loading="lazy" decoding="async" alt="OmniSF architecture with spatial-frequency modulation and fusion">
  </a>
  <div class="paper-box-text" markdown="1">

### [Rethinking Omni Spatial-Frequency Representation for Efficient Face Super-Resolution](https://doi.org/10.1109/TIP.2026.3730840)

**Yunzhe Xu**<sup>&#42;</sup>, Chen Zhao<sup>&#42;</sup>, Zhizhou Chen, Kai Zhang, Jian Yang, Ying Tai<br>
*IEEE Transactions on Image Processing (TIP), 2026*<br>
[Paper](https://doi.org/10.1109/TIP.2026.3730840)

OmniSF combines spatial and frequency representations for efficient face super-resolution on resource-constrained devices.

  </div>
</div>

<div class="paper-box">
  <a class="paper-box-image" href="{{ '/images/publications/err-tpami.webp' | relative_url }}" target="_blank" rel="noopener">
    <img src="{{ '/images/publications/err-tpami.webp' | relative_url }}" width="1200" height="513" loading="lazy" decoding="async" alt="TPAMI ERR architecture for progressive ultra-high-definition image restoration">
  </a>
  <div class="paper-box-text" markdown="1">

### [From Zero to Detail: A Progressive Spectral Decoupling Paradigm for UHD Image Restoration with New Benchmark](https://doi.org/10.1109/TPAMI.2026.3691530)

Chen Zhao<sup>&#42;</sup>, **Yunzhe Xu**<sup>&#42;</sup>, Zhizhou Chen, Enxuan Gu, Kai Zhang, Xiaoming Liu, Jian Yang, Ying Tai<br>
*IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI), 2026*<br>
[Paper](https://doi.org/10.1109/TPAMI.2026.3691530) · [arXiv](https://arxiv.org/abs/2604.15654) · [Code](https://github.com/NJU-PCALab/ERR)

We restore ultra-high-definition images in three frequency stages and introduce LSUHDIR, a benchmark for evaluating restoration across multiple degradations.

  </div>
</div>

<div class="paper-box">
  <a class="paper-box-image" href="{{ '/images/publications/ultrahr-100k.webp' | relative_url }}" target="_blank" rel="noopener">
    <img src="{{ '/images/publications/ultrahr-100k.webp' | relative_url }}" width="575" height="288" loading="lazy" decoding="async" alt="UltraHR-100K dataset mosaic from the left panel of Figure 1">
  </a>
  <div class="paper-box-text" markdown="1">

### [UltraHR-100K: Enhancing UHR Image Synthesis with A Large-Scale High-Quality Dataset](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0506ad3d1bcc8398a920db9340f27fe4-Abstract-Conference.html)

Chen Zhao<sup>&#42;</sup>, En Ci<sup>&#42;</sup>, **Yunzhe Xu**<sup>&#42;</sup>, Tiehan Fan, Shanyan Guan, Yanhao Ge, Jian Yang, Ying Tai<br>
*Conference on Neural Information Processing Systems (NeurIPS), 2025*<br>
[Paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0506ad3d1bcc8398a920db9340f27fe4-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2510.20661) · [Code & Dataset](https://github.com/NJU-PCALab/UltraHR-100k)

We curate 100,000 high-resolution, captioned images and propose frequency-aware post-training for finer detail in text-to-image generation.

  </div>
</div>

<div class="paper-box">
  <a class="paper-box-image" href="{{ '/images/publications/err-cvpr.webp' | relative_url }}" target="_blank" rel="noopener">
    <img src="{{ '/images/publications/err-cvpr.webp' | relative_url }}" width="1171" height="498" loading="lazy" decoding="async" alt="CVPR ERR architecture with zero-, low-, and high-frequency restoration stages">
  </a>
  <div class="paper-box-text" markdown="1">

### [From Zero to Detail: Deconstructing Ultra-High-Definition Image Restoration from Progressive Spectral Perspective](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_From_Zero_to_Detail_Deconstructing_Ultra-High-Definition_Image_Restoration_from_Progressive_CVPR_2025_paper.html)

Chen Zhao<sup>&#42;</sup>, Zhizhou Chen<sup>&#42;</sup>, **Yunzhe Xu**, Enxuan Gu, Jian Li, Zili Yi, Qian Wang, Jian Yang, Ying Tai<br>
*IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 2025*<br>
[Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_From_Zero_to_Detail_Deconstructing_Ultra-High-Definition_Image_Restoration_from_Progressive_CVPR_2025_paper.html) · [Code](https://github.com/NJU-PCALab/ERR)

We introduce ERR, a progressive frequency-decomposition framework for ultra-high-definition image restoration.

  </div>
</div>

## Honors and Awards {#honors-and-awards}

- *2026.06* **Outstanding Graduate**, Nanjing University
- *2024.12* **National Scholarship**, Ministry of Education of China

## Education {#education}

- *2026.09 - present*, M.S. in School of Intelligence Science and Technology, Nanjing University, advised by [Prof. Ying Tai](https://tyshiwo.github.io/).
- *2022.09 - 2026.06*, B.S. in School of Intelligence Science and Technology, Nanjing University.

## Internships {#internships}

- *2026.04 - 2026.11*, **Research Intern**, vivo BluePixel Team. Focused on multimodal post-training.
