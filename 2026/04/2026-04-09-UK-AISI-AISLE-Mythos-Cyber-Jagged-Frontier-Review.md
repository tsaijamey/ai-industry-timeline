# Independent Audits of Claude Mythos Preview Show Strong CTF Gains Alongside High False Positives on Patched Code

- **Event ID**: `2026-04-M03`
- **Date**: `2026-04-09 to 2026-04-17`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: UK AI Security Institute (AISI), AISLE, Vidoc Security
- **Region / Scope**: International
- **Verification Level**: Primary official evaluations and security research blogs

## Core Facts & Metrics

Following Anthropic's Project Glasswing rollout, independent evaluations offered sharply contrasting findings on Claude Mythos Preview's cyber capabilities. On April 13, 2026, the UK AI Security Institute (AISI) published an independent assessment confirming significant gains over prior frontier models in capture-the-flag (CTF) challenges and multi-step attack simulations. Conversely, security firm AISLE (updated April 9, widely discussed April 11) found that smaller and open-weight models—including GPT-OSS-120b, Qwen3 32B, GPT-OSS-20b, and DeepSeek R1—matched Mythos at 3/3 detection rates on unpatched vulnerabilities; however, on patched FreeBSD code specificity tests, only GPT-OSS-120b achieved 3/3 correct passes while the other models generated widespread false positives (such as fabricating signed-integer bypass arguments). Vidoc Security (April 17) and Tom's Hardware (April 10) also questioned overstated marketing claims, underscoring a wide engineering gap between vulnerability sensitivity and patch specificity.

## Primary Public Sources

- [UK AISI: Evaluation of Claude Mythos Preview's Cyber Capabilities](https://www.aisi.gov.uk/blog/our-evaluation-of-claude-mythos-previews-cyber-capabilities)
- [AISLE: AI Cybersecurity After Mythos — The Jagged Frontier](https://aisle.com/blog/ai-cybersecurity-after-mythos-the-jagged-frontier)
