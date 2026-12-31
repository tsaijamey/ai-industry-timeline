# China: Rokid Open-Sources EwokOS + KUDA Compute Layer With First Jetson Orin Nano Benchmarks

- **Event ID**: `2026-12-P02`
- **Date**: `2026-12-04 to 2026-12-05`
- **Category**: `Products & Models (P)`
- **Entity**: Rokid (Misa Zhu, Yorkie Liu, Tao Zeng)
- **Region / Scope**: China
- **Verification Level**: Cross-verified against primary developer post, GitHub repository, and Tide News interview

## Core Facts & Metrics

Following the November 25 integration of the CUDA-like compute layer KUDA into the custom microkernel EwokOS by Rokid CEO Misa Zhu (MisaZhu) and Tao Zeng, lead architect Yorkie Liu published 'EwokOS Is Setting CUDA Free' on dev.to on December 4, 2026 at 20:15 CST. The post released initial Jetson Orin Nano benchmarks versus TensorRT Edge-LLM 0.12.0 and llama.cpp: Q4-quantized Llama-3.2-1B achieved 100.52 Tokens/s (1.10x–1.48x faster), running across Broadcom VideoCore VI/VII, Qualcomm Adreno 690, and Jetson Orin Nano (hand-written NIR-to-SASS backend). The repository passed 2,670 GitHub stars in a single day. After identity confirmation on December 5, Zhu told Tide News: 'This is my personal hobby—I dug it out over the past couple of days after writing it for eight years.'

## Verbatim Quotes

> This is my personal hobby—I dug it out over the past couple of days after writing it for eight years (translated from Chinese).
>
> — Misa Zhu, CEO of Rokid, interview with Tide News, 2026-12-05

## Primary Public Sources

- [dev.to — EwokOS Is Setting CUDA Free (Yorkie Liu)](https://dev.to/yorkie/ewokos-is-setting-cuda-free-k2l)
- [GitHub — MisaZhu/ewokos.projects (kuda)](https://github.com/MisaZhu/ewokos.projects/tree/master/kuda)
