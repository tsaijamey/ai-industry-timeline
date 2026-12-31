# Google Releases Gemini 4 Neon to Replace Argon on Cost-Performance Frontier

- **Event ID**: `2026-11-P11`
- **Date**: `2026-11-18 to 2026-11-19 (updated 2026-11-23)`
- **Category**: `Products & Models (P)`
- **Entity**: Google DeepMind
- **Region / Scope**: United States
- **Verification Level**: Primary Google blog post cross-verified with Logan Kilpatrick benchmark charts and 215 developer replies

## Core Facts & Metrics

Google DeepMind Chief AI Architect Koray Kavukcuoglu announced Gemini 4 Neon on 2026-11-18 (updated 2026-11-23; HN 1,072 points, 781 comments), and product lead Logan Kilpatrick confirmed the next day that it formally replaced Gemini 4 Argon in model selectors. Priced at $3 input, $0.15 cached input (95% discount), and $15 output per 1M Tokens with a 1M-Token context window, Neon launched across Gemini API, AI Studio, Google Antigravity, and the Gemini App (Pro & Ultra). Benchmarks across Google's post and five third-party charts shared by Kilpatrick showed: AA Intelligence Index v5.0.1 score 61 (xhigh, #3; vs. Fable 5.2 at 65, GPT-6.2 Astra at 62, Carbon at 60, Opus 5.5 at 59, Sol at 57); Vals Index (11-18) 70.87% (#2, $7.40/run, fastest latency at 31m 25s; vs. Fable 5.2 71.31%/$17.94, Sonnet 5.5 70.85%/$16.18, Carbon 70.45%, Opus 5.5 70.14%, Argon 69.39%, Hydrogen 68.49%, GPT-6.2 Astra 67.66%/$10.68, Wonder Full 66.79%, GPT-6.2 Sol 66.06%/$3.18); Agent Arena 1,336 (High, #2; Fable 5.2 1,453, Opus 5.5 Max 1,335); CursorBench 4.1 ~64%-65% (#1); AA Coding Agent Index 58.6 (#1); Terminal-Bench 4.1 65.2%; Terminal-Bench Science 70.5%; RiemannBench 84.0%; HLE-Diamond 71.3%; AutomationBench 56.3% (#1); and Vending-Bench 2 at $16,843 officially (with Kilpatrick's chart curve peaking near ~$17,430). Analysis of 215 replies praised price-performance and code review but flagged missing native Computer Use (CUA), long-reasoning stability swings in Antigravity and AI Studio, removal of Argon and 3.1 Pro, and an inverted $18-to-$0 x-axis on the shared CursorBench 4.1 chart.

## Primary Public Sources

- [Google Blog: Introducing Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)
- [Logan Kilpatrick (X): Gemini 4 Neon Benchmarks](https://x.com/OfficialLoganK/status/2123198296122667053)
