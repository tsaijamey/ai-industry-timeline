# AI-Assisted Research Discloses Two CVSS 9.2 RCEs Within 24 Hours: Java4Shell and NGINX HTTP/2

- **Event ID**: `2026-11-M05`
- **Date**: `2026-11-17 to 2026-11-18`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: Calif Research / Wiz Research
- **Region / Scope**: Global
- **Verification Level**: Primary technical advisories published by Calif Research and Wiz Research (2026-11-17/18)

## Core Facts & Metrics

Following October's PHP2Shell disclosure, AI-assisted security research uncovered two CVSS 4.0 9.2 (Critical) internet-infrastructure remote code execution vulnerabilities within 24 hours. (1) On 2026-11-17, Calif Research disclosed Java4Shell (CVE-2026-114938), an unauthenticated remote heap-corruption, information-leak, and RCE flaw in OpenJDK's Base64 decoder (1,188 HN points); researcher Quang Luong used AI to find the bug in 1 hour and produce the first working exploit in 2 hours at under $200 in Token cost, framing the shift as the 'centaur hacker' era. (2) On 2026-11-18, Wiz Research and four other teams independently disclosed NGINX HTTP/2 RCE flaws (CVE-2026-123633 and CVE-2026-123007, the latter traceable back to NGINX 1.9.5 in 2015) affecting over 225M websites (1,521 HN points); Wiz disclosed using its Gemini 4-powered Wiz Atlas scanning framework to find both defects.

## Primary Public Sources

- [Calif Research: Java4Shell Technical Write-Up (2026-11-17)](https://calif.io/java4shell/)
- [Wiz Research: NGINX HTTP/2 RCE Vulnerabilities (2026-11-18)](https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities)
