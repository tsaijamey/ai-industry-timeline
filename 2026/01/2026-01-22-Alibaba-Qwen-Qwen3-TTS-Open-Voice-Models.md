# Alibaba Qwen Open-Sources Qwen3-TTS Speech Family With 97ms Latency Under Apache 2.0

- **Event ID**: `2026-01-P08`
- **Date**: `2026-01-22`
- **Category**: `Products & Models (P)`
- **Entity**: Alibaba Qwen
- **Region / Scope**: China
- **Verification Level**: Primary Hugging Face model card cross-verified with practitioner testing

## Core Facts & Metrics

Alibaba Qwen open-sourced the Qwen3-TTS family of weights and tokenizer under Apache 2.0 (arXiv:2601.15621). Built on the custom Qwen3-TTS-Tokenizer-12Hz and an end-to-end discrete multi-codebook language model architecture that bypasses traditional LM+DiT cascading bottlenecks, the models were trained on more than 5 million hours of speech across 10 languages (Chinese, English, Japanese, Korean, German, French, Russian, Portuguese, Spanish, and Italian) plus multiple dialects. Capabilities include 3-second voice cloning, natural-language voice design (VoiceDesign), emotion and prosody control, and dual-track streaming synthesis with end-to-end first-packet latency as low as 97ms. Released variants include 1.7B (VoiceDesign, CustomVoice, Base; Base package 4.54GB) and 0.6B (CustomVoice, Base; Base package 2.52GB), with day-one offline inference support in vLLM-Omni.

## Primary Public Sources

- [Hugging Face: Qwen/Qwen3-TTS-12Hz-1.7B-Base](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base)
