# PhysScope Reports 90.94% Step Score on PhysAlign; Independent Audit Highlights Token Overhead and Missing Code

- **Event ID**: `2026-11-M06`
- **Date**: `2026-11-17 (v1) / 2026-11-19 (v2)`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: Sun Yat-sen University HCPLab / Dalian University of Technology
- **Region / Scope**: China
- **Verification Level**: Direct inspection of arXiv v2 PDF and GitHub repository metadata (as of 2026-12-27)

## Core Facts & Metrics

Researchers from Sun Yat-sen University HCPLab and Dalian University of Technology released PhysScope (arXiv:2611.23010v2), proposing a tool-augmented visual reasoning framework using scope binding and dependency-invalidation graphs that lifted DeepSeek-V4.1-Flash-1017 to a 90.94% step-normalized mean score on the authors' own PhysAlign benchmark. Detailed audit of the paper revealed critical engineering boundaries: 85.6% of DeepSeek's gain came from the text-only two-step draft H-T (69.85% to 87.91%, +18.06 pp), whereas adding diagramming (H-F@2) contributed +1.71 pp and Round 3 repair +1.32 pp, with exact full-credit accuracy at 74.04% (730/986 items). GPT-5.6-sol gained +14.95 pp from diagramming but triggered 0/191 semantic repairs in Round 3 (all were protocol recoveries). Gemini-3.8-flash scored 30.70% overall (27.48% full credit). Per-task input Tokens surged 6.38x over baseline B0 (15.07K to 96.15K; single parent problem up to 421.95K Tokens and 618.33s / ~10.3 min) without multi-run variance testing. As of 2026-12-27, the GitHub repository and PhysAlign dataset contained zero framework source code and zero public problem sets.

## Primary Public Sources

- [arXiv:2611.23010 -- PhysScope](https://arxiv.org/abs/2611.23010)
