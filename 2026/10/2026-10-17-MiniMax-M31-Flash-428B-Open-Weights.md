# MiniMax Open-Sources Multimodal MoE MiniMax-M3.1-Flash (428B/23B) Integrating DSpark

- **Event ID**: `2026-10-P15`
- **Date**: `2026-10-17`
- **Category**: `Products & Models (P)`
- **Entity**: MiniMax
- **Region / Scope**: China
- **Verification Level**: Primary Hugging Face official model card

## Core Facts & Metrics

Released on Hugging Face the same day as DeepSeek 1017 (61,724 downloads; MiniMax Community License), MiniMax-M3.1-Flash has 428B total / 23B active parameters, a 1M context window, and supports text, image, and video inputs. It uses full-layer MiniMax Sparse Attention (MSA), quantization-aware training (QAT), and directly integrates the DSpark speculative decoding draft head open-sourced by DeepSeek and Peking University in June 2026. Official head-to-head benchmarks versus DS-V4.1-Flash-1017: Automation-Bench v1.0.6 62.8 (vs. 60.5), BankerToolBench 76.2, DeepSWE v1.1 73.7% (vs. 77.0%), OSWorld V2 61.7, CyberGym 82.2, and Agents' Last Exam 29.6.

## Primary Public Sources

- [Hugging Face: MiniMaxAI/MiniMax-M3.1-Flash](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash)
