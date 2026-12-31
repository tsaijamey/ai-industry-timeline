# Anthropic Demonstrates Autonomous Discovery of Cryptographic Algorithm Flaws in HAWK and 7-Round AES

- **Event ID**: `2026-07-M08`
- **Date**: `2026-07-28`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: Anthropic Frontier Red Team / ETH Zurich / Tel Aviv University / TU Berlin
- **Region / Scope**: Global
- **Verification Level**: Primary official research publication

## Core Facts & Metrics

Anthropic's Frontier Red Team reported that Claude Mythos Preview moved beyond finding implementation bugs to discovering mathematical flaws in cryptographic algorithms themselves (232 points on Hacker News; verbatim quotes in [`2026-07-Q06`](./2026-07-28-Anthropic-Red-Team-Claude-Finds-Cryptographic-Algorithm-Flaws.md)): (1) HAWK (NIST round-3 additional digital signature PQC candidate): 1 researcher working with the model for ~60 hours (~$100,000 in API cost) uncovered a non-trivial automorphism symmetry in the lattice isomorphism problem, halving effective key strength (2x weakening); authors were notified in June and coordinated disclosure with NIST. (2) 7-round AES-128: running under an autonomous scaffold (~$100,000 API cost, ~1 billion output Tokens), the model proposed the 'Mobius Bridge' technique accelerating the best known attack by 200-800x; 2 human researchers needed nearly a month to verify the result. Neither finding affects current production systems. Alongside the report, Anthropic partnered with ETH Zurich, Tel Aviv University, and TU Berlin to release CryptanalysisBench.

## Primary Public Sources

- [Anthropic Research: Discovering cryptographic weaknesses with Claude](https://www.anthropic.com/research/discovering-cryptographic-weaknesses)

## Related Events

- [`2026-07-Q06`](./2026-07-28-Anthropic-Red-Team-Claude-Finds-Cryptographic-Algorithm-Flaws.md) — Anthropic Frontier Red Team: Claude Finds Mathematical Flaws in Cryptographic Algorithms
