# Anthropic and Mozilla: Claude Opus 4.6 Uncovers 22 Firefox Vulnerabilities in Two Weeks, Including CVE-2026-2796

- **Event ID**: `2026-03-M03`
- **Date**: `2026-03-06`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: Anthropic, Mozilla
- **Region / Scope**: Global
- **Verification Level**: Primary official security announcement (Anthropic, 2026-03-06) cross-checked with public CVE tracking

## Core Facts & Metrics

Anthropic disclosed results of a security collaboration with Mozilla in which Claude Opus 4.6 scanned nearly 6,000 C++ files and filed 112 distinct reports over two weeks, uncovering 22 real vulnerabilities in Firefox—14 rated high-severity, roughly one-fifth of Mozilla's total high-severity fixes for all of 2025. Most were patched in Firefox 148.0; public vulnerability documentation confirms inclusion of CVE-2026-2796. In exploit-writing tests costing roughly $4,000 in API spend across hundreds of attempts, the model produced only two rudimentary exploits inside a sandbox-disabled test environment, illustrating that automated discovery and remediation remained significantly cheaper and ahead of end-to-end exploitation, though with a potentially narrowing window. The announcement also noted prior discoveries of over 500 zero-days in open-source software and Linux kernel vulnerabilities.

## Primary Public Sources

- [Anthropic News: Mozilla Firefox security collaboration](https://www.anthropic.com/news/mozilla-firefox-security)
