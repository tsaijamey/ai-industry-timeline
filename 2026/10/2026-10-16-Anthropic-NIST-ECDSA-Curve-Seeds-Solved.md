# Anthropic Resolves 25-Year Mystery of NIST ECDSA Curve Seeds: lrand48 with Unix Timestamps, Not Hashes

- **Event ID**: `2026-10-M06`
- **Date**: `2026-10-16`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: Anthropic Frontier Red Team
- **Region / Scope**: United States
- **Verification Level**: Primary official research report

## Core Facts & Metrics

Anthropic's 10-author Frontier Red Team (quotes in [`2026-10-Q05`](./2026-10-16-Anthropic-Red-Team-ECDSA-Curve-Seeds-Quote.md); Hacker News: 1,066 points / 391 comments) disclosed that an internal research Claude model, given no hints, resolved in under 30 minutes the origin of the NIST FIPS 186-2 elliptic curve seeds for P-192, P-224, P-256, P-384, and P-521. Clarifying prior inaccurate claims that the seeds were timestamp hashes, the report confirmed they were outputs of the C standard library lrand48 pseudo-random number generator seeded with Unix timestamps (20 bytes sampled per candidate seed; all 10 prime-field curves used lrand48() >> 23, initialized between May 1997 and April 1998, with P-256 iterating 1,842 times and skipping the 876th usable candidate; 4 binary curves used apparently halved initialization timestamps corresponding when doubled to April 17, 1998). The team also traced the base points G of P-192 and 5 ANSI X9.62 example curves to the FreeLIP RNG. Anthropic donated the $36,864 bounty to ISRG and noted that the B-163 seed and base points for P-224, P-256, P-384, and P-521 remain unsolved. The team stressed this is not a cryptographic break or backdoor and instead strengthens confidence in the curves' integrity.

## Primary Public Sources

- [Anthropic Research (2026-10-16): Claude reveals ECDSA curve origins](https://www.anthropic.com/research/ecdsa-curve-origins)

## Related Events

- [`2026-10-Q05`](./2026-10-16-Anthropic-Red-Team-ECDSA-Curve-Seeds-Quote.md) — Anthropic Frontier Red Team on Discovering NIST ECDSA Curve Seeds: 'It's Just Timestamps'
