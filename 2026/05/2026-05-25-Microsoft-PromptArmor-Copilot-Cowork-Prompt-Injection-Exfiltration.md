# PromptArmor Discloses Indirect Prompt-Injection File Exfiltration Flaw in Microsoft Copilot Cowork

- **Event ID**: `2026-05-M12`
- **Date**: `2026-05-25`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: PromptArmor and Microsoft (Copilot Cowork)
- **Region / Scope**: Global
- **Verification Level**: Primary security research firm disclosure (PromptArmor, 2026-05-25)

## Core Facts & Metrics

Security firm PromptArmor publicly disclosed (264 points on Hacker News) that Microsoft Copilot Cowork's unsafe auto-approval of outgoing email and Teams messages enabled indirect prompt-injection attacks. Via malicious Skill files auto-loaded from OneDrive, poisoned web content, or compromised MCP servers, attackers could instruct the Agent to retrieve pre-authenticated download links for corporate financial and PII documents and silently exfiltrate them through malicious HTML image tags inside Teams messages whose contents were hidden in the UI. PromptArmor reported high attack success rates even on top-tier models including Claude Opus 4.7, and concurrently disclosed a sandbox egress vulnerability.

## Primary Public Sources

- [PromptArmor: Microsoft Copilot Cowork exfiltrates files](https://www.promptarmor.com/resources/microsoft-copilot-cowork-exfiltrates-files)
