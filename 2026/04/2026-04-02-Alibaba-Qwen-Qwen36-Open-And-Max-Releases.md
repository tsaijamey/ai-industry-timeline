# Alibaba Rolls Out Qwen3.6 Family Including Open-Weight 35B-A3B, 27B, and Closed Qwen3.6-Max-Preview

- **Event ID**: `2026-04-P02`
- **Date**: `2026-04-02 to 2026-04-22 (phased releases)`
- **Category**: `Products & Models (P)`
- **Entity**: Alibaba (Qwen Team)
- **Region / Scope**: China
- **Verification Level**: Primary official blogs and Hugging Face model cards

## Core Facts & Metrics

Alibaba rolled out the Qwen3.6 model line across April 2026: Qwen3.6-Plus on April 2, open-weight Qwen3.6-35B-A3B on April 16 (Hugging Face repo created April 15), closed flagship early preview Qwen3.6-Max-Preview on April 18 (correcting secondary media references citing April 20), and open-weight Qwen3.6-27B on April 22 (repo created April 21). Both open-weight models carry an Apache 2.0 license, support multimodal image-text-to-text input, run natively at 262,144 Tokens of context (extensible to 1,010,000 Tokens), and support vLLM, SGLang, and KTransformers. Official Hugging Face README benchmarks: Qwen3.6-35B-A3B (8 routed + 1 shared active experts) scored 73.4 on SWE-bench Verified, 49.5 on SWE-bench Pro, 67.2 on SWE-bench Multilingual, 51.5 on Terminal-Bench 2.0, 86.0 on GPQA, 80.4 on LiveCodeBench v6, and 92.7 on AIME26; Qwen3.6-27B (Dense) scored 77.2 on SWE-bench Verified, 53.5 on SWE-bench Pro, 71.3 on SWE-bench Multilingual, 59.3 on Terminal-Bench 2.0, 66.0 on SuperGPQA, and 87.8 on GPQA Diamond. Qwen3.6-Max-Preview launched on Qwen Studio and Alibaba Cloud Bailian (model ID qwen3.6-max-preview) with OpenAI/Anthropic API compatibility and a preserve_thinking parameter to retain prior reasoning chains across multi-turn Agent workflows; Alibaba reported gains over Qwen3.6-Plus of +9.9 on SkillsBench, +6.3 on SciCode, +5.0 on NL2Repo, +3.8 on Terminal-Bench 2.0, +2.3 on SuperGPQA, +5.3 on QwenChineseBench, and +2.8 on ToolcallFormatIFBench. Separately, a secondary Hacker News citation noted an April 5 OpenRouter claim that Qwen3.6-Plus became the first model to process over 1T Tokens in a single day (unverified directly against the original X post).

## Primary Public Sources

- [Hugging Face: Qwen/Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)
- [Hugging Face: Qwen/Qwen3.6-27B](https://huggingface.co/Qwen/Qwen3.6-27B)
- [Qwen Official Blog: Qwen3.6](https://qwen.ai/blog?id=qwen3.6)
- [Qwen Official Blog: Qwen3.6-Max-Preview](https://qwen.ai/blog?id=qwen3.6-max-preview)
