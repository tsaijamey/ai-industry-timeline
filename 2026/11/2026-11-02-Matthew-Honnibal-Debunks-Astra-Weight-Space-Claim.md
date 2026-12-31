# Viral 'Astra Reads and Writes Raw Weights' Claim Corrected After Experiment-by-Experiment Audit

- **Event ID**: `2026-11-M01`
- **Date**: `2026-11-02 to 2026-11-03`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: rikiyat / Matthew Honnibal (spaCy) / Simon Willison
- **Region / Scope**: Global
- **Verification Level**: Side-by-side verification of original blog post and Matthew Honnibal's rebuttal (2026-11-02/03)

## Core Facts & Metrics

On 2026-11-02, a blog post titled 'Astra can read and write weights to improve Qwen' drew 2,971 points and 898 comments on Hacker News by claiming GPT-6 Astra raised Qwen3.5-0.8B on MATH-500 from 7.9% to 48.1% merely by inspecting raw weights. The following day (2026-11-03), spaCy creator Matthew Honnibal published an experiment-by-experiment rebuttal (1,045 HN points) demonstrating that tool-free inspection of raw floating-point weights occurred only on tiny 17K-172K parameter toy networks; every real LLM experiment (including Qwen3.5-0.8B and a failed Gemma 3 270M attempt) wrote Python scripts and ran up to 50 batches of practice problems -- effectively AI writing code to tune weights. Separately, on 2026-11-03, Simon Willison showed Qwen 3.8 27B could similarly interpret small weights.

## Primary Public Sources

- [rikiyat Blog: Weight-Space Programming (2026-11-02)](https://rikiyat.github.io/blog/weight-space-programming/)
- [Matthew Honnibal: Astra Read/Write Misleading Audit (2026-11-03)](https://honnibal.dev/blog/astra-read-write-misleading)
