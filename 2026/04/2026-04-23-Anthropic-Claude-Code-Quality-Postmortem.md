# Anthropic Engineering Publishes April 23 Postmortem Tracing Claude Code Regressions to Three Product Changes

- **Event ID**: `2026-04-M08`
- **Date**: `2026-04-23 (fixes completed 2026-04-20 in v2.1.116)`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: Anthropic Engineering
- **Region / Scope**: Global
- **Verification Level**: Primary official engineering postmortem

## Core Facts & Metrics

Addressing weeks of developer complaints (including high-engagement GitHub issues #42796 and #46829) alleging output degradation in Claude Code, Anthropic published an official postmortem on April 23, 2026 (following fixes shipped April 20 in v2.1.116). The team confirmed that neither the API nor underlying inference weights had degraded; instead, three separate product-layer changes affecting Claude Code, the Agent SDK, and Cowork caused the regression: (1) on March 4, lowering default reasoning effort from high to medium to reduce latency (reverted April 7); (2) on March 26, introducing a cleanup rule to prune stale reasoning traces after one hour of idle time, where a bug inadvertently stripped reasoning on every subsequent turn (fixed April 10); and (3) on April 16, adding a system-prompt instruction to reduce verbosity that negatively impacted certain outputs. The incident demonstrated how subtle harness and default-parameter tweaks can dramatically shift perceived Agent performance without model changes.

## Primary Public Sources

- [Anthropic Engineering: April 23 Postmortem](https://www.anthropic.com/engineering/april-23-postmortem)
