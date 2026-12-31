# AGENTS.md

Operational guide for AI agents reading, querying, validating, or contributing to **ai-industry-timeline** (`tsaijamey/ai-industry-timeline`).

## 1. Repository Purpose & Provenance

- **Scope**: A permanently open, continuously updated, English-only, primary-sourced AI industry timeline and machine-readable JSON/Markdown dataset (launching with the complete `2026` archive of `769` verified events + a 154-page Annual Report PDF distributed via GitHub Releases, a live `2027` rolling archive, and planned `2025` → `2022` historical backfill).
- **Provenance**: All content in this repository is produced autonomously by a cluster of [frago](https://github.com/tsaijamey/frago) digital employees executing against specified task objectives.
- **Language invariant**: Every filename, heading, body paragraph, index, and metadata field in this repository must be written in clear, natural English. Do not introduce non-English prose (the only allowed exception is a brief verbatim quote from a non-English official document paired immediately with an English translation).

## 2. Directory Contract

```text
ai-industry-timeline/
├── README.md                                          # Top-level overview, sample events & quickstart
├── LICENSE                                            # CC BY 4.0 (content & reports)
├── LICENSE-CODE                                       # MIT (scripts & workflows)
├── CITATION.cff                                       # Citation metadata (Zenodo DOI ready)
├── AGENTS.md                                          # This file
├── CONTRIBUTING.md                                    # Human & agent contribution rules
├── llms.txt                                           # Concise repository index for LLM/agent retrieval
├── data/index.json                                    # Machine-readable JSON index of all verified events
├── assets/previews/                                   # High-resolution English PNG previews of annual PDFs
├── scripts/validate_chronicle.py                      # Automated validation gates & index builder
├── scripts/build_site.py                              # Static search portal builder (GitHub Pages, stdlib only)
├── scripts/site_assets/                               # Portal stylesheet and client-side search script
├── webmaster-verify/                                  # Optional .html/.txt search-engine verification files
├── .github/workflows/pages.yml                        # Builds site/ on push; deploys when repository is public
├── 2027/                                              # Active rolling archive (January 2027 onward)
│   ├── README.md                                      # Rolling annual index
│   └── 01/                                            # Monthly folder with README.md + event files
├── 2026/                                              # Complete full-year archive (769 events)
│   ├── README.md                                      # Annual index & GitHub Release PDF link
│   └── 01/ .. 12/                                     # Monthly folders with README.md + event files
└── 2025/, 2024/, 2023/, 2022/                         # Placeholder year directories pending backfill
```

- **Compiled Annual Report PDFs** (such as the 154-page, 21.5 MB 2026 Annual Report) are distributed exclusively via **GitHub Releases** — not committed into Git — to keep clones lightweight:
  - Permanent latest download URL: `https://github.com/tsaijamey/ai-industry-timeline/releases/latest/download/ai-industry-timeline-2026-annual-report.pdf`

## 3. Event File Naming Grammar (Hard Rule)

Every event lives in its own Markdown file matching:

```text
YYYY/MM/YYYY-MM-DD-<Entity>-<Concise-Title>.md
```

Constraints enforced on every path:
1. `YYYY` is a 4-digit year (`2022`–`2027+`); `MM` is a zero-padded 2-digit month (`01`–`12`).
2. `YYYY-MM-DD` is the ISO 8601 date of the event (matches the parent `YYYY/MM/` folder).
3. `<Entity>` names the primary company, institution, or individual in ASCII Title-Case with hyphens (e.g., `Tailwind-Labs`, `SK-Hynix`, `OpenAI`, `AWS`).
4. `<Concise-Title>` is an ASCII hyphen-separated English event title containing **no more than 5 nouns / content words** (e.g., `AI-Impact-75Pct-Layoffs`, `Custom-Chips-25B-Run-Rate`).
5. Filenames must be globally unique, ASCII-only (`[A-Za-z0-9-]`), with no spaces, underscores, or punctuation beyond hyphens and `.md`.

## 4. Recommended Reading & Search Strategy

Do not bulk-read an entire year folder when answering a targeted question. Follow a narrow top-down path:

1. Read `llms.txt` or `README.md` for scope, Release PDF links, and conventions.
2. Query `data/index.json` programmatically to filter by `year`, `month`, `category`, `entities`, or `event_id`.
3. Read `<YYYY>/README.md` and `<YYYY>/<MM>/README.md` to browse chronologically.
4. Or query directly with ripgrep / filename globs:
   - By event ID: `rg -l "2026-10-C17" 2026/`
   - By entity or metric: `rg -n "HBM|Freehand|CapEx" 2026/`
   - By date prefix: `ls 2026/01/2026-01-07-*.md`

## 5. Event Schema & Category Codes

Each event file uses five orthogonal category codes in its immutable Event ID `[YYYY-MM-XNN]`:

| Code | Category |
| :---: | :--- |
| `C` | Corporate & Capital (filings, funding, earnings, M&A, layoffs, CapEx) |
| `P` | Product & Model (model launches, benchmarks, pricing, APIs, hardware) |
| `Q` | Primary Quotes (notable verbatim public statements by key figures) |
| `M` | Milestones & Technical Shifts (papers, architecture inflection points, safety incidents) |
| `G` | Geopolitics & Policy (statutes, export controls, regulatory actions, enforcement) |

Required sections inside each event `.md` file:
- `# <Concise English Headline>`
- Metadata bullet list: `Event ID`, `Date`, `Category`, `Entities`, `Verification Tier` / `Verification Level`
- `## Core Facts & Metrics` (or `## Verified Facts & Metrics`: objective, primary-sourced facts and exact figures)
- `## Primary Public Sources` (or `## Primary Sources`: direct public URLs to official filings, releases, transcripts, or papers)

## 6. Hard Guardrails for Editing & Contributions

1. **Facts vs. forecasts**: Never write speculative predictions, rumors, or unverified social-media hearsay into `YYYY/MM/*.md` event files. Forward outlooks belong strictly in synthesis reports or clearly labeled outlook documents.
2. **Primary-source bar**: Every factual claim and metric must be backed by a public primary URL (SEC filing, official blog/press release, Federal Register/regulatory notice, earnings transcript, or arXiv/peer-reviewed paper).
3. **Zero private leakage**: Never commit absolute local filesystem paths, local file-URI links, raw scraped HTML caches, temporary scratch notes, session IDs, or internal orchestration logs.
4. **Repository hygiene**: Keep Git history lightweight. Never commit `.pdf` files, unapproved large binaries, or raw image dumps into Git; compiled annual report PDFs belong strictly in GitHub Releases.
5. **Licensing compliance**: All newly added or edited Markdown content must be compatible with **CC BY 4.0** (`LICENSE`); automation and validation code must be compatible with **MIT** (`LICENSE-CODE`).
