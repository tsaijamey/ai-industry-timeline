# Google Cloud Next '26 Unveils Dual Eighth-Generation TPU 8t/8i Chips, TorchTPU, and Gemini Enterprise Agent Platform

- **Event ID**: `2026-04-P13`
- **Date**: `2026-04-22 to 2026-04-25 (TPU deep dive published 2026-04-23)`
- **Category**: `Products & Models (P)`
- **Entity**: Google Cloud
- **Region / Scope**: Global
- **Verification Level**: Primary official technical blog and conference summaries

## Core Facts & Metrics

At Google Cloud Next '26 (April 22-25, encompassing 260 product announcements; TPU deep dive published April 23), Google introduced its dual eighth-generation TPU architecture succeeding the seventh-generation Ironwood TPU (launched April 9, 2025). TPU 8t (training-focused) scales a 3D Torus superpod to 9,600 chips with nearly 3x higher compute than Ironwood, upgraded SparseCore for large MoE and embedding lookups, and TPUDirect Storage delivering 10x faster storage access for world models (such as Genie 3) and frontier pre-training. TPU 8i (inference and reinforcement-learning focused) adopts a Boardfly topology interconnecting up to 1,152 chips to cut all-to-all hops, triples on-chip SRAM, replaces the prior four SparseCores with a Collectives Acceleration Engine (CAE) lowering on-chip collective latency by 5x, and improves Agentic/MoE inference price-performance by up to 80% over Ironwood. Both chips deliver up to 2x better performance per watt. Software and platform launches included TorchTPU (native PyTorch Eager Mode supporting seamless JAX/PyTorch/Keras migration), general availability of Google Axion N4A custom Arm CPUs (supporting GKE Agent Sandbox with up to 2x price-performance versus comparable x86 VMs), and Gemini Enterprise Agent Platform (evolving from Vertex AI to unify Agent Studio/ADK, persistent Agent Runtime and Memory Bank, Agent Identity/Registry/Gateway, observability, and Wiz-powered Agentic Defense). On April 29, Alphabet CEO Sundar Pichai confirmed Google will begin shipping TPU hardware directly into select customers' data centers ([`2026-04-Q06`](./2026-04-29-Sundar-Pichai-TPU-Hardware-Antigravity-Remarks.md)).

## Primary Public Sources

- [Google Cloud Blog: TPU 8t and TPU 8i Technical Deep Dive](https://cloud.google.com/blog/products/compute/tpu-8t-and-tpu-8i-technical-deep-dive)
- [Google Cloud Blog: Google Cloud Next '26 Wrap-up](https://cloud.google.com/blog/topics/google-cloud-next/google-cloud-next-2026-wrap-up)
- [Google Cloud Blog: Next '26 Day 1 Recap](https://cloud.google.com/blog/topics/google-cloud-next/next26-day-1-recap)

## Related Events

- [`2026-04-Q06`](./2026-04-29-Sundar-Pichai-TPU-Hardware-Antigravity-Remarks.md) — Sundar Pichai Announces Direct On-Premise TPU Hardware Sales and Antigravity Agentic Workflows
