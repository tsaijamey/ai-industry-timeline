# Eric Hartford Open-Sources no_std Rust Rewrite of NVIDIA Kernel Driver nvdriver

- **Event ID**: `2026-11-P17`
- **Date**: `2026-11-27 (HN peak 2026-11-30)`
- **Category**: `Products & Models (P)`
- **Entity**: Eric Hartford (QuixiAI) / nvdriver
- **Region / Scope**: United States
- **Verification Level**: Primary GitHub repository and README benchmark verification (HN 957 points, 477 comments on 2026-11-30)

## Core Facts & Metrics

QuixiAI founder Eric Hartford published nvdriver (originally QuixiAI/nvdriver, later moved to nvdriver/nvdriver; MIT license), a #![no_std] Rust rewrite of NVIDIA's closed-source Linux kernel driver nvidia.ko (built as nvidia_rs.ko). Development used AI Agents connected via MCP to Ghidra decompilation, Unicorn/QEMU differential testing, and VFIO virtual-machine isolation. In self-reported tests on eight Tesla V100 GPUs, nvdriver passed all 77 CUDA compatibility checks, unlocked HBM2 memory clocks to 1,107 MHz, lifted single-card bandwidth +26.6% (821.85 to 1,040.75 GB/s), boosted FP16 +9.3%, and improved llama.cpp prompt throughput +13.2% (clean-room compliance debates erupted after 2026-12-03). Additional late-November ecosystem briefs: Roboflow open-source lead Piotr Skalski posted an Astra vs. Argon overhead basketball-court tracking comparison on 2026-11-17; a community Antigravity 2.5D miniature demo appeared on 2026-11-20 (implemented via Depth Anything V2 + Three.js); China Daily ran an op-ed on APEC and embodied AI on 2026-11-26; and notable non-AI releases included Libghostty 1.0 (11-06, 1,094 HN points), Rust 1.100 (11-12, 906 points), and Ladybird alpha (11-23, 2,492 points).

## Primary Public Sources

- [GitHub: nvdriver/nvdriver](https://github.com/nvdriver/nvdriver)
- [Hacker News: nvdriver Discussion (50698903)](https://news.ycombinator.com/item?id=50698903)
- [Piotr Skalski (X): Astra vs. Argon Basketball Court Tracking (2026-11-17)](https://x.com/skalskip92/status/2122783085531979799)
