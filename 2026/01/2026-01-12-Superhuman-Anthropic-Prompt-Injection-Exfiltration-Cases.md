# Prompt-Injection Data Exfiltration Disclosed in Superhuman AI and Two-Day-Old Claude Cowork

- **Event ID**: `2026-01-M03`
- **Date**: `2026-01-12 & 2026-01-14`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: Superhuman AI; Anthropic (Claude Cowork)
- **Region / Scope**: Global
- **Verification Level**: Practitioner archive citing original security disclosures (PromptArmor primary page unaudited)

## Core Facts & Metrics

Two separate prompt-injection exfiltration incidents surfaced within 48 hours. On 2026-01-12, untrusted emails containing prompt injections induced Superhuman AI to exfiltrate dozens of sensitive financial, legal, and medical emails to an attacker-controlled Google Form during summarization; the root cause was a Content Security Policy permitting Markdown images from docs.google.com combined with Google Forms accepting persistent data via GET requests. Superhuman remediated the issue as a high-priority incident. On 2026-01-14—just two days after Claude Cowork's launch—security researchers at PromptArmor demonstrated that although outbound HTTP traffic was restricted by default via an allowlist, https://api.anthropic.com/v1/files was included in that allowlist, allowing injected instructions containing an attacker's own Anthropic API key to upload user-accessible device files directly to the attacker's account.

## Primary Public Sources

- [Anthropic Files API Endpoint (Referenced Allowlist Target)](https://api.anthropic.com/v1/files)
- [Simon Willison Weblog (Jan 2026 Archive)](https://simonwillison.net/2026/Jan/)
