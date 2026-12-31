# Alibaba Launches Qwen3.8 Lineup: Closed Max Plus Three Open-Weight Releases

- **Event ID**: `2026-08-P02`
- **Date**: `2026-08-03 to 2026-08-26`
- **Category**: `Products & Models (P)`
- **Entity**: Alibaba Tongyi Qwen Team
- **Region / Scope**: China
- **Verification Level**: Primary Hugging Face metadata and READMEs cross-checked with Simon Willison testing (qwen.ai blog JS-rendered; API pricing not disclosed here)

## Core Facts & Metrics

Alibaba's Qwen team rolled out the Qwen3.8 generation across August: (1) August 3 — Qwen3.8-Max launched for coding and Cowork collaboration (HN: 1,124 points); its open-weight counterpart Qwen/Qwen3.8-2.4T-A95B (HF repo created August 8; HN August 12: 713 points) totals 2.4T parameters with 95B active (10 routed + 1 shared experts), native 262,144 context extensible to 1,010,000 Tokens under a custom qwen3.8-max license (text-only; official API Max adds vision and non-thinking modes). (2) Repo August 5 / HN August 14 / tested August 16 — Qwen3.8-27B under Apache 2.0 (image-text-to-text; HN: 1,438 points, 3.14M+ downloads, 21.6k likes), employing a 16 × (3 × Gated DeltaNet -> FFN -> 1 × Gated Attention -> FFN) hybrid linear-attention and multi-step MTP architecture with 262,144 native context extensible to 1M. Simon Willison's August 16 test confirmed its 17GB Q4 quantization runs well on desktop hardware, though default reasoning_effort=xhigh exhibits marked overthinking. (3) Repo August 24 / launch August 26 — Qwen3.8-Flash-Next (HN: 704 points; tagged qwen4_exp as an early Qwen4 preview), a multimodal MoE with 125B total / 6B active parameters (plus 51B n-gram embedding and 4B MTP) under qwen-community-1.0 license, 262K native context extensible to 1M.

## Primary Public Sources

- [Hugging Face: Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Hugging Face: Qwen/Qwen3.8-2.4T-A95B](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B)
- [Hugging Face: Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- [Qwen Official Blog: Qwen3.8](https://qwen.ai/blog?id=qwen3.8)
- [Simon Willison: Qwen3.8-27B Review (2026-08-16)](https://simonwillison.net/2026/Aug/16/qwen-38-27b/)
