# Thinking Machines Lab Open-Sources Inkling (975B/41B Native Multimodal MoE, Apache-2.0)

- **Event ID**: `2026-07-P11`
- **Date**: `2026-07-15 (HF repo created 2026-07-14)`
- **Category**: `Products & Models (P)`
- **Entity**: Thinking Machines Lab
- **Region / Scope**: United States
- **Verification Level**: Primary Hugging Face model card and API metadata

## Core Facts & Metrics

Thinking Machines Lab, founded by Mira Murati, released its first open-weight flagship model, Inkling (Hugging Face repo created July 14; 1,227 points on Hacker News July 15), under the Apache-2.0 license in both BF16 and NVFP4 formats. The 66-layer sparse MoE features 975B total / 41B active parameters (6 of 256 routed experts plus 2 shared experts) and accepts native text, image, and 16 kHz WAV audio inputs. Reported benchmarks (effort=0.99): SWEBench Verified 77.6%, SWEBench Pro 54.3%, Terminal Bench 2.1 63.8, AIME 2026 97.1%, GPQA Diamond 87.2%, IFBench 79.8%, and VoiceBench 91.4%. Notably, the comparison table exposed severe over-refusal in Claude Fable 5: FORTRESS (Adversarial) of 96.0% versus FORTRESS (Benign) of only 55.1%, compared with Inkling at 78.0%/95.9% and GPT-5.6 Sol at 82.4%/98.1%.

## Primary Public Sources

- [Hugging Face: thinkingmachines/Inkling](https://huggingface.co/thinkingmachines/Inkling)
- [Thinking Machines Lab: Introducing Inkling](https://thinkingmachines.ai/news/introducing-inkling/)
