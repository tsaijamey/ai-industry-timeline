# Thinking Machines Lab Open-Sources Looped Transformer Inkling 2 Mini

- **Event ID**: `2026-11-P13`
- **Date**: `2026-11-20 (HF repo created 2026-11-17; Small repo 2026-11-04)`
- **Category**: `Products & Models (P)`
- **Entity**: Thinking Machines Lab
- **Region / Scope**: United States
- **Verification Level**: Primary Thinking Machines Lab announcement and Hugging Face API check (HN 1,493 points, 298 comments)

## Core Facts & Metrics

Thinking Machines Lab open-sourced laptop-runnable Inkling 2 Mini (Hugging Face repo created 2026-11-17, announced 2026-11-20, following Inkling-2-Small repo creation on 2026-11-04). Built on a Looped Transformer architecture, the model has 26.4B total parameters and 3.4B active parameters, running its middle layers 3 times per Token (5.4B effective parameter activations per Token when counting loops) to trade compute depth for fewer output Tokens. Official benchmarks reported it leading all open-weight models under 100B total parameters: DeepSWE v1.1 at 48.2% and Vals Index v2.2 at 46.5%. Accompanying research explored chain-of-thought and Agent monitorability in looped architectures as well as NVFP4 low-bit quantization.

## Primary Public Sources

- [Thinking Machines Lab: Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/)
- [Hugging Face: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
