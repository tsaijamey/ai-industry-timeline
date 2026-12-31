# Moonshot AI Open-Sources 1T-Parameter Multimodal Kimi K2.5 With Self-Directed Agent Swarm

- **Event ID**: `2026-01-P10`
- **Date**: `2026-01-27`
- **Category**: `Products & Models (P)`
- **Entity**: Moonshot AI
- **Region / Scope**: China
- **Verification Level**: Primary Hugging Face model card cross-verified with practitioner testing

## Core Facts & Metrics

Continued pretraining from Kimi-K2-Base on approximately 15T mixed vision and text Tokens, Moonshot AI open-sourced the native multimodal Agent model Kimi K2.5: 1T total parameters with 32B active (61-layer MoE, 384 experts with 8 selected per Token, MLA attention, 256K context window, MoonViT 400M vision encoder, native INT4 quantization, and roughly 595GB Hugging Face repository weight size). It emphasizes visual coding and a self-directed Agent Swarm capable of dynamically orchestrating up to 100 sub-Agents and 1,500 parallel tool calls, with vendor claims of up to 4.5x speedup over single-Agent execution. Vendor-reported benchmarks include HLE-Full (w/ tools) 50.2, BrowseComp (Agent Swarm) 78.4, WideSearch (Agent Swarm) 79.0, AIME 2025 96.1, GPQA-Diamond 87.6, MathVista (mini) 90.1, OCRBench 92.3, OmniDocBench 1.5 88.8, SWE-Bench Verified 76.8, and Terminal Bench 2.0 50.8. Released under a Modified MIT license requiring commercial products or services exceeding 100 million MAU or $20 million monthly revenue to prominently display 'Kimi K2.5' in the user interface. A 2026-01-29 changelog removed the default system prompt and corrected the <|media_begin|> Token; technical paper arXiv:2602.02276 followed on 2026-02-02.

## Primary Public Sources

- [Hugging Face: moonshotai/Kimi-K2.5](https://huggingface.co/moonshotai/Kimi-K2.5)
