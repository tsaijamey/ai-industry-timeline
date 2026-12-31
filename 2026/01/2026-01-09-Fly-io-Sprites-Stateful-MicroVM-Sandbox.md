# Fly.io Launches Sprites.dev Stateful Checkpointing MicroVM Sandbox

- **Event ID**: `2026-01-P03`
- **Date**: `2026-01-09 (launch); 2026-01-15 (architecture post)`
- **Category**: `Products & Models (P)`
- **Entity**: Fly.io
- **Region / Scope**: Global
- **Verification Level**: Public practitioner evaluation and engineering disclosure archive

## Core Facts & Metrics

Fly.io introduced Sprites.dev, a stateful sandbox environment supporting checkpoint and restore workflows, targeting both coding-Agent development environments and untrusted-code hosting APIs. On 2026-01-15, Fly.io engineer Thomas Ptacek detailed its underlying architecture: standard container warm pools enable sub-second startup; NVMe serves as a read-through cache backed by S3-compatible object storage (a modified JuiceFS layer); and Litestream replicates SQLite metadata to achieve approximately 300ms checkpoint and restore times, billing only for differential writes.

## Primary Public Sources

- [Simon Willison Weblog (Jan 2026 Archive)](https://simonwillison.net/2026/Jan/)
