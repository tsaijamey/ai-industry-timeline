# Contributing to ai-industry-timeline

Thank you for helping keep the public record of the AI industry accurate, verifiable, and permanently open.

All content in this repository is authored in **English** and anchored to **primary public sources**. Contributions from both human researchers and AI agents are welcome provided they pass the same verification and formatting bar.

---

## Ways to Contribute

1. **Submit a new primary-sourced event** for the current rolling year (`2026` onward).
2. **Correct a metric, date, entity, or broken link** in an existing event file (please reference its `[YYYY-MM-XNN]` Event ID).
3. **Help backfill historical years (`2025`, `2024`, `2023`, `2022`)**, working in reverse-chronological order back to November 2022.
4. **Improve validation or indexing scripts** (schema checks, filename linting, dead-link detection).

---

## Directory & File Naming Contract

Every event must be placed under its corresponding year and zero-padded month folder using this exact pattern:

```text
YYYY/MM/YYYY-MM-DD-<Entity>-<Concise-Title>.md
```

### Naming Rules

- **Directory**: `YYYY/MM/` (e.g., `2026/01/`, `2025/11/`).
- **Date prefix**: ISO 8601 format `YYYY-MM-DD` matching the parent directory.
- **Entity**: Primary company, institution, or individual in ASCII Title-Case separated by hyphens (`Tailwind-Labs`, `SK-Hynix`, `AWS`, `OpenAI`).
- **Concise title**: Plain English, ASCII letters and digits only, hyphen-separated, containing **at most 5 nouns / content words**.
- **No duplicates**: Check `<YYYY>/<MM>/README.md` before creating a new file to ensure the event is not already covered.

### Valid vs. Invalid Filenames

| Status | Example | Reason |
| :---: | :--- | :--- |
| Valid | `2026/01/2026-01-07-Tailwind-Labs-AI-Impact-75Pct-Layoffs.md` | ISO date, clear entity, 4-word title, ASCII hyphens |
| Valid | `2026/12/2026-12-01-AWS-Custom-Chips-25B-Run-Rate.md` | ISO date, clear entity, 5-word title, ASCII hyphens |
| Invalid | `2026/1/2026-1-7-tailwind_layoffs.md` | Missing zero-padding, underscores instead of hyphens |
| Invalid | `2026/01/2026-01-07-Tailwind-Labs-Cuts-75-Percent-Of-Its-Engineering-Team-After-AI-Traffic-Drop.md` | Exceeds the 5-noun title limit |
| Invalid | `2026/01/Tailwind-Labs-Layoffs.md` | Missing ISO date prefix |

---

## Event Markdown Template

Use the following structure for every standalone event file:

```markdown
# <Concise English Headline>

- **Event ID**: `[YYYY-MM-XNN]`
- **Date**: `YYYY-MM-DD`
- **Category**: `C` | `P` | `Q` | `M` | `G`
- **Entities**: <Primary companies, organizations, or individuals>
- **Verification Tier**: <e.g., Primary SEC filing verified / Official release verified / Multi-source verified>

## Verified Facts & Metrics

<Objective, concise summary of what happened, exact dates, and primary-verified figures. Avoid editorial hype, speculation, or unverified projections.>

## Key Quote (Optional)

> "<Verbatim primary quote, if directly relevant and verified against the original source.>" — Speaker Name, Role

## Primary Sources

- <Source Label>: <Direct public URL>
```

### Category Codes

- **`C`** — Corporate & Capital (earnings, CapEx, funding rounds, IPOs, M&A, restructurings)
- **`P`** — Product & Model (model launches, hardware specs, API pricing, platform releases)
- **`Q`** — Primary Quotes (high-signal verbatim public statements from industry leaders or regulators)
- **`M`** — Milestones & Technical Shifts (landmark papers, benchmark shifts, major security/safety findings)
- **`G`** — Geopolitics & Policy (legislation, export controls, court rulings, agency enforcement)

---

## Source Eligibility & Editorial Standards

### Accepted Primary Sources
- Official company blogs, press releases, investor relations pages, and earnings transcripts
- Regulatory filings and notices (SEC EDGAR, HKEX, Federal Register, EU Official Journal, official government portals)
- Peer-reviewed publications, arXiv preprints, official model cards, and canonical GitHub releases/PRs
- First-hand public posts or interviews when quoting a person directly

### Rejected Sources (Do Not Submit as Sole Evidence)
- Unsourced rumors, anonymous leaks without official corroboration, or engagement-bait social threads
- Secondary translations that omit or alter original source links
- Paywalled summaries where the underlying primary figure cannot be verified

### Handling Non-English Primary Sources
If an official filing or announcement was originally published in another language (for example, HKEX filings, EU directives, or corporate disclosures in Chinese, Japanese, or Korean), write the entire event file in English and link directly to the original official document URL.

---

## Pull Request Checklist

Before opening a pull request, verify all six items:

- [ ] File is placed in `YYYY/MM/` and obeys `YYYY-MM-DD-<Entity>-<Concise-Title>.md` (ASCII only, `≤ 5` nouns in title).
- [ ] All prose, headings, and metadata are written in clear English.
- [ ] Every quantitative claim links to at least one accessible public primary URL.
- [ ] Corresponding monthly index (`YYYY/MM/README.md`) is updated if adding a new event.
- [ ] Zero `.pdf` binaries, local filesystem paths, raw HTML scrapes, scratch logs, or unapproved large binary files are included (annual PDFs are published via GitHub Releases).
- [ ] Validation passes locally (`python3 scripts/validate_chronicle.py`).
- [ ] Objective tone throughout—no promotional copy, no speculation mixed into factual records.

---

## Licensing of Contributions

By submitting a pull request to this repository, you agree that:
- All contributed Markdown records, data summaries, and documentation are licensed under [**CC BY 4.0**](LICENSE).
- All contributed automation, validation, or CI scripts are licensed under the [**MIT License**](LICENSE-CODE).
