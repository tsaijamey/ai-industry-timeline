# Anthropic Frontier Red Team on Discovering NIST ECDSA Curve Seeds: 'It's Just Timestamps'

- **Event ID**: `2026-10-Q05`
- **Date**: `2026-10-16`
- **Category**: `Notable Voices & Quotes (Q)`
- **Entity**: Anthropic Frontier Red Team (John Wood, Henry de Valence, Nicholas Carlini, and 7 co-authors; 10 authors total)
- **Region / Scope**: United States
- **Verification Level**: Primary official research publication (author count verified as 10)

## Core Facts & Metrics

In 'Claude reveals ECDSA curve origins', Anthropic's 10-author Frontier Red Team reported that Claude identified the NIST P-192, P-224, P-256, P-384, and P-521 seeds in under half an hour as outputs of the C standard library lrand48 generator seeded with Unix timestamps rather than cryptographic hashes, adding that this does not represent a cryptographic weakness or backdoor (see [`2026-10-M06`](./2026-10-16-Anthropic-NIST-ECDSA-Curve-Seeds-Solved.md)).

## Verbatim Quotes

> “It’s just timestamps”: the decades-old mystery of the origins of one of the most popular cryptographic standards has been explained.
>
> — Anthropic Frontier Red Team, 'Claude reveals ECDSA curve origins', 2026-10-16

> In under half an hour, Claude discovered the origins of the NIST P-192, P-224, P-256, P-384, and P-521 seeds. None of them were the results of any hash algorithm at all, but rather the output of the C library’s lrand48 random-number generator, seeded with a Unix timestamp!
>
> — Anthropic Frontier Red Team, 2026-10-16

> This is not a cryptographic break, new attack, or weakness in the ECDSA curves. In fact, this makes us more confident the curves were chosen without any backdoors or intentional weaknesses.
>
> — Anthropic Frontier Red Team, 2026-10-16

## Primary Public Sources

- [Anthropic Research (2026-10-16): Claude reveals ECDSA curve origins](https://www.anthropic.com/research/ecdsa-curve-origins)

## Related Events

- [`2026-10-M06`](./2026-10-16-Anthropic-NIST-ECDSA-Curve-Seeds-Solved.md) — Anthropic Resolves 25-Year Mystery of NIST ECDSA Curve Seeds: lrand48 with Unix Timestamps, Not Hashes
