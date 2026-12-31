# DeepSeek Releases MIT-Licensed DeepSeek-V4.1-Flash-1017 and Launches Search & Fetch API

- **Event ID**: `2026-10-P14`
- **Date**: `2026-10-17`
- **Category**: `Products & Models (P)`
- **Entity**: DeepSeek
- **Region / Scope**: China
- **Verification Level**: Primary official announcements, changelog, Hugging Face model card and config.json, plus cross-vendor benchmark verification

## Core Facts & Metrics

(1) Version timeline: initial V4.1-Flash shipped 2026-09-10; upgraded 1017 shipped 2026-10-17 (Hugging Face createdAt=2026-10-17T02:40:38Z, MIT license, 6,109 likes, 398,180 downloads; Hacker News: 959 points / 726 comments; API model name remained deepseek-flash at unchanged pricing). A later 1214 Ascend 950DT release occurred on December 14. (2) Architecture (from config.json): DeepseekV41ForCausalLM, fp8 weights with fp4 experts, 40 layers, 384 routed experts (6 active per Token) + 1 shared expert, 1M context (1,048,576 Tokens), engram memory layers (layers 1 and 14), built-in dspark speculative decoding head (block size 5), and a native 32-layer vision encoder, paired with the Rust+Python deepseek-recipe toolkit. (3) Official 11-benchmark comparison table (DS-V4.1-Flash-1017 | DS-V4.1-Flash 09-10 | K3 | GLM-5.3 | GPT-5.6 Sol | Opus 5): HLE (w/o tools): 42.6 (44.0†) | 36.8 (39.1†) | 43.5 | 42.0† | 44.5 | 56.3; Terminal-Bench 4.0: 42.3 | 31.2 | 12.6 | 37.9 | 39.9 | 51.8; DeepSWE v1.1: 77.0 | 74.2 | 67.5 | 66.9 | 73.0 | 74.0; ProgramBench: 29.1 | 20.3 | 17.5 | 19.0 | 23.0 | 37.0; NL2Repo-Bench: 68.2 | 65.4 | 58.0 | 58.0 | 56.8 | 75.3; Automation-Bench v1.0.6: 60.5 | 54.8 | 46.7 | 48.8 | 45.8 | 50.3; Agents' Last Exam: 35.4 | 31.8 | 27.6 | 28.5 | 26.7 | 28.6; Apex Bench v1.1: 72.1 | 64.6 | 47.8 | 56.6 | 54.3 | 65.8; Chartography (w/tools): 83.0 | 78.9 | 68.1 | n/a | 79.9 | 84.0; BabyVision (w/tools): 92.5 | 89.6 | 85.7 | n/a | 88.9 | 94.1; ZeroBench-main (w/tools): 51.0 | 49.0 | 41.0 | n/a | 53.0 | 52.0. (4) Ecosystem and Search API (verified October 17, correcting October 18 Hacker News repost date): self-feedback RL strengthened interactive app creation (e.g., 3D Forbidden City, Godot Portal 2 recreation), targeting DeepSeek Harness 0.2.1-rc.1+ and Tencent CodeBuddy/WorkBuddy. Same day, DeepSeek launched its Search & Fetch API (100B+ web page index filtering SEO/GEO/low-quality AIGC) priced at CNY 5 per 1,000 calls domestically and $0.75 per 1,000 calls internationally (Hacker News: 607 points), announcing per-call billing for server-side Harness / Claude Code / Codex invocations starting 2026-11-01 00:00 CST (2026-10-31 16:00 UTC). (5) Cross-check caveats: the Kimi K3.1 Pro blog measured 1017 at just 9.3 on Terminal-Bench-Science 0.1 (below V4.1-Flash's official 15.7). Separate verification also confirmed that a December media report claiming 90.94% on PhysScope for 1017 reflected partial credit rather than strict full-correct accuracy (74.04%), with gains coming mainly from text-only decomposition (H-T) rather than visual inputs.

## Primary Public Sources

- [DeepSeek News (2026-10-17): DeepSeek-V4.1-Flash-1017 release](https://api-docs.deepseek.com/zh-cn/news/news261017)
- [DeepSeek API Changelog](https://api-docs.deepseek.com/zh-cn/updates)
- [DeepSeek API Docs: Search & Fetch Guide](https://api-docs.deepseek.com/guides/search/)
- [Hugging Face: deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
