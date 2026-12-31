# Two Contrasting AI Browser Experiments: Multi-Agent 1M-Line Rust Engine vs. Single-Agent 20K-Line Binary

- **Event ID**: `2026-01-M05`
- **Date**: `2026-01-19 & 2026-01-27`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: Cursor (Wilson Lin); embedding-shapes
- **Region / Scope**: Global
- **Verification Level**: Hands-on compilation and runtime verification documented in Simon Willison's archive

## Core Facts & Metrics

Two contrasting experiments demonstrated AI-generated browser engineering in January 2026. On 2026-01-19, Cursor engineer Wilson Lin coordinated hundreds of concurrent Agents (planners, sub-planners, workers, and judges) for nearly a week to write over 1 million lines of Rust across 1,000 files (later videos cited over a thousand parallel Agents and ~1.6 million lines) building the FastRender browser engine from scratch, embedding WhatWG and CSS-WG specifications as Git submodules. Although initial CI failed and build documentation was missing, fixes arrived within 24 hours; Simon Willison compiled and ran it on macOS to render Google and his blog, pulling his prior 2029 expectation forward by three years. On 2026-01-27, developer embedding-shapes built 'one-agent-one-browser' using one human, one Codex CLI Agent, and three days to produce 20,000 lines of zero-crate-dependency Rust calling native OS image and text frameworks, compiling to a 1MB macOS binary capable of rendering blogs and SVG icons.

## Primary Public Sources

- [GitHub: wilsonzlin/fastrender](https://github.com/wilsonzlin/fastrender)
- [Simon Willison Weblog (Jan 2026 Archive)](https://simonwillison.net/2026/Jan/)
