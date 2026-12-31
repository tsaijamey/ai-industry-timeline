# MisaZhu and Zeng Tao Merge CUDA-Like Compute Layer KUDA into Microkernel OS EwokOS

- **Event ID**: `2026-11-P16`
- **Date**: `2026-11-25 (optimization work through 2026-11-29)`
- **Category**: `Products & Models (P)`
- **Entity**: EwokOS (MisaZhu / Zeng Tao)
- **Region / Scope**: China
- **Verification Level**: Primary GitHub repository, sub-repository, and handover log verification

## Core Facts & Metrics

EwokOS, an Apache-2.0 microkernel operating system built from scratch since 2018-02-18 (7,803 commits over nearly 8 years and 10 months, 6,964 by MisaZhu), merged the CUDA-like driver API compute layer KUDA (projects/kuda) on 2026-11-25. KUDA supports offline 'nvcc -cubin' loading (PTX JIT and CUDA Graphs are not yet supported) across open-source GPU drivers for Broadcom VideoCore VI/VII, Qualcomm Adreno 690, and NVIDIA Jetson Orin Nano (GA10B) using a handwritten NIR-to-SASS compiler chain. Between 2026-11-25 and 2026-11-29, operator fusion raised Qwen3-4B Q4_K_M inference on Orin Nano from ~2.6 Tokens/sec to 27.92 Tokens/sec (25.21 Tokens/sec at 1K context), and work on Gemma 4 kernels began on the orin-ocean-gpu branch starting 2026-11-29. Separate timeline note: public dev.to write-ups and Chinese media identification of MisaZhu as Rokid founder Zhu Mingming occurred later on 2026-12-04 to 2026-12-05.

## Primary Public Sources

- [GitHub: MisaZhu/ewokos.projects (kuda)](https://github.com/MisaZhu/ewokos.projects/tree/master/kuda)
