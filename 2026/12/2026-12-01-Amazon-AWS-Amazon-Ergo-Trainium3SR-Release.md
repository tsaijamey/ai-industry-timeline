# AWS re:Invent 2026: Amazon Releases Open-Weight MoE Amazon Ergo and Previews Trainium3SR

- **Event ID**: `2026-12-P01`
- **Date**: `2026-12-01`
- **Category**: `Products & Models (P)`
- **Entity**: Amazon Frontier Model Research / AWS
- **Region / Scope**: United States
- **Verification Level**: Primary official Amazon announcement page (OpenAI-AWS partnership page pending full capture)

## Core Facts & Metrics

Amazon Frontier Model Research released Amazon Ergo, a fully open-weight Agent reasoning MoE model (1,840 points on Hacker News): 1.1T total parameters, 55B active parameters, native 1M context window, and 128K maximum output, pretrained at 96% goodput with bit-level deterministic fault tolerance on a custom 11-month training stack. Published benchmarks: DeepSWE 74.2% (behind Kimi K3.1 Pro at 77.9%), AutomationBench-AA 70.0, FrontierSWE v2 31.5% (#1 open-weight), Terminal-Bench 4.0 46.2%, Terminal-Bench Science 0.1 21.3%, and internal FMR-Bench 65.4% (averaging 14.3 minutes and $1.41 per task). Hosted on Amazon Bedrock (AWS Nitro zero-retention) at $1 input / $3 output per million Tokens ($0.03 cached). On silicon, Trainium3 measured 400+ Tokens/s, the dedicated-SRAM Trainium3SR Turbo preview reached 2,200 Tokens/s, and Amazon updated Trainium4 plans (expected H2 2027; targeting 10x compute, 5x bandwidth, and 2x memory capacity). Weights are open on Hugging Face with Day-1 support for SGLang, vLLM, Claude Code, Codex, OpenCode, and Kiro. Commercial disclosures appear in [`2026-12-C01`](./2026-12-01-AWS-Custom-Chips-25B-Run-Rate.md).

## Primary Public Sources

- [Amazon Official Announcement — Amazon Ergo](https://www.aboutamazon.com/amazon-ergo)
- [OpenAI — OpenAI and AWS at re:Invent 2026](https://openai.com/index/openai-aws-reinvent-2026/)

## Related Events

- [`2026-12-C01`](./2026-12-01-AWS-Custom-Chips-25B-Run-Rate.md) — AWS re:Invent 2026: Custom Silicon Exceeds $25B Annualized Run Rate (Targeting $50B) and OpenAI Security Partnership Expands
