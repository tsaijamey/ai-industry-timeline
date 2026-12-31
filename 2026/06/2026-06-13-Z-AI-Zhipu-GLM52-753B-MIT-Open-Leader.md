# Z.ai (Zhipu AI) Open-Sources MIT-Licensed 753.3B GLM-5.2, Topping Open-Weight Rankings

- **Event ID**: `2026-06-P09`
- **Date**: `2026-06-13 (announced) / 2026-06-16 (Hugging Face repo and technical blog)`
- **Category**: `Products & Models (P)`
- **Entity**: Zhipu AI (Z.ai / zai-org)
- **Region / Scope**: China
- **Verification Level**: Cross-verified primary technical blog, Hugging Face API, Artificial Analysis, and Semgrep benchmarks

## Core Facts & Metrics

On June 13—the day after the U.S. suspension of Fable 5—Tang Jie announced GLM-5.2 (Hacker News: 772 points). On June 16 at 07:39:20 UTC, Z.ai created the Hugging Face repository zai-org/GLM-5.2 and published its technical blog. Hugging Face API safetensors metadata confirms 753,329,940,480 total parameters (~753.3B), a text-only glm_moe_dsa architecture, and a permissive MIT license. Engineered for stable 1M-Token long-horizon coding, GLM-5.2 introduces IndexShare (reusing one indexer across every four sparse-attention layers to cut per-Token FLOPs by 2.9x at 1M context) and tuned multi-Token prediction (MTP) speculative decoding layers (up to +20% acceptance length). It scored 51 on the Artificial Analysis Intelligence Index, ranking #1 among open-weight models (June 16–17; Hacker News: 916 points). Z.ai claimed FrontierSWE trailed Opus 4.8 by 1 percentage point and edged past GPT-5.5 by 1%. On June 28, security firm Semgrep reported GLM-5.2 beat Claude on its cybersecurity benchmarks (Hacker News: 1,113 points). Secondary estimate: ExplainX (June 15) cited BridgeBench 42.8, pricing near one-tenth of U.S. frontier models, and ~300 Tokens/s, though these figures were not verified in an official Z.ai PDF. Volcengine's June 10 discount lineup also listed glm-5.2 [`2026-06-C05`](./2026-06-08-Volcengine-Agent-Plan-Discount-Promo.md).

## Primary Public Sources

- [Z.ai Technical Blog: GLM-5.2](https://z.ai/blog/glm-5.2)
- [Hugging Face: zai-org/GLM-5.2](https://huggingface.co/zai-org/GLM-5.2)
- [Artificial Analysis: GLM-5.2 Leads Open-Weights Index](https://artificialanalysis.ai/articles/glm-5-2-is-the-new-leading-open-weights-model-on-the-artificial-analysis-intelligence-index)
- [Semgrep Blog: GLM-5.2 Cyber Benchmarks (2026-06-28)](https://semgrep.dev/blog/2026/we-have-mythos-at-home-glm-52-beats-claude-in-our-cyber-benchmarks/)
- [ExplainX: GLM-5.2 Overview (2026-06-15, secondary)](https://explainx.ai/blog/glm-5-2-zhipu-china-ai-response-fable-5-ban-2026)

## Related Events

- [`2026-06-C05`](./2026-06-08-Volcengine-Agent-Plan-Discount-Promo.md) — ByteDance's Volcengine Launches 75%-Off Agent Plan Early-Bird Promotion and Open-Model Discounts
