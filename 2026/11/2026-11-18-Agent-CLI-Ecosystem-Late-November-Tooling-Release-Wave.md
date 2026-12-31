# Major Agent CLI and Desktop Tooling Platforms Ship Late-November Updates

- **Event ID**: `2026-11-P12`
- **Date**: `2026-11-18 to 2026-11-30`
- **Category**: `Products & Models (P)`
- **Entity**: Anthropic / OpenAI / Google / OpenCode / openJiuwen
- **Region / Scope**: Global
- **Verification Level**: Cross-checked official release changelogs across seven sources (2026-11-17 to 2026-11-19)

## Core Facts & Metrics

Five major Agent CLI and orchestration tools converged on a synchronized late-November baseline: (1) Anthropic Claude Code v2.1.328 (2026-11-19) enabled auto mode by default for cloud/gateway Opus and Sonnet, added '"onFailure": "block"' for mcp_tool hooks, stale-config diagnostics in /status, secret piping via 'mcp add-json -' stdin, and per-team-member compaction thresholds; (2) OpenAI Codex rust-v0.170.0 (2026-11-18) introduced WebRTC real-time voice in the TUI, cross-environment same-name MCP isolation experiments, Cloud disconnect keep-alive, and centralized Guardian review; (3) Google Antigravity shipped App v2.33.0 (2026-11-17, persistent remote SSH Agents) and CLI v1.5.11-v1.5.18 (Gemini 4 Neon support, dynamic run_workflow orchestration, swarm and swarm_monitor); (4) OpenCode v2.3.2 (2026-11-18) added silent background pre-compaction, timed-out command handoff to background execution, and moved system prompts from 'instructions' to the first 'developer' message, cutting GPT-6.2 per-step uncached input from ~14,000 Tokens down to 3 Tokens; and (5) openJiuwen WorkSwarm v0.2.9.beta5 (2026-11-18) introduced a 'Harnessless Development Paradigm'.

## Primary Public Sources

- Official release changelogs for Claude Code, Codex, Antigravity, OpenCode, and WorkSwarm (2026-11-17 to 2026-11-19)
