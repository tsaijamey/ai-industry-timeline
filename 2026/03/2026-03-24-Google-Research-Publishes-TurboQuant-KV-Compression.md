# Google Research Introduces TurboQuant Extreme KV-Cache Compression Algorithm

- **Event ID**: `2026-03-P14`
- **Date**: `2026-03-24`
- **Category**: `Products & Models (P)`
- **Entity**: Google Research (Amir Zandieh, Vahab Mirrokni et al.)
- **Region / Scope**: United States
- **Verification Level**: Primary official research blog (Google Research, 2026-03-24)

## Core Facts & Metrics

Google Research introduced TurboQuant (scheduled for publication at ICLR 2026), combining PolarQuant (AISTATS 2026) metadata-free polar-coordinate rotational quantization with QJL 1-bit residual sign correction. Across long-context benchmarks on Gemma, Mistral, and Llama-3.1-8B-Instruct, TurboQuant compressed the KV cache to 3 bits with zero accuracy loss and no additional training or fine-tuning, cutting memory footprint by at least 6x. On H100 GPUs, 4-bit attention logit computation achieved up to an 8x speedup versus an unquantized 32-bit JAX baseline.

## Primary Public Sources

- [Google Research Blog: TurboQuant extreme compression](https://research.google/blog/turboquant-redefining-ai-efficiency-with-extreme-compression/)
