# Andrej Karpathy Open-Sources Single-GPU Autonomous Research Framework autoresearch

- **Event ID**: `2026-03-P05`
- **Date**: `2026-03-07`
- **Category**: `Products & Models (P)`
- **Entity**: Andrej Karpathy
- **Region / Scope**: Global
- **Verification Level**: Primary GitHub repository verification

## Core Facts & Metrics

Andrej Karpathy released karpathy/autoresearch under the MIT license—a minimal autonomous research harness built on a stripped-down single-H100 version of nanochat. It consists of three core files: prepare.py (fixed read-only setup), train.py (the sole file editable by the Agent), and program.md (human-authored research instructions). Each experiment uses a fixed 5-minute wall-clock training budget optimizing a single metric (val_bpb), enabling roughly 12 iterations per hour and about 100 overnight. The repository recorded 103.1k Stars and 14.0k Forks and spurred community ports for macOS/MLX, RTX, and AMD GPUs.

## Primary Public Sources

- [GitHub: karpathy/autoresearch](https://github.com/karpathy/autoresearch)
