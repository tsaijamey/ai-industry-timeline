# DeepSeek Publishes Super-Agent Architecture Essay and Open-Sources dsh-superagent-prototype

- **Event ID**: `2026-11-P01`
- **Date**: `2026-11-01 (open-source post dated 2026-10-31)`
- **Category**: `Products & Models (P)`
- **Entity**: DeepSeek Harness Team
- **Region / Scope**: China
- **Verification Level**: Primary official essay republication cross-checked with Zhihu technical Q&A

## Core Facts & Metrics

Following its August 2026 MIT-licensed DeepSeek Harness (dsh) release and 88-page Cordis paper, the DeepSeek Harness team published an architecture essay titled 'Super-agent Design Exploration: Toward More Autonomous Agent Systems' alongside the MIT-licensed prototype dsh-superagent-prototype (final reviewer Cui Tianyi also addressed questions in Zhihu thread 2099967518429524266). Targeting the human-attention bottleneck (estimating a single person can actively track only 3-5 concurrent sessions), the essay proposes a two-tier isolated Router/Worker architecture (Router handles interaction and dispatch without Bash access), on-demand context recall ('wasting context window is wasting model intelligence'), event filtering and subscription pass-through, context-as-cache with speculative execution, full-duplex asynchronous interaction, and Section 8.2 ideas for non-chat interfaces. Note: the Zhihu column summary is stamped 2026-10-31 while the official WeChat republication carries 2026-11-01.

## Primary Public Sources

- [Zhihu Column: Super-agent Design Exploration (p/2099987320443237060)](https://zhuanlan.zhihu.com/p/2099987320443237060)
- [Zhihu Q&A: Cui Tianyi Discussion on dsh-superagent-prototype](https://www.zhihu.com/question/2099967518429524266)
