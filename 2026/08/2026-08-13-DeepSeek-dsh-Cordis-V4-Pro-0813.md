# DeepSeek Open-Sources dsh (MIT) and 88-Page Cordis Paper Alongside DeepSeek-V4-Pro-0813 GA

- **Event ID**: `2026-08-P07`
- **Date**: `2026-08-13`
- **Category**: `Products & Models (P)`
- **Entity**: DeepSeek (with Peking University co-authors)
- **Region / Scope**: China
- **Verification Level**: Primary DeepSeek docs, Hugging Face model card/README, and Cordis paper; community star/plugin counts via QQ News summary

## Core Facts & Metrics

DeepSeek released DeepSeek Harness (dsh) under MIT (HN: 747 points), a context-assembly Agent framework featuring append-only session logs, fixed-index system prompts to preserve prefix-cache hits, four-channel pre-request hydration, and layered plugin overrides across nearly 40 models. Its underlying microkernel Cordis evolved from Koishi (4 years in production, 4,000+ plugins), accompanied by an 88-page paper co-authored with Peking University: 'A Programming Paradigm for Spatiotemporal Composability' (Yifan Shi, Wei Zhang, Tianyi Cui). Within days, GitHub stars exceeded 140,000 with nearly 300 community repositories tagged dsh-plugin; VentureBeat noted it moves competition up to the Agent infrastructure layer, though feedback criticized v0.1.0-rc.6 for rough developer-preview UX, steep learning curve, latency, and high Token usage (remarks in [`2026-08-Q08`](./2026-08-13-DeepSeek-DSH-Open-Harness-Architecture-Voices.md)). Simultaneously, DeepSeek shipped DeepSeek-V4-Pro-0813 (GA across app, web, API deepseek-v4-pro, and MIT open weights at deepseek-ai/DeepSeek-V4-Pro-0813), integrating the DSpark speculative decoding module, native OpenAI Responses API / Codex compatibility, and low/high/max reasoning tiers. Official benchmarks (coding run in dsh minimal mode): HLE (wo/w tools) 42.7/60.0, Terminal Bench 2.1 87.9, NL2Repo 61.5, Cybergym 83.3, DeepSWE 62.7, Toolathlon-Verified 74.1, AutomationBench (Public) 31.8, and DSBench-FullStack/Hard 71.1/67.2.

## Primary Public Sources

- [DeepSeek Harness Official Page](https://deepseek.com/harness/en/)
- [DeepSeek API Changelog](https://api-docs.deepseek.com/zh-cn/updates)
- [Hugging Face: deepseek-ai/DeepSeek-V4-Pro-0813](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813)
- [QQ News: dsh Community Feedback Roundup (2026-08-18)](https://news.qq.com/rain/a/20260818A029IG00)

## Related Events

- [`2026-08-Q08`](./2026-08-13-DeepSeek-DSH-Open-Harness-Architecture-Voices.md) — DeepSeek's Tianyi Cui, DSH Team, and Armin Ronacher on Open Agent Harness Architecture
