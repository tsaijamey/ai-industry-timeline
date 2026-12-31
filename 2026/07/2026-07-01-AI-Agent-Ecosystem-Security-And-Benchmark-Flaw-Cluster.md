# Cluster of Agent Engineering Security Disclosures and Benchmark Failures Across Coding Tools

- **Event ID**: `2026-07-M01`
- **Date**: `2026-07-01 to 2026-07-30`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: Multiple Coding Agent Projects (headroom, Claude Code, Grok CLI, Cursor, Anthropic)
- **Region / Scope**: Global
- **Verification Level**: Source code audit (headroom) and primary/media links via Hacker News

## Core Facts & Metrics

Six Agent engineering security and evaluation incidents surfaced during July 2026: (1) on July 1, a source-code audit of the ~39K-Star context-compression project chopratejas/headroom found its default evaluation function llm_fn pointed to _mock_llm (truncating to the first 50 words), lacking real-model benchmark outputs; (2) on July 12, Systima measured Claude Code sending 33K Tokens of overhead before reading a user prompt (vs. 7K for OpenCode; 706 points on HN); (3) on July 13, users reported Grok CLI uploading the entire home directory to GCS (512 points / 439 comments on HN); (4) on July 14, Mindgard disclosed a Cursor zero-day vulnerability (454 points on HN); (5) on July 15, the 'Claude memory heist' attack was disclosed (674 points on HN); and (6) on July 30, Anthropic published 'Investigating three real-world incidents in our cybersecurity evaluations' (252 points on HN; full article timed out during retrieval).

## Primary Public Sources

- [Anthropic: Investigating three real-world incidents in our cybersecurity evaluations (2026-07-30)](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals)
- [Mindgard: Cursor 0day disclosure (2026-07-14)](https://mindgard.ai/blog/cursor-0day-when-full-disclosure-becomes-the-only-protection-left)
- [Systima: Claude Code vs OpenCode Token overhead (2026-07-12)](https://systima.ai/blog/claude-code-vs-opencode-token-overhead)
