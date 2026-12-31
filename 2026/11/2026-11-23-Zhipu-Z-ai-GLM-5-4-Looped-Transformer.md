# Zhipu Z.ai Unveils GLM-5.4, First 750B-Class Looped Transformer

- **Event ID**: `2026-11-P14`
- **Date**: `2026-11-23 (open weights released 2026-12-01)`
- **Category**: `Products & Models (P)`
- **Entity**: Zhipu AI (Z.ai)
- **Region / Scope**: China
- **Verification Level**: Primary rendered Z.ai blog post cross-verified with Hugging Face API (HN 1,191 points, 387 comments)

## Core Facts & Metrics

Three days after Inkling 2 Mini, Zhipu Z.ai unveiled GLM-5.4 for Generalized Coding, becoming the first 750B-class Looped Transformer. Starting from the pretrained GLM-5 base, it loops 28 layers twice (claiming intelligence comparable to 2T-3T models) using three architectural techniques: (1) Gated Progressive Updates to prevent activation-norm explosion and allocate step sizes dynamically; (2) hybrid KV caching (global shared plus independent sliding window) to avoid doubling KV memory at 1M context; and (3) sparse attention index reuse with zero additional indexing overhead. Throughput reached 200 Tokens/sec off-peak and 70-80 Tokens/sec at peak, though Z.ai acknowledged a tendency toward 'marathon thinking loops.' Open weights for zai-org/GLM-5.4 were released on Hugging Face on 2026-12-01 following safety hardening.

## Primary Public Sources

- [Z.ai Blog: GLM-5.4](https://z.ai/blog/glm-5.4)
- [Hugging Face: zai-org/GLM-5.4](https://huggingface.co/zai-org/GLM-5.4)
