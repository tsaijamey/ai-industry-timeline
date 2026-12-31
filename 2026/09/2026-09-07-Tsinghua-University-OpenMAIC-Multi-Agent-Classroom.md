# Tsinghua Team Open-Sources Multi-Agent Interactive Teaching System OpenMAIC

- **Event ID**: `2026-09-P05`
- **Date**: `2026-09-07`
- **Category**: `Products & Models (P)`
- **Entity**: Tsinghua University (THU-MAIC)
- **Region / Scope**: China
- **Verification Level**: Verified via static source-code inspection of the public GitHub repository

## Core Facts & Metrics

A Tsinghua University team open-sourced OpenMAIC, a multi-Agent interactive classroom platform. Full static inspection of the repository confirms that its 'AI instructor pointing while lecturing' visual effect is not a live screen recording or physical cursor: it executes structured course JSON action arrays ('laser' and 'spotlight' targeting element IDs), dynamically measures DOM bounding boxes during playback to render overlays, and compiles MP4 video offline via GSAP timelines, headless Chromium frame-by-frame seek screenshots, and FFmpeg.

## Primary Public Sources

- [GitHub: THU-MAIC/OpenMAIC](https://github.com/THU-MAIC/OpenMAIC)
