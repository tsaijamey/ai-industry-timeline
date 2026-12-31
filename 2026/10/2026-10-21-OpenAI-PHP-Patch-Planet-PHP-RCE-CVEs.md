# OpenAI 'Patch the Planet' Coordinates Disclosure of Two Critical PHP RCE CVEs

- **Event ID**: `2026-10-M08`
- **Date**: `2026-10-21`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: OpenAI, Calif, Wiz, PHP Foundation, Cloudflare
- **Region / Scope**: Global
- **Verification Level**: Primary official announcements from both OpenAI and the PHP Foundation

## Core Facts & Metrics

The PHP project issued emergency security releases 8.5.12, 8.4.27, 8.3.36, and 8.2.35 on October 21 (Hacker News: 1,107 points for 8.2.35; 816 points for the PHP Foundation blog) patching two unauthenticated critical remote code execution flaws: CVE-2026-109618 (memory_limit OOM corruption) and CVE-2026-109619 (stale global state after fatal errors). OpenAI's 'Patch the Planet' summary disclosed that security team Calif discovered one critical flaw using GPT-5.6 Sol, while Wiz independently discovered and reported both vulnerabilities; PHP maintainers and Cloudflare coordinated a two-month remediation window prior to disclosure. On October 22, a community thread discussed an accidental embargo leak (Hacker News: 753 points).

## Primary Public Sources

- [OpenAI: Coordinated disclosure of critical vulnerabilities ('Patch the Planet')](https://openai.com/index/coordinated-disclosure-of-critical-vulnerabilities/)
- [PHP Foundation (2026-10-21): Security release and hardening update](https://thephp.foundation/blog/2026/10/21/todays-php-security-release-and-how-were-strengthening-php-security/)
