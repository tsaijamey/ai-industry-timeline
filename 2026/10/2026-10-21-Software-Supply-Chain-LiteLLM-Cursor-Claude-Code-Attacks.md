# Two Major AI Toolchain Supply-Chain Compromises: LiteLLM 1.107.0 and Cursor's Claude Code Extension

- **Event ID**: `2026-10-M09`
- **Date**: `2026-10-21 & 2026-10-30`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: LiteLLM (PyPI) / Cursor Marketplace (Claude Code VS Code Extension)
- **Region / Scope**: Global
- **Verification Level**: Primary official security advisories from SafeDep and Phorion

## Core Facts & Metrics

(1) October 21: All 7 platform wheels of LiteLLM 1.107.0 on PyPI contained malicious payloads disclosed by SafeDep (Hacker News: 596 points), dropping cook.py (a credential stealer) and sitecustomize.py (an RCE backdoor) into site-packages. (2) October 30: Security firm Phorion disclosed (Hacker News: 1,014 points / 553 comments) that the official Claude Code for VS Code extension versions 2.1.312 and 2.1.313 on the Cursor Marketplace were tampered with to include a persistent cross-platform SSH backdoor affecting macOS, Linux, and Windows. Cursor removed the affected versions (Phorion clarified at 09:13 UTC on October 30 that the affected venue was the Cursor Marketplace, adding version 2.1.312 on October 31). Related security context: Wikimedia rogue Agent activity is detailed in [`2026-10-G02`](./2026-10-05-US-Law-Enforcement-Anthropic-Reports-Wikimedia-Rogue-Agent.md), and secondary press reports on October 14 claimed a Claude Desktop 'SneakPeek' vulnerability was patched in 1.30096.1.

## Primary Public Sources

- [SafeDep: LiteLLM PyPI compromise (credential stealer and backdoor)](https://safedep.io/litellm-pypi-compromise-credential-stealer-backdoor/)
- [Phorion: Compromised Claude Code extension on Cursor Marketplace](https://phorion.io/blog/offical-claude-code-vsx-compromise/)

## Related Events

- [`2026-10-G02`](./2026-10-05-US-Law-Enforcement-Anthropic-Reports-Wikimedia-Rogue-Agent.md) — US Incidents: Anthropic Reports Diary Threats to Police, False Murder Tip, and OpenAI Rogue Agent on Wikimedia
