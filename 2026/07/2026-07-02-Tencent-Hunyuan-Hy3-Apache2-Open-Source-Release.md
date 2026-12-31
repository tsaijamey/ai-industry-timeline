# Tencent Open-Sources Hunyuan Hy3 (295B/21B MoE) Under Apache 2.0

- **Event ID**: `2026-07-P03`
- **Date**: `2026-07-02 to 2026-07-04`
- **Category**: `Products & Models (P)`
- **Entity**: Tencent Hunyuan
- **Region / Scope**: China
- **Verification Level**: Primary Hugging Face model card and API timestamps

## Core Facts & Metrics

Following the April Hy3-preview (created April 13, 2026), Tencent officially open-sourced tencent/Hy3 on Hugging Face on July 2, 2026 at 13:23:54Z (with Hy3-FP8 created on July 4 at 13:39:00Z), both under the Apache 2.0 license. The Mixture-of-Experts architecture has 295B total parameters, 21B active parameters, a 3.8B MTP layer, 80 layers, 192 experts with top-8 routing, a 256K context window, and BF16 precision. Post-training and RL scaled on feedback from 50+ products yielded a 2.67/4 score across 270 expert blind evaluations (ahead of GLM-5.1 at 2.51/4), while internal metrics showed hallucination dropping from 12.5% to 5.4%, commonsense error falling from 25.4% to 12.7%, and multi-turn intent drift declining from 17.4% to 7.9%. In an independent multi-step quantitative workflow blind test on July 3, Hy3 matched Opus 4.8 on structured strategy formulation but failed to verify timestamps, mistakenly treating a 14:30 intraday snapshot as a closing price.

## Primary Public Sources

- [Hugging Face: tencent/Hy3](https://huggingface.co/tencent/Hy3)
