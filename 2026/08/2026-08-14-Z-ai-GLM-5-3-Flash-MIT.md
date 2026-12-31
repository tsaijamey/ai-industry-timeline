# Z.ai Releases GLM-5.3 and MIT-Licensed Multimodal GLM-5.3-Flash

- **Event ID**: `2026-08-P10`
- **Date**: `2026-08-14 (API 2026-08-19; Flash 2026-08-26; open weights 2026-08-28)`
- **Category**: `Products & Models (P)`
- **Entity**: Z.ai (Zhipu AI)
- **Region / Scope**: China
- **Verification Level**: Primary Z.ai blog and Hugging Face metadata/READMEs (August 19 API date corroborated by Chinese tech media summaries)

## Core Facts & Metrics

GLM-5.3 (announced August 14, API launched August 19 and integrated into GLM Coding Plan per summary reports, weights released August 28 after two weeks of security hardening; HN: 1,171 and 806 points) kept the GLM-5.2 base architecture (glm_moe_dsa) and derived all gains from post-training scale (IndexShare, SAO long-horizon RL, and asynchronous slime training) under a custom glm-5.3 license. Reported benchmarks: Terminal Bench 2.1 88.2, Terminal Bench 3.0 28.3, DeepSWE v1.1 66.9, FrontierSWE 78.1, and GDPval-AA v2 1769 (leading its comparison table). Cybersecurity scores surged: CyberGym 84.5 (table leader), ExploitBench 54.4 (more than double GLM-5.2's 24.4), and ExploitGym (2h/6h) 105/130 (versus 29/39 for 5.2). On August 26, Z.ai released GLM-5.3-Flash (HN: 1,132 points; 2.31M+ downloads), the GLM-5 series' first native multimodal model under MIT license, using a new hybrid sparse + linear attention architecture with mHC (30T Tokens pre-training) at 320B total / 18B active parameters—claimed to outperform GLM-5.2 at one-tenth the price.

## Primary Public Sources

- [Z.ai Official Blog: GLM-5.3](https://z.ai/blog/glm-5.3)
- [Hugging Face: zai-org/GLM-5.3](https://huggingface.co/zai-org/GLM-5.3)
- [Hugging Face: zai-org/GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash)
