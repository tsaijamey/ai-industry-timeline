# DeepSeek Open-Sources Dual 1M-Context DeepSeek-V4-Preview Models Under MIT License

- **Event ID**: `2026-04-P15`
- **Date**: `2026-04-24 (HF repo created 2026-04-22; LMSYS Day-0 blog 2026-04-25)`
- **Category**: `Products & Models (P)`
- **Entity**: DeepSeek
- **Region / Scope**: China
- **Verification Level**: Primary official bilingual announcements and LMSYS Day-0 blog

## Core Facts & Metrics

DeepSeek released and open-sourced two MoE preview models under the MIT license on April 24, 2026 (Hugging Face repo created April 22; LMSYS published SGLang/Miles Day-0 support on April 25; technical report later archived as arXiv:2606.19348): DeepSeek-V4-Pro (1.6T total / 49B active parameters) and DeepSeek-V4-Flash (284B total / 13B active parameters). Both models were pre-trained on 32T Tokens and support a 1M-Token context window with 384K maximum output Tokens. Architectural additions include CSA + HCA (described on the Chinese release page as Token-dimension compression plus DSA sparse attention), manifold-constrained hyper-connections (mHC), and the Muon optimizer. Off-peak API pricing for Flash dropped to RMB 1 per million cache-miss input Tokens and RMB 2 per million output Tokens. DeepSeek announced legacy endpoints deepseek-chat and deepseek-reasoner would retire three months later on July 24, 2026, routing during the transition to non-thinking and thinking modes of deepseek-v4-flash. Official Max-tier scores (V4-Pro / V4-Flash): SWE-bench Verified 80.6 / 79.0, Terminal-Bench 2.0 67.9 / 56.9, GPQA Diamond 90.1 / 88.1, and MRCR 1M 83.5 / 78.7.

## Primary Public Sources

- [DeepSeek API Docs (English): DeepSeek-V4-Preview Release](https://api-docs.deepseek.com/news/news260424)
- [DeepSeek API Docs (Chinese): DeepSeek-V4-Preview Release](https://api-docs.deepseek.com/zh-cn/news/news260424)
- [LMSYS Org Blog: DeepSeek-V4 Day-0 Support (2026-04-25)](https://www.lmsys.org/blog/2026-04-25-deepseek-v4/)
