# Anthropic Releases Four Lean 4 Lattice-Cryptography Papers; CIRG Sees No Practical Threat to NIST Standards

- **Event ID**: `2026-11-M10`
- **Date**: `2026-11-30 (private disclosure 2026-11-16)`
- **Category**: `Milestones & Incidents (M)`
- **Entity**: Anthropic / Cryptography Incident Review Group (CIRG)
- **Region / Scope**: United States
- **Verification Level**: Primary Anthropic GitHub repository and CIRG Statement 1 (2026-11-30; HN 815 points, 440 comments)

## Core Facts & Metrics

Anthropic open-sourced four lattice-cryptography papers discovered by an internal research Claude model and formalized in Lean 4 (132 main theorems, 190 lemmas and corollaries), presenting a 'galactic' quasi-polynomial-time quantum algorithm targeting structured lattices (Ring-/Module-LWE). The same day, Anthropic disclosed using AI to uncover and patch an 18-year-old server firmware vulnerability. CIRG's independent preliminary assessment (noting Anthropic privately shared results on 2026-11-16) concluded the papers pose no practical attack threat to current NIST post-quantum standards ML-KEM and ML-DSA -- remaining purely asymptotic -- and do not improve classical attacks or quantum attacks against unstructured lattices, instead strengthening confidence in unstructured-lattice foundations. Note: a joint statement on 2026-12-05 clarified that an unrelated vulnerability privately reported earlier was separate from the 2026-11-30 lattice papers.

## Primary Public Sources

- [GitHub: anthropics/formal-math/lattices](https://github.com/anthropics/formal-math/tree/main/lattices)
- [CIRG Statement 1: Preliminary Assessment of Lattice Papers (2026-11-30)](https://cirg.org/statements/1/)
