# Empirical Audit of Jiayi Weng's 'Beating Neural Nets with Code': 237-Line Loader Unpacks 62.18 MiB / 239M Parameters

- **Event ID**: `2026-12-M10`
- **Date**: `2026-12-24`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: Jiayi Weng (Trinkle23897, OpenAI researcher in personal capacity)
- **Region / Scope**: United States
- **Verification Level**: Line-by-line source code and CSV benchmark verification of GitHub repository

## Core Facts & Metrics

OpenAI researcher Jiayi Weng used GPT-6.2/6.3 Astra to compile what appeared to be a 237-line model.py—in reality a compact loader unpacking a 62.18 MiB, 239-million-parameter 992-GMM Fisher Vector plus 4-bit QDA payload. Benchmark results temper sensationalized Chinese press coverage: on ImageNet it hit 66.0% Top-1 (beating single-crop AlexNet), but went 0–4 against CNNs across the remaining four vision benchmarks (including ResNet-18 at 69.8%); on Atari it lost 19–1–37 to Agent57 (with 25% sticky actions dropping Montezuma's Revenge score by 95.9% to 15,973); and in Go it rated ~1,290 Elo, losing to 1-visit KataGo (12.5% win rate). The underlying engineering thesis appears in [`2026-12-Q10`](./2026-12-24-Jiayi-Weng-Beating-Neural-Nets-With-Code.md).

## Primary Public Sources

- [GitHub — Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets)

## Related Events

- [`2026-12-Q10`](./2026-12-24-Jiayi-Weng-Beating-Neural-Nets-With-Code.md) — Jiayi Weng (OpenAI Researcher, Personal Blog): Code as a Zero-Token 'Cache of Intelligence'
