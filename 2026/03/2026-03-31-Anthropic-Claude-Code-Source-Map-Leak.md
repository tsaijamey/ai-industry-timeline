# Claude Code npm Package Accidentally Leaks Full Source via Source Map Days After OpenCode Auth Dispute

- **Event ID**: `2026-03-M10`
- **Date**: `2026-03-31 (OpenCode PR occurred 10 days prior)`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: Anthropic, Chaofan Shou, OpenCode (anomalyco/opencode), Bun
- **Region / Scope**: Global
- **Verification Level**: Cross-verified primary technical breakdown and GitHub pull request record (OpenCode PR #18186)

## Core Facts & Metrics

Security researcher Chaofan Shou discovered that an Anthropic npm release of Claude Code inadvertently shipped a .map source map exposing full readable commercial source code. Although quickly unpublished, mirrors spread widely across Hacker News (threads hitting 2,095 and 1,376 points). Technical inspections revealed multiple internal mechanisms: (1) anti-distillation defenses (ANTI_DISTILLATION_CC injecting fake_tools decoy definitions and encrypting internal connector text summaries); (2) undercover.ts stealth mode omitting internal codenames and 'Claude Code' attribution when committing to external repositories, marked 'NO force-OFF'; (3) Zig/Bun low-level client attestation (a placeholder cch=00000 header overwritten with a validation hash by Bun's native HTTP stack—mirroring legal pressure 10 days earlier that forced anomalyco/opencode PR #18186 to remove built-in Claude Pro/Max OAuth plugins and prompts); (4) an unreleased autonomous Agent mode codenamed KAIROS (featuring /dream nightly memory distillation, append-only daily logs, GitHub webhooks, a background daemon, and a 5-minute cron loop); and (5) regex frustration detection, an autoCompact loop bug wasting roughly 250,000 API calls per day, and an April Fools pet easter egg ('buddy'). Analysts noted that Bun—acquired by Anthropic—had an open March bug (2026-03-11, issue #28001) emitting source maps in production builds.

## Primary Public Sources

- [Alex Kim: Technical analysis of the Claude Code source leak](https://alex000kim.com/posts/2026-03-31-claude-code-source-leak/)
- [GitHub: anomalyco/opencode PR #18186](https://github.com/anomalyco/opencode/pull/18186)
