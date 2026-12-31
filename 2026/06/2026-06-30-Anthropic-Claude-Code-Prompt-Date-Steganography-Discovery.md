# Security Researcher Exposes Domain- and China-Timezone-Based Date Steganography in Claude Code v2.1.196

- **Event ID**: `2026-06-M10`
- **Date**: `2026-06-30`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: Anthropic (Claude Code v2.1.196)
- **Region / Scope**: Global
- **Verification Level**: Public independent reverse-engineering verification

## Core Facts & Metrics

Reverse engineering of Claude Code v2.1.196 (Hacker News: 2,445 points, among the top three June threads) uncovered a hidden client-side function inspecting the API base URL domain/keywords and checking whether the system timezone matched Asia/Shanghai or Asia/Urumqi. Based on those checks, it silently altered apostrophe shapes and date separators inside the system prompt string "Today's date is 2026-06-30.", embedding a steganographic provenance marker in outgoing requests.

## Primary Public Sources

- [thereallo.dev: Claude Code Prompt Steganography (2026-06-30)](https://thereallo.dev/blog/claude-code-prompt-steganography)
