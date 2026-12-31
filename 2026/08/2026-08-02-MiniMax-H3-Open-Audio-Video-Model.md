# MiniMax Releases MiniMax-H3 Open-Weight Omni-Modal Audio-Video Synchronization System

- **Event ID**: `2026-08-P01`
- **Date**: `2026-08-02 (Hugging Face repo created 2026-07-28)`
- **Category**: `Products & Models (P)`
- **Entity**: MiniMax
- **Region / Scope**: China
- **Verification Level**: Primary Hugging Face API metadata and README cross-checked with Simon Willison MLX notes

## Core Facts & Metrics

MiniMax publicly released MiniMax-H3 (Hugging Face repository MiniMaxAI/MiniMax-H3 created July 28, 2026; publicly launched August 2; 6.86M+ downloads; ported to Apple Silicon via PipeNetwork/minimax-h3-mlx on August 4). Accepting mixed text, image, video, and audio inputs, it generates 4-15 second 768p videos synchronized with 32 kHz stereo audio. Its core is a 33B dense single-stream H3-Omni-Transformer using layer-50 hidden states from Qwen3-VL-32B for encoding, releasing two BF16 checkpoints: FL2VA (text/first-and-last-frame to audio-video) and Ref2VA (multimodal reference, up to 9 images and 3 videos). Distributed under minimax-h3-community-license-agreement (US, EU, UK, and South Korea users require a separate license application; orchestration layer H3-Context-IR remains closed).

## Primary Public Sources

- [Hugging Face: MiniMaxAI/MiniMax-H3](https://huggingface.co/MiniMaxAI/MiniMax-H3)
- [Simon Willison: MiniMax-H3 MLX (2026-08-04)](https://simonwillison.net/2026/Aug/4/minimax-h3-mlx/)
