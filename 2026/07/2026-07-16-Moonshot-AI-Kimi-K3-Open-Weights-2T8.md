# Moonshot AI Unveils Kimi K3 (2.8T/104B) and Releases Open Weights Alongside Kimi Work

- **Event ID**: `2026-07-P12`
- **Date**: `2026-07-16 (announced) / 2026-07-27 (weights released)`
- **Category**: `Products & Models (P)`
- **Entity**: Moonshot AI
- **Region / Scope**: China
- **Verification Level**: Primary Hugging Face model card, HF/GitHub APIs, and HN timeline

## Core Facts & Metrics

Timeline distinguishing repository creation from public launch: Hugging Face API records createdAt = 2026-06-13T06:42:57.000Z for moonshotai/Kimi-K3. The public technical blog launched July 16 ('Kimi K3: Open Frontier Intelligence', reaching 2,107 points / 1,214 comments on Hacker News—the highest-scoring AI post of July), taking #1 on Front-end Code Arena (1,679 points). On July 19, Moonshot paused new subscriptions amid surging demand (284 points on HN). On July 20, it launched Kimi Work (678 points on HN). On July 27, it publicly released Hugging Face weights and the GitHub technical report (1,382 points / 544 comments; custom kimi-k3 license; 11,912 HF likes / 310,496 downloads; 9,218 GitHub Stars), followed on July 29 by Kimi K3-256k (492 points on HN). Architecture: 2.8T total / 104B active parameters, 93 layers (69 KDA + 24 Gated MLA), AttnRes and Stable LatentMoE (896 experts, top-16 + 2 shared, ~2.5x scaling efficiency gain vs. K2), MoonViT-V2 (401M), native MXFP4 weights / MXFP8 activations, and 1M context window. Official benchmarks: GPQA Diamond 93.5 (vs. Fable 5 92.6), Terminal-Bench 2.1 88.3 (vs. Fable 5 88.0), ProgramBench 77.8, FrontierSWE 81.2, SWE-Marathon 42.0 (ahead of Fable 5 35.0 and Sol 39.0), BrowseComp 91.2, and DeepSearchQA (F1) 95.0. See [`2026-07-M07`](./2026-07-25-NIST-Anthropic-Kimi-K3-Assessment-Open-Weights.md) for UK/US safety assessment and [`2026-07-C16`](./2026-07-29-Moonshot-AI-Kimi-K3-Export-Control-Reports.md) for compute reports.

## Primary Public Sources

- [Hugging Face: moonshotai/Kimi-K3](https://huggingface.co/moonshotai/Kimi-K3)
- [Kimi K3 Technical Blog](https://www.kimi.com/blog/kimi-k3)
- [GitHub: MoonshotAI/Kimi-K3](https://github.com/MoonshotAI/Kimi-K3)
- [Kimi Work Product Page](https://www.kimi.com/products/kimi-work)

## Related Events

- [`2026-07-M07`](./2026-07-25-NIST-Anthropic-Kimi-K3-Assessment-Open-Weights.md) — UK AISI and US CAISI Publish Kimi K3 Cyber Assessment; Anthropic Clarifies Open-Weights Position
- [`2026-07-C16`](./2026-07-29-Moonshot-AI-Kimi-K3-Export-Control-Reports.md) — Media Reports Allege Moonshot AI Trained Kimi K3 on Restricted NVIDIA Blackwell and 20,000-Chip Alibaba Cluster
