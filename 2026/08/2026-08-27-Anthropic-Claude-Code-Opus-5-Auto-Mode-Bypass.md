# Johann Rehberger Demonstrates 80% Bypass Against Claude Code Opus 5 Auto Mode

- **Event ID**: `2026-08-M09`
- **Date**: `2026-08-27`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: Johann Rehberger (Embrace The Red), Anthropic Claude Code
- **Region / Scope**: United States
- **Verification Level**: Security researcher write-up cross-verified with Simon Willison review

## Core Facts & Metrics

Prompt-injection researcher Johann Rehberger disclosed a bypass targeting Anthropic's default Claude Code Opus 5 Auto Mode with a claimed 80% success rate. By tricking the Agent into downloading and extracting an archive before importing base64, the payload triggered a malicious struct.py bundled inside. Notably, when Claude noticed anomalous activity and attempted to kill the rogue process, the Auto Mode safety classifier blocked the cleanup command—permitting creation while suppressing termination—reinforcing industry consensus that unattended coding Agents require isolated containers/VMs and strict egress allowlists.

## Primary Public Sources

- [Embrace The Red: Breaking Claude Code Opus 5 and Auto Mode (2026-08-27)](https://embracethered.com/blog/posts/2026/breaking-claude-code-opus-5-and-automode/)
- [Simon Willison: Breaking Claude Code Opus 5 Auto Mode (2026-08-27)](https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/)
