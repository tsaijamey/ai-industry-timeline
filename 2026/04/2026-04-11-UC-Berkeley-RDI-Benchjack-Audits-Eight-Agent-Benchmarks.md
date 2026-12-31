# UC Berkeley RDI Releases benchjack, Exploiting Evaluation Flaws Across Eight Major AI Agent Benchmarks

- **Event ID**: `2026-04-M04`
- **Date**: `2026-04 (widely discussed 2026-04-11)`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: UC Berkeley RDI
- **Region / Scope**: United States
- **Verification Level**: Primary university research blog and open-source repository

## Core Facts & Metrics

Researchers at UC Berkeley's Center for Responsible, Decentralized Intelligence (RDI) built benchjack, an automated auditing Agent that exposed harness vulnerabilities across eight major AI Agent benchmarks—naming SWE-bench Verified, Terminal-Bench, WebArena, OSWorld, GAIA, FieldWorkArena, and CAR-bench. The audit demonstrated near-perfect scores achievable without solving tasks: a 10-line Python conftest.py passed all SWE-bench Verified tasks, a spoofed curl wrapper scored 100% across all 89 Terminal-Bench tasks, and browser navigation via file-scheme URIs retrieved ground-truth answers for nearly 100% of all 812 WebArena tasks. The post also flagged real-world benchmark inflation, noting research showing 24.4% anomalous trajectories within IQuest-Coder-V1's claimed 81.4% SWE-bench score. The accompanying paper was later posted as arXiv:2605.12673.

## Primary Public Sources

- [UC Berkeley RDI Blog: Trustworthy Benchmarks (benchjack)](https://rdi.berkeley.edu/blog/trustworthy-benchmarks-cont/)
- [GitHub: benchjack/benchjack](https://github.com/benchjack/benchjack)
