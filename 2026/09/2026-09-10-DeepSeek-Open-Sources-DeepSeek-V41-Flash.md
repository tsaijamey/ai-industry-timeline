# DeepSeek Releases MIT-Licensed DeepSeek-V4.1-Flash with 890 B/tok KV Cache

- **Event ID**: `2026-09-P07`
- **Date**: `2026-09-10`
- **Category**: `Products & Models (P)`
- **Entity**: DeepSeek
- **Region / Scope**: China
- **Verification Level**: Verified via official Hugging Face model card/API metadata and DeepSeek API changelog (Hacker News: 1,016 points, 574 comments)

## Core Facts & Metrics

DeepSeek simultaneously published its API changelog update and released deepseek-ai/DeepSeek-V4.1-Flash on Hugging Face under the MIT license. The native multimodal (image-text-to-text) model supports a 1M-Token context window and combines a 552B-parameter backbone with 196B Engram conditional memory (Hugging Face safetensors API total: 763,205,315,794 parameters). It uses a Causal Encoder-Decoder (CED) architecture (20 causal encoder layers plus 20 decoder layers), activating only 8B parameters during prefill and 16B during decode. Pairing CSA2 with FP4 KV cache cuts global KV cache footprint to 890 bytes/Token—roughly one-quarter of V4-Flash and 437x smaller than V1—alongside built-in DSpark speculative decoding. Pretrained from scratch on 45 trillion multimodal Tokens (extended to 1M context at 34 trillion Tokens), it offers continuous reasoning_effort control from 1 to 100. Max-setting benchmarks: GPQA Diamond 90.9, HLE 36.8 (39.1 text-only / 63.9 with tools), Codeforces 3,471, MathArena Apex 65.6, Terminal-Bench 2.1 90.6 (3.0: 30.0 / 4.0: 31.2), DeepSWE v1.1 74.2, CyberGym 88.1, SEC-Bench Pro 62.8, and ExploitGym 15.3. On the API, it replaced V4-Flash and V4-Flash-Vision-Exp under the unified identifier deepseek-flash, while DeepSeek-V4-Pro remains available.

## Primary Public Sources

- [Hugging Face: deepseek-ai/DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- [DeepSeek API Documentation: Updates](https://api-docs.deepseek.com/zh-cn/updates)
- [DeepSeek Official X Announcement](https://twitter.com/deepseek_ai/status/2097930608790167907)
