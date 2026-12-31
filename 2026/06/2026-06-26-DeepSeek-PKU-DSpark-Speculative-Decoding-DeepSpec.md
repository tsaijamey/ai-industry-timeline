# DeepSeek-AI and Peking University Release DSpark Speculative Decoding (DeepSpec); arXiv Posted July 6

- **Event ID**: `2026-06-M09`
- **Date**: `2026-06-26 (repo) / 2026-06-27 (PDF circulated); arXiv posted 2026-07-06`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: DeepSeek-AI / Peking University
- **Region / Scope**: China
- **Verification Level**: Primary GitHub API, arXiv API, and full 33-page paper review

## Core Facts & Metrics

DeepSeek-AI and Peking University created the open-source repository deepseek-ai/DeepSpec on June 26 (reaching 7,373 stars by December 28, 2026), with the 33-page DSpark paper PDF circulating on June 27 and topping Hacker News (797 points). Crucial timestamp clarifications via arXiv API: (1) arXiv:2607.05147v1 was formally posted on July 6, 2026 at 14:28:06 UTC—roughly nine days after the June 27 PDF circulation—so it should not be misattributed as a June arXiv publication; (2) DeepSeek-V4's arXiv:2606.19348 carries an original published timestamp of April 26, 2026 at 14:49:33 UTC and is not a June release. DSpark pairs a parallel DFlash backbone with a lightweight semi-autoregressive Markov head and a confidence scheduler; a two-step asynchronous delay adopted for CUDA-graph and zero-overhead scheduling doubles as a lossless rejection-sampling 'causal wall'. Representative production speedups are 60%–85% on DeepSeek-V4-Flash and 57%–78% on V4-Pro (the paper explicitly cautions that headline 661%/406% figures reflect ratio amplification at extreme SLA settings near physical bounds).

## Primary Public Sources

- [GitHub: deepseek-ai/DeepSpec](https://github.com/deepseek-ai/DeepSpec)
