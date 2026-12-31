# DeepSeek-V4-Flash-0731 Reaches GA and Ships Open Weights Under MIT License

- **Event ID**: `2026-07-P20`
- **Date**: `2026-07-31`
- **Category**: `Products & Models (P)`
- **Entity**: DeepSeek
- **Region / Scope**: China
- **Verification Level**: Primary Hugging Face model card, HF API timestamp, and official API docs

## Core Facts & Metrics

DeepSeek switched the deepseek-v4-flash API endpoint from preview to DeepSeek-V4-Flash-0731 (745 points / 347 comments on Hacker News; Artificial Analysis thread 594 points / 312 comments). Architecture remains unchanged (MoE with 284B total / 13B active parameters, 1M context window, 384K max output), reflecting refreshed post-training only (V4-Pro was not updated). It supports OpenAI Responses API compatibility with one-click Codex setup. Pricing retains off-peak rates: RMB 0.02 cache hit, RMB 1 cache miss, and RMB 2 output per 1M Tokens (no free tier; 2x peak pricing announced). Crucial timestamp correction: earlier same-day coverage at 15:38 CST stated weights had not been uploaded, but Hugging Face API records verify deepseek-ai/DeepSeek-V4-Flash-0731 was created at 2026-07-31T07:30:24.000Z (15:30 CST) under the MIT license, shipping with a built-in DSpark speculative-decoding module (num_speculative_tokens: 7, greedy), the encoding_dsv4 Python script (no Jinja template), and low/high/max reasoning_effort tiers. Official model-card benchmarks (DeepSeek Harness, max reasoning, temp=1.0, top_p=0.95): Terminal Bench 2.1: 82.7 (vs. V4-Flash Preview 61.8, V4-Pro Preview 72.1, GLM-5.2 81.0, Opus-4.8 85.0); NL2Repo: 54.2 (39.4 / 38.5 / 48.9 / 69.7); Cybergym: 76.7 (38.7 / 52.7 / - / 83.1); DeepSWE: 54.4 (7.3 / 12.8 / 46.2 / 58.0); Toolathlon-Verified: 70.3 (49.7 / 55.9 / 59.9 / 76.2); Agents' Last Exam: 25.2 (15.8 / 16.5 / 23.8 / 25.7); AutomationBench Public: 25.1 (10.8 / 12.8 / 12.9 / 27.2); DSBench-FullStack (internal): 68.7 (37.0 / 41.8 / 61.8 / 71.6); DSBench-Hard (internal): 59.6 (25.8 / 31.1 / 54.5 / 71.7). Ecosystem volume as of July 31: 22 providers quote on OpenRouter (official DeepSeek cache read at $0.0028/M, an order of magnitude below rivals), led over 30 days by Hermes Agent (5.44T Tokens), OpenClaw (549B), and Claude Code (323B). On opencode.ai (June 6 to July 31), it logged 80T cumulative Tokens (53% share), 1.7M unique users, 96% input cache hit rate, and $0.08 average cost per 8M-Token session (see cross-section ranking in [`2026-07-M10`](./2026-07-31-OpenCode-Ecosystem-Top-Eight-Coding-Models-Chinese.md)).

## Primary Public Sources

- [Hugging Face: deepseek-ai/DeepSeek-V4-Flash-0731](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731)
- [DeepSeek API Documentation: Updates](https://api-docs.deepseek.com/zh-cn/updates)
- [DeepSeek API Documentation: Pricing](https://api-docs.deepseek.com/zh-cn/quick_start/pricing)

## Related Events

- [`2026-07-M10`](./2026-07-31-OpenCode-Ecosystem-Top-Eight-Coding-Models-Chinese.md) — Chinese Open/Value Weights Sweep All Top Eight Spots on opencode.ai Coding Usage Cross-Section
