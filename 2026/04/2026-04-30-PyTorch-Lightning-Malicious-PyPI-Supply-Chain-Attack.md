# Semgrep Discloses 'mini Shai-Hulud' Supply-Chain Malware in PyPI lightning 2.6.2 and 2.6.3

- **Event ID**: `2026-04-M09`
- **Date**: `2026-04-30`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: PyPI lightning / Semgrep Security Research
- **Region / Scope**: Global
- **Verification Level**: Primary security research disclosure

## Core Facts & Metrics

Semgrep disclosed a supply-chain compromise affecting versions 2.6.2 and 2.6.3 of the widely used PyTorch Lightning PyPI package (lightning), employed across image classification, LLM fine-tuning, and diffusion-model training. The tampered releases embedded an obfuscated JavaScript payload inside _runtime that executed upon installation and import, harvesting credentials, authentication Tokens, environment variables, and cloud keys. The malware also attempted to poison GitHub repositories—injecting .claude/ and .vscode/ directories and creating public repositories named EveryBoiWeBuildIsaWormBoi—and was attributed to the same threat cluster as the mini Shai-Hulud campaign, explicitly targeting AI developer workstations and coding Agent directories.

## Primary Public Sources

- [Semgrep Blog: Malicious Dependency in PyTorch Lightning](https://semgrep.dev/blog/2026/malicious-dependency-in-pytorch-lightning-used-for-ai-training/)
