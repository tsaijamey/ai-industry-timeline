# Anthropic's Thariq Shihipar: Claude Code Builds Its Entire Harness Around Prompt Caching

- **Event ID**: `2026-02-Q04`
- **Date**: `2026-02-20`
- **Category**: `Notable Voices & Quotes (Q)`
- **Entity**: Thariq Shihipar (Anthropic Claude Code team)
- **Region / Scope**: United States
- **Verification Level**: Primary X post indexed by Simon Willison

## Core Facts & Metrics

Thariq Shihipar disclosed that the economics and latency viability of long-running Agentic coding products like Claude Code hinge heavily on prompt cache hit rates, to the point that Anthropic treats drops in cache hit rate as SEV-level operational incidents.

## Verbatim Quotes

> Long running agentic products like Claude Code are made feasible by prompt caching which allows us to reuse computation from previous roundtrips and significantly decrease latency and cost. [...] At Claude Code, we build our entire harness around prompt caching. A high prompt cache hit rate decreases costs and helps us create more generous rate limits for our subscription plans, so we run alerts on our prompt cache hit rate and declare SEVs if they're too low.
>
> — Thariq Shihipar, X post on Claude Code engineering, 2026-02-20

## Primary Public Sources

- [Thariq Shihipar — X post on prompt caching in Claude Code (2026-02-20)](https://twitter.com/trq212/status/2024574133011673516)
