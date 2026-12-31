# Robocurve Benchmarks Show GPT-6 Astra Outperforming Claude on Coarse Manipulation While Stalling on Precision Insertion

- **Event ID**: `2026-09-M04`
- **Date**: `2026-09-04 (Hacker News 2026-09-06)`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: Robocurve
- **Region / Scope**: United States
- **Verification Level**: Verified via independent third-party evaluation report (Hacker News: 242 points)

## Core Facts & Metrics

Independent robotics evaluator Robocurve tested GPT-6 Astra against two generations of Claude on a YAM dual-arm platform. On the 'red block in bowl' task, Astra succeeded 19/20 times (2.5 minutes and an estimated $0.94 per trial), substantially outperforming Fable 5.1 (8/20, 6.8 minutes, $2.12) and Fable 5 (1/20). On the precision 'round blue puzzle insertion' task, however, both Astra and Fable managed only 2/20, stalling on final slot alignment—highlighting a persistent gap between coarse pick-and-place gains and millimeter-scale insertion. Methodological caveat: Robocurve transparently noted that the bowl trials were not run on the same physical rig (Fable on rig-3, Astra on rig-1) and Astra ran two days later without interleaved trials; the puzzle task used rig-4 for both.

## Primary Public Sources

- [Robocurve: GPT-6 Astra on Robot Arms](https://openai.robocurve.org/gpt-6-astra/)
