# Alibaba Releases Flagship Reasoning Model Qwen3-Max-Thinking With Anthropic Protocol Compatibility

- **Event ID**: `2026-01-P09`
- **Date**: `2026-01-26`
- **Category**: `Products & Models (P)`
- **Entity**: Alibaba Qwen
- **Region / Scope**: China
- **Verification Level**: Primary official blog post

## Core Facts & Metrics

Alibaba unveiled its flagship reasoning model Qwen3-Max-Thinking (API model ID qwen3-max-2026-01-23), claiming parity with GPT-5.2-Thinking, Claude-Opus-4.5, and Gemini 3 Pro across 19 benchmarks. Vendor-reported scores include HLE (w/ tools) 49.8, Arena-Hard v2 90.2, C-Eval 93.7, HMMT Nov 25 94.7, HMMT Feb 25 98.0, LiveCodeBench v6 85.9, GPQA 87.4, SWE Verified 75.3, and Tau2 Bench 82.1. Two highlighted architectural features are adaptive tool use (autonomously invoking search, memory, and a code interpreter) and experience-cumulative test-time scaling using iterative self-reflection rather than simply widening parallel sample count N (at equal Token budgets, vendor tests show GPQA improving from 90.3 to 92.8 and HLE w/ tools from 55.8 to 58.3). Its API supports both OpenAI and Anthropic protocols and ships a direct startup script for Claude Code.

## Primary Public Sources

- [Qwen Official Blog: Qwen3-Max-Thinking](https://qwen.ai/blog?id=qwen3-max-thinking)
