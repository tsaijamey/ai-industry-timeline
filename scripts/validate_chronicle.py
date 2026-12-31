#!/usr/bin/env python3
"""
Automated validation gates and index generator for ai-industry-timeline.

Copyright (c) 2026 ai-industry-timeline Contributors
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import datetime
import json
from pathlib import Path
import re
import sys
from typing import Iterable
from urllib.parse import unquote

REPO_SLUG = "tsaijamey/ai-industry-timeline"
REPO_URL = f"https://github.com/{REPO_SLUG}"

RELEASE_ANNUAL_REPORTS: tuple[dict[str, object], ...] = (
    {
        "year": "2026",
        "release_tag": "v2026.1",
        "filename": "ai-industry-timeline-2026-annual-report.pdf",
        "distribution": "github-release",
        "download_url": (
            "https://github.com/tsaijamey/ai-industry-timeline/"
            "releases/latest/download/ai-industry-timeline-2026-annual-report.pdf"
        ),
        "release_url": (
            "https://github.com/tsaijamey/ai-industry-timeline/"
            "releases/tag/v2026.1"
        ),
        "pages": 154,
        "bookmarks": 160,
        "size_bytes": 22524671,
        "sha256": "1878abb3e0f32e8e0506a7fc61b3286e4416afc4e530870217f264bac5179ad0",
        "license": "CC-BY-4.0",
    },
)

YEAR_DIRS: tuple[str, ...] = ("2022", "2023", "2024", "2025", "2026", "2027")

MONTH_NAMES: dict[str, str] = {
    "01": "January",
    "02": "February",
    "03": "March",
    "04": "April",
    "05": "May",
    "06": "June",
    "07": "July",
    "08": "August",
    "09": "September",
    "10": "October",
    "11": "November",
    "12": "December",
}

CATEGORY_LABELS: dict[str, str] = {
    "C": "Corporate & Capital",
    "P": "Products & Models",
    "Q": "Notable Voices & Quotes",
    "M": "Milestones & Incidents",
    "G": "Policy & Geopolitics",
}

EVENT_PATH_RE = re.compile(
    r"^(202[2-7])/(0[1-9]|1[0-2])/(\1-\2-(?:00|0[1-9]|[12]\d|3[01]))-([A-Za-z0-9]+(?:-[A-Za-z0-9]+)+)\.md$"
)

FUNCTION_WORDS: frozenset[str] = frozenset(
    {
        "a",
        "an",
        "the",
        "of",
        "in",
        "on",
        "at",
        "to",
        "for",
        "with",
        "by",
        "from",
        "and",
        "or",
        "nor",
        "but",
        "as",
        "into",
        "onto",
        "over",
        "under",
        "amid",
        "after",
        "before",
        "via",
        "vs",
        "its",
        "their",
        "his",
        "her",
        "is",
        "are",
        "was",
        "were",
    }
)

ABBREV_EXPANSIONS: dict[str, tuple[str, ...]] = {
    "u.s.": ("us", "usa"),
    "united states": ("us", "usa", "federal"),
    "european union": ("eu",),
    "european": ("eu",),
    "united kingdom": ("uk",),
    "united nations": ("un",),
    "department": ("dept",),
    "government": ("gov",),
    "prime minister": ("pm",),
    "defense": ("pentagon", "dod"),
    "war": ("pentagon", "dod"),
    "visual studio": ("vs",),
    "meta superintelligence labs": ("msl",),
    "z.ai": ("zai",),
    "s&p": ("sp",),
    "character.ai": ("characterai",),
    "hugging face": ("huggingface",),
    "california": ("ca",),
    "state assembly": ("legislature",),
    "national bureau of statistics": ("nbs",),
    "bureau of labor statistics": ("bls",),
    "bureau of industry and security": ("bis",),
    "microsoft research": ("msr",),
    "beijing": ("china",),
    "chinese": ("china",),
    "england": ("uk",),
    "britain": ("uk",),
    "alphabet": ("google", "alphabet"),
    "amazon": ("aws", "amazon"),
    "zhipu": ("zhipu", "zai"),
    "huawei": ("huawei", "ascend"),
    "department of justice": ("doj",),
}

MAX_TITLE_CORE_WORDS = 5
MAX_TITLE_TOTAL_TOKENS = 7

CJK_RE = re.compile(r"[\u4e00-\u9fff]")

PRIVACY_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("/Users/", re.compile(r"(?<![A-Za-z0-9._/-])/Users/")),
    ("/home/", re.compile(r"(?<![A-Za-z0-9._/-])/home/[A-Za-z0-9._-]+/")),
    (r"C:\Users\\", re.compile(r"C:\\Users\\", re.IGNORECASE)),
    ("file://", re.compile(r"file://", re.IGNORECASE)),
    ("~/.frago/", re.compile(r"~/\.frago/")),
    (".frago/data", re.compile(r"\.frago/data")),
    ("raw/2026-", re.compile(r"raw/2026-")),
    ("bing_discovery", re.compile(r"bing_discovery", re.IGNORECASE)),
    ("local-baseline-digest", re.compile(r"local-baseline-digest", re.IGNORECASE)),
    ("wechat-writing/", re.compile(r"wechat-writing/", re.IGNORECASE)),
    ("frago-promotion/", re.compile(r"frago-promotion/", re.IGNORECASE)),
)

# Strictly block internal scheduling, agent roles, tier codenames, and internal jargon
# without false-positiving on public product names such as Google's "Gemini Helium".
JARGON_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("deep-researcher", re.compile(r"\bdeep-researcher\b", re.IGNORECASE)),
    ("frago-coo", re.compile(r"\bfrago-coo\b", re.IGNORECASE)),
    (
        "gemini-helium-tier",
        re.compile(r"\bgemini-helium-(?:low|medium|high|xhigh)\b", re.IGNORECASE),
    ),
    ("helium-tier", re.compile(r"\bhelium-(?:high|xhigh)\b", re.IGNORECASE)),
    ("Neon XHigh", re.compile(r"\bNeon[\s_-]+XHigh\b", re.IGNORECASE)),
    (
        "gemini-neon-tier",
        re.compile(r"\bgemini-neon-(?:low|medium|high|xhigh)\b", re.IGNORECASE),
    ),
    ("hydrogen-tier", re.compile(r"\bhydrogen-(?:high|xhigh)\b", re.IGNORECASE)),
    ("internal-cjk-term-1", re.compile("\u540c\u5c97\u5206\u8eab")),
    ("internal-cjk-term-2", re.compile("\u5e95\u8d26")),
    ("internal-cjk-term-3", re.compile("\u786c\u8d26")),
    ("internal-cjk-term-4", re.compile("\u5408\u9f99")),
    ("internal-cjk-term-5", re.compile("\u9501\u7248")),
)

PUBLIC_URL_RE = re.compile(
    r"https?://([A-Za-z0-9.-]+)(?::\d+)?(?:/[^\s\)\]>\"'`]*)?"
)
LOCAL_HOSTS: frozenset[str] = frozenset({"localhost", "127.0.0.1", "0.0.0.0"})

SOURCE_RESTRICTED_RE = re.compile(
    r"\b(?:source[- ]restricted|primary source restricted|source access restricted|"
    r"restricted primary source|public link unavailable|paywalled primary source|"
    r"unavailable publicly)\b",
    re.IGNORECASE,
)

SOURCES_SECTION_RE = re.compile(
    r"^##\s+Primary(?:\s+Public)?\s+Sources\s*\n(.*?)(?=^##\s+|\Z)",
    re.MULTILINE | re.DOTALL,
)
PLACEHOLDER_SOURCE_RE = re.compile(
    r"^(?:none|n/a|tbd|todo|pending|unknown|no\s+(?:source|public\s+link|url)s?(?:\s+here)?)\.?$",
    re.IGNORECASE,
)

H1_RE = re.compile(r"^#\s+(.+?)\s*$", re.MULTILINE)
EVENT_ID_RE = re.compile(
    r"^\s*(?:-\s*)?\*\*Event ID\*\*:\s*`?\[?(\d{4}-\d{2}-[A-Za-z0-9]+)\]?`?",
    re.MULTILINE,
)
DATE_FIELD_RE = re.compile(
    r"^\s*(?:-\s*)?\*\*Date\*\*:\s*`?(.+?)`?\s*$",
    re.MULTILINE,
)
CATEGORY_RE = re.compile(
    r"^\s*(?:-\s*)?\*\*Category\*\*:\s*`?(?:([CPQMG])(?:\b|\s|\()|[^`\n]*\(([CPQMG])\))",
    re.MULTILINE,
)
ENTITIES_RE = re.compile(
    r"^\s*(?:-\s*)?\*\*Entit(?:y|ies)\*\*:\s*(.+?)\s*$",
    re.MULTILINE,
)
REGION_RE = re.compile(
    r"^\s*(?:-\s*)?\*\*Region\s*/\s*Scope\*\*:\s*(.+?)\s*$",
    re.MULTILINE,
)
VERIFICATION_RE = re.compile(
    r"^\s*(?:-\s*)?\*\*Verification\s+(?:Level|Tier)\*\*:\s*(.+?)\s*$",
    re.MULTILINE,
)

FENCED_CODE_RE = re.compile(r"^```.*?^```[ \t]*$", re.MULTILINE | re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\)")
HTML_LINK_RE = re.compile(r"""(?:href|src)\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
EXTERNAL_SCHEME_RE = re.compile(r"^(?:https?:|mailto:|tel:|data:)", re.IGNORECASE)


@dataclass(frozen=True)
class EventRecord:
    year: str
    month: str
    date: str
    date_display: str
    event_id: str
    category: str
    entities: str
    region_scope: str
    verification_level: str
    headline: str
    rel_path: str
    sources: tuple[str, ...]


def strip_blockquotes(text: str) -> str:
    """Return text excluding Markdown blockquote lines starting with '>'."""
    return "\n".join(
        line for line in text.splitlines() if not line.lstrip().startswith(">")
    )


def build_entity_token_set(ent_raw: str) -> set[str]:
    """Build normalized token set from the Entity / Entities metadata line."""
    low = ent_raw.lower()
    collapsed_dots = re.sub(r"\.(?=[a-z])", "", low)
    collapsed_amp = low.replace("&", "")
    tokens = (
        set(re.findall(r"[a-z0-9]+", low))
        | set(re.findall(r"[a-z0-9]+", collapsed_dots))
        | set(re.findall(r"[a-z0-9]+", collapsed_amp))
    )
    words_in_order = re.findall(r"[a-z0-9]+", low)
    for idx in range(len(words_in_order) - 1):
        tokens.add(words_in_order[idx] + words_in_order[idx + 1])

    for key, expansions in ABBREV_EXPANSIONS.items():
        if key in low:
            tokens.update(expansions)

    for phrase in re.findall(r"(?:[A-Z][a-zA-Z0-9]*\s+){1,5}[A-Z][a-zA-Z0-9]*", ent_raw):
        words = phrase.split()
        if 2 <= len(words) <= 5:
            tokens.add("".join(w[0].lower() for w in words))

    return tokens


def is_multi_or_collective_entity(ent_raw: str) -> bool:
    """Detect whether Entity metadata names multiple parties or an institutional collective."""
    if not ent_raw:
        return False
    if any(sep in ent_raw for sep in (",", ";", "/", "(", "&")):
        return True
    if re.search(
        r"\b(?:and|multiple|global|companies|employees|research|teams|government|"
        r"ministry|court|senate|congress|commission|council|office|bureau|community)\b",
        ent_raw,
        re.IGNORECASE,
    ):
        return True
    return len(re.findall(r"[A-Za-z0-9]+", ent_raw)) >= 2


def count_core_title_words(title_tokens: list[str]) -> int:
    """Count core nouns/content words in title tokens, collapsing split decimals like 1-5B."""
    collapsed: list[str] = []
    idx = 0
    while idx < len(title_tokens):
        tok = title_tokens[idx]
        if (
            idx + 1 < len(title_tokens)
            and tok.isdigit()
            and re.match(r"^\d+(?:[BMKT]|Pct)?$", title_tokens[idx + 1], re.IGNORECASE)
        ):
            collapsed.append(f"{tok}.{title_tokens[idx + 1]}")
            idx += 2
            continue
        collapsed.append(tok)
        idx += 1
    return sum(1 for t in collapsed if t.lower() not in FUNCTION_WORDS)


def split_entity_and_title_tokens(slug: str, content: str) -> tuple[list[str], list[str]]:
    """Split <Entity>-<Title> slug into entity tokens and concise title tokens."""
    slug_tokens = slug.split("-")
    match = ENTITIES_RE.search(content)
    ent_raw = match.group(1).strip() if match else ""
    ent_tokens = build_entity_token_set(ent_raw) if ent_raw else set()

    matched = 0
    for tok in slug_tokens[:-1]:
        if matched < 4 and tok.lower() in ent_tokens:
            matched += 1
        else:
            break

    if matched == 0:
        matched = 1

    title_tokens = slug_tokens[matched:]
    if (
        count_core_title_words(title_tokens) > MAX_TITLE_CORE_WORDS
        and is_multi_or_collective_entity(ent_raw)
    ):
        max_anchor = min(3, len(slug_tokens) - 1)
        if matched < max_anchor:
            matched = max_anchor
            title_tokens = slug_tokens[matched:]

    return slug_tokens[:matched], title_tokens


def extract_public_urls(content: str) -> list[str]:
    """Return deduplicated public http/https URLs referenced in content."""
    urls: list[str] = []
    seen: set[str] = set()
    for match in PUBLIC_URL_RE.finditer(content):
        host = match.group(1).lower()
        if host in LOCAL_HOSTS or host.startswith("127."):
            continue
        url = match.group(0).rstrip(".,;:")
        if url not in seen:
            seen.add(url)
            urls.append(url)
    return urls


def has_verifiable_archival_sources(content: str) -> bool:
    """Return True if Primary Public Sources section contains substantive archival citations."""
    match = SOURCES_SECTION_RE.search(content)
    if not match:
        return False
    section_body = match.group(1)
    for raw_line in section_body.splitlines():
        line = raw_line.strip()
        if not line.startswith("-"):
            continue
        citation = line.lstrip("-").strip().strip("`*_")
        if len(citation) < 20:
            continue
        if PLACEHOLDER_SOURCE_RE.match(citation):
            continue
        return True
    return False


def validate_month_only_date(year: str, month: str, content: str) -> bool:
    """Verify YYYY-MM-00 event explicitly documents month-level date precision."""
    match = DATE_FIELD_RE.search(content)
    if not match:
        return False
    date_val = match.group(1).strip()
    ym = f"{year}-{month}"
    if ym not in date_val:
        return False
    if re.match(rf"^{re.escape(ym)}-(?:0[1-9]|[12]\d|3[01])\b", date_val):
        return False
    return bool(
        re.search(
            r"unspecified|preparatory|early|late|month[- ]only|exact\s+day|\(",
            date_val,
            re.IGNORECASE,
        )
        or date_val == ym
    )


def check_hygiene(rel_posix: str, content: str) -> list[str]:
    """Run privacy, jargon, and English-only body checks on a text file."""
    errors: list[str] = []

    for label, pattern in PRIVACY_PATTERNS:
        if pattern.search(content):
            errors.append(
                f"{rel_posix}: [Gate 3] Local privacy path leak detected ({label})"
            )

    for _, pattern in JARGON_PATTERNS:
        m = pattern.search(content)
        if m:
            errors.append(
                f"{rel_posix}: [Gate 4] Internal jargon detected ({m.group(0)})"
            )

    non_quoted = strip_blockquotes(content)
    if CJK_RE.search(rel_posix):
        errors.append(f"{rel_posix}: [Gate 5] Non-ASCII Chinese character in file path")
    elif CJK_RE.search(non_quoted):
        errors.append(
            f"{rel_posix}: [Gate 5] Chinese characters detected in non-quoted body"
        )

    return errors


def discover_event_files(root: Path) -> list[Path]:
    """Discover all event markdown files under 2022/-2027/, excluding README.md."""
    event_files: list[Path] = []
    for year in YEAR_DIRS:
        year_dir = root / year
        if not year_dir.is_dir():
            continue
        for md_path in sorted(year_dir.rglob("*.md")):
            if md_path.name == "README.md":
                continue
            event_files.append(md_path)
    return event_files


def discover_doc_files(root: Path) -> list[Path]:
    """Discover repository documentation and workflow YAML files for hygiene checks."""
    doc_files: list[Path] = []
    for top_name in ("README.md", "AGENTS.md", "CONTRIBUTING.md", "CITATION.cff", "llms.txt"):
        candidate = root / top_name
        if candidate.is_file():
            doc_files.append(candidate)

    for year in YEAR_DIRS:
        year_dir = root / year
        if not year_dir.is_dir():
            continue
        for readme in sorted(year_dir.rglob("README.md")):
            doc_files.append(readme)

    gh_dir = root / ".github"
    if gh_dir.is_dir():
        for pattern in ("*.yml", "*.yaml", "*.md"):
            doc_files.extend(sorted(gh_dir.rglob(pattern)))

    return doc_files


def strip_markdown_code(text: str) -> str:
    """Remove fenced code blocks and inline code spans before scanning links."""
    no_fences = FENCED_CODE_RE.sub("", text)
    return INLINE_CODE_RE.sub("", no_fences)


def check_relative_links(root: Path, file_path: Path, content: str) -> list[str]:
    """Verify all internal relative Markdown/HTML links resolve to existing files in root."""
    errors: list[str] = []
    rel_posix = file_path.relative_to(root).as_posix()
    cleaned = strip_markdown_code(content)
    targets: list[str] = []
    for match in MD_LINK_RE.finditer(cleaned):
        targets.append(match.group(1).strip("<>"))
    for match in HTML_LINK_RE.finditer(cleaned):
        targets.append(match.group(1).strip())

    for raw_target in targets:
        if not raw_target or raw_target.startswith("#"):
            continue
        if EXTERNAL_SCHEME_RE.match(raw_target):
            continue
        path_only = raw_target.split("#", 1)[0].split("?", 1)[0].strip()
        if not path_only:
            continue
        decoded = unquote(path_only)
        resolved = (
            (root / decoded.lstrip("/")).resolve()
            if decoded.startswith("/")
            else (file_path.parent / decoded).resolve()
        )
        try:
            resolved.relative_to(root)
        except ValueError:
            errors.append(
                f"{rel_posix}: [Gate 8] Relative link escapes repository root: {raw_target}"
            )
            continue
        if not resolved.exists():
            errors.append(
                f"{rel_posix}: [Gate 8] Broken internal relative link: {raw_target}"
            )
    return errors


def check_no_workspace_pdfs(root: Path) -> list[str]:
    """Ensure no binary PDF files are tracked or left in the Git working tree."""
    errors: list[str] = []
    for pdf_path in sorted(root.rglob("*.pdf")):
        if ".git" in pdf_path.parts:
            continue
        rel_posix = pdf_path.relative_to(root).as_posix()
        errors.append(
            f"{rel_posix}: [Gate 7] PDF binary found in Git workspace; publish annual report PDFs via GitHub Releases instead"
        )
    return errors


def check_index_completeness(
    root: Path, records: list[EventRecord], check_index_sync: bool = True
) -> list[str]:
    """Verify monthly/annual README indexes cover all events and data/index.json is in sync."""
    errors: list[str] = []
    by_year_month: dict[tuple[str, str], list[EventRecord]] = {}
    years_with_events: set[str] = set()
    for rec in records:
        by_year_month.setdefault((rec.year, rec.month), []).append(rec)
        years_with_events.add(rec.year)

    for year in sorted(years_with_events):
        year_readme = root / year / "README.md"
        if not year_readme.is_file():
            errors.append(f"{year}/README.md: [Gate 8] Missing annual index README")
            continue
        year_text = year_readme.read_text(encoding="utf-8")
        for y, m in sorted(by_year_month):
            if y != year:
                continue
            if f"{m}/README.md" not in year_text:
                errors.append(
                    f"{year}/README.md: [Gate 8] Annual index missing link to {year}/{m}/README.md"
                )

    for (year, month), month_records in sorted(by_year_month.items()):
        month_readme = root / year / month / "README.md"
        if not month_readme.is_file():
            errors.append(
                f"{year}/{month}/README.md: [Gate 8] Missing monthly index README"
            )
            continue
        month_text = month_readme.read_text(encoding="utf-8")
        for rec in month_records:
            filename = Path(rec.rel_path).name
            if filename not in month_text:
                errors.append(
                    f"{year}/{month}/README.md: [Gate 8] Monthly index missing event file '{filename}'"
                )

    if check_index_sync:
        llms_path = root / "llms.txt"
        if not llms_path.is_file():
            errors.append("llms.txt: [Gate 8] Missing llms.txt at repository root")
        index_json_path = root / "data" / "index.json"
        if not index_json_path.is_file():
            errors.append("data/index.json: [Gate 8] Missing structured JSON index")
        else:
            try:
                payload = json.loads(index_json_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                errors.append(f"data/index.json: [Gate 8] Invalid JSON ({exc})")
            else:
                if payload.get("repository") != REPO_SLUG:
                    errors.append(
                        f"data/index.json: [Gate 8] repository field '{payload.get('repository')}' != '{REPO_SLUG}'"
                    )
                if payload.get("total_events") != len(records):
                    errors.append(
                        f"data/index.json: [Gate 8] total_events ({payload.get('total_events')}) != discovered events ({len(records)})"
                    )
                indexed_paths = {
                    ev.get("path") for ev in payload.get("events", []) if isinstance(ev, dict)
                }
                actual_paths = {rec.rel_path for rec in records}
                if indexed_paths != actual_paths:
                    missing = sorted(actual_paths - indexed_paths)[:5]
                    extra = sorted(indexed_paths - actual_paths)[:5]
                    errors.append(
                        f"data/index.json: [Gate 8] Event path set out of sync (missing={missing}, extra={extra})"
                    )
                expected_urls = [str(r["download_url"]) for r in RELEASE_ANNUAL_REPORTS]
                actual_urls = [
                    str(r.get("download_url", ""))
                    for r in payload.get("annual_reports", [])
                    if isinstance(r, dict)
                ]
                if actual_urls != expected_urls:
                    errors.append(
                        f"data/index.json: [Gate 8] annual_reports download URLs out of sync ({actual_urls} != {expected_urls})"
                    )

    return errors


def validate_repository(
    root: Path, check_index_sync: bool = True
) -> tuple[list[EventRecord], list[str]]:
    """Validate all event files and repository docs; return records and errors."""
    errors: list[str] = []
    records: list[EventRecord] = []
    seen_filenames: dict[str, list[str]] = {}

    # Gate 7: Keep Git workspace free of binary PDFs (distributed via GitHub Releases)
    errors.extend(check_no_workspace_pdfs(root))

    for doc_path in discover_doc_files(root):
        rel_posix = doc_path.relative_to(root).as_posix()
        if not check_index_sync and rel_posix == "llms.txt":
            continue
        content = doc_path.read_text(encoding="utf-8")
        errors.extend(check_hygiene(rel_posix, content))
        if doc_path.suffix.lower() == ".md" or doc_path.name == "llms.txt":
            errors.extend(check_relative_links(root, doc_path, content))

    event_files = discover_event_files(root)
    for event_path in event_files:
        rel_posix = event_path.relative_to(root).as_posix()
        seen_filenames.setdefault(event_path.name.lower(), []).append(rel_posix)

    for lower_name, paths in sorted(seen_filenames.items()):
        if len(paths) > 1:
            joined = ", ".join(paths)
            errors.append(
                f"{paths[0]}: [Gate 2] Duplicate event filename '{lower_name}' across: {joined}"
            )

    for event_path in event_files:
        rel_posix = event_path.relative_to(root).as_posix()
        content = event_path.read_text(encoding="utf-8")
        file_errors: list[str] = []

        # Gate 1: Path, ISO date (or justified YYYY-MM-00 month-only date), ASCII slug, <= 5 core words
        path_match = EVENT_PATH_RE.match(rel_posix)
        if not path_match:
            file_errors.append(
                f"{rel_posix}: [Gate 1] Path must match YYYY/MM/YYYY-MM-DD-<Entity>-<Title>.md (ASCII alphanumeric + hyphens)"
            )
            year = month = date_str = ""
            title_tokens: list[str] = []
        else:
            year, month, date_str, slug = path_match.groups()
            if date_str.endswith("-00"):
                if not validate_month_only_date(year, month, content):
                    file_errors.append(
                        f"{rel_posix}: [Gate 1] Month-only date '{date_str}' requires explicit month-level precision in **Date** metadata"
                    )
            else:
                try:
                    datetime.date.fromisoformat(date_str)
                except ValueError:
                    file_errors.append(
                        f"{rel_posix}: [Gate 1] Invalid calendar date '{date_str}'"
                    )

            _, title_tokens = split_entity_and_title_tokens(slug, content)
            core_count = count_core_title_words(title_tokens)
            if core_count == 0:
                file_errors.append(
                    f"{rel_posix}: [Gate 1] Event title segment after <Entity> contains no core words"
                )
            elif (
                core_count > MAX_TITLE_CORE_WORDS
                or len(title_tokens) > MAX_TITLE_TOTAL_TOKENS
            ):
                file_errors.append(
                    f"{rel_posix}: [Gate 1] Event title exceeds {MAX_TITLE_CORE_WORDS} core nouns/content words "
                    f"(found {core_count} core / {len(title_tokens)} total: {'-'.join(title_tokens)})"
                )

        # Gates 3, 4, 5: Privacy, internal jargon, English-only body
        file_errors.extend(check_hygiene(rel_posix, content))

        # Gate 6: Public http(s) URL, explicit source-restriction notice, or verifiable archival citation
        public_urls = extract_public_urls(content)
        if (
            not public_urls
            and not SOURCE_RESTRICTED_RE.search(content)
            and not has_verifiable_archival_sources(content)
        ):
            file_errors.append(
                f"{rel_posix}: [Gate 6] Missing public http(s) reference URL, verifiable archival citation under Primary Public Sources, or explicit source-restriction notice"
            )

        # Gate 8: Internal relative links inside event records
        file_errors.extend(check_relative_links(root, event_path, content))

        errors.extend(file_errors)

        if not file_errors and path_match:
            h1_match = H1_RE.search(content)
            headline = h1_match.group(1).strip() if h1_match else " ".join(title_tokens)
            event_id_match = EVENT_ID_RE.search(content)
            event_id = event_id_match.group(1) if event_id_match else ""
            date_field_match = DATE_FIELD_RE.search(content)
            date_display = (
                date_field_match.group(1).strip() if date_field_match else date_str
            )
            cat_match = CATEGORY_RE.search(content)
            category = (cat_match.group(1) or cat_match.group(2)) if cat_match else ""
            ent_match = ENTITIES_RE.search(content)
            entities = ent_match.group(1).strip() if ent_match else ""
            region_match = REGION_RE.search(content)
            region_scope = region_match.group(1).strip() if region_match else ""
            ver_match = VERIFICATION_RE.search(content)
            verification_level = ver_match.group(1).strip() if ver_match else ""

            records.append(
                EventRecord(
                    year=year,
                    month=month,
                    date=date_str,
                    date_display=date_display,
                    event_id=event_id,
                    category=category,
                    entities=entities,
                    region_scope=region_scope,
                    verification_level=verification_level,
                    headline=headline,
                    rel_path=rel_posix,
                    sources=tuple(public_urls),
                )
            )

    errors.extend(
        check_index_completeness(root, records, check_index_sync=check_index_sync)
    )

    return records, errors


def is_curated_readme(path: Path) -> bool:
    """Return True if an existing year/month README contains rich editorial sections."""
    if not path.is_file():
        return False
    text = path.read_text(encoding="utf-8")
    return (
        "## Monthly Overview" in text
        or "## Annual Category Distribution" in text
    )


def render_month_readme(year: str, month: str, events: list[EventRecord]) -> str:
    """Render YYYY/MM/README.md with category counts and complete event index."""
    month_name = MONTH_NAMES.get(month, month)
    cat_counts = {c: 0 for c in CATEGORY_LABELS}
    for ev in events:
        if ev.category in cat_counts:
            cat_counts[ev.category] += 1

    lines = [
        f"# AI Industry Timeline — {month_name} {year} ({year}-{month})",
        "",
        f"[<- Back to {year} Annual Index](../README.md)",
        "",
        "## Event Breakdown",
        "",
        "| Category | Code | Count |",
        "| :--- | :---: | ---: |",
    ]
    for code, label in CATEGORY_LABELS.items():
        lines.append(f"| {label} | `{code}` | {cat_counts[code]} |")
    lines.extend(
        [
            f"| **Total** | — | **{len(events)}** |",
            "",
            "## Complete Event Index",
            "",
            "| Event ID | Date | Category | Entity | Event |",
            "| :--- | :--- | :---: | :--- | :--- |",
        ]
    )
    for ev in sorted(events, key=lambda item: (item.date, item.event_id, item.rel_path)):
        filename = Path(ev.rel_path).name
        ev_id = f"`{ev.event_id}`" if ev.event_id else "—"
        cat = f"`{ev.category}`" if ev.category else "—"
        entities = ev.entities or "—"
        lines.append(
            f"| {ev_id} | `{ev.date}` | {cat} | {entities} | [{ev.headline}](./{filename}) |"
        )
    lines.append("")
    return "\n".join(lines)


def render_2026_readme(root: Path, events_2026: list[EventRecord]) -> str:
    """Render 2026/README.md with annual category and monthly distribution tables."""
    by_month: dict[str, list[EventRecord]] = {m: [] for m in MONTH_NAMES}
    cat_totals = {c: 0 for c in CATEGORY_LABELS}
    for ev in events_2026:
        by_month.setdefault(ev.month, []).append(ev)
        if ev.category in cat_totals:
            cat_totals[ev.category] += 1

    reports_2026 = [r for r in discover_annual_reports(root) if r["year"] == "2026"]
    if reports_2026:
        rep = reports_2026[0]
        pdf_line = (
            f"- **Annual Report PDF (GitHub Releases)**: "
            f"[{rep['filename']}]({rep['download_url']})"
        )
    else:
        pdf_line = "- **Annual Report PDF**: Hosted via GitHub Releases"

    lines = [
        "# AI Industry Timeline — 2026 Annual Archive",
        "",
        f"The 2026 archive contains **{len(events_2026)} primary-source-verified AI industry events** organized chronologically across all 12 months (`2026/01` through `2026/12`).",
        "",
        "## 2026 Annual Review PDF Publication",
        "",
        pdf_line,
        "",
        "## Annual Category Distribution",
        "",
        "| Category | Code | Event Count |",
        "| :--- | :---: | ---: |",
    ]
    for code, label in CATEGORY_LABELS.items():
        lines.append(f"| {label} | `{code}` | {cat_totals[code]} |")
    lines.extend(
        [
            f"| **Total** | — | **{len(events_2026)}** |",
            "",
            "## Monthly Archives",
            "",
            "| Month | Directory | Events | C | P | Q | M | G |",
            "| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    for month, month_name in MONTH_NAMES.items():
        m_events = by_month[month]
        counts = {c: sum(1 for e in m_events if e.category == c) for c in CATEGORY_LABELS}
        month_readme = root / "2026" / month / "README.md"
        entry = (
            f"[`2026/{month}/`](./{month}/README.md)"
            if (m_events or month_readme.is_file())
            else "*Pending*"
        )
        lines.append(
            f"| {month_name} 2026 | {entry} | **{len(m_events)}** | "
            f"{counts['C']} | {counts['P']} | {counts['Q']} | {counts['M']} | {counts['G']} |"
        )
    lines.append("")
    return "\n".join(lines)


def discover_annual_reports(root: Path) -> list[dict[str, object]]:
    """Return compiled annual report PDFs distributed via GitHub Releases."""
    _ = root
    return [dict(rep) for rep in RELEASE_ANNUAL_REPORTS]


def build_index_json(root: Path, records: list[EventRecord]) -> str:
    """Serialize repository event index and annual report PDFs to deterministic JSON."""
    sorted_records = sorted(
        records, key=lambda item: (item.date, item.event_id, item.rel_path)
    )
    annual_reports = discover_annual_reports(root)
    years_summary: dict[str, dict[str, object]] = {}
    categories_summary = {c: 0 for c in CATEGORY_LABELS}
    for r in sorted_records:
        if r.category in categories_summary:
            categories_summary[r.category] += 1

    for year in YEAR_DIRS:
        year_events = [r for r in sorted_records if r.year == year]
        months_summary: dict[str, int] = {}
        year_cats = {c: 0 for c in CATEGORY_LABELS}
        for r in year_events:
            months_summary[r.month] = months_summary.get(r.month, 0) + 1
            if r.category in year_cats:
                year_cats[r.category] += 1
        year_pdfs = [
            str(rep["download_url"]) for rep in annual_reports if rep["year"] == year
        ]
        years_summary[year] = {
            "event_count": len(year_events),
            "annual_report_pdfs": year_pdfs,
            "categories": year_cats,
            "months": dict(sorted(months_summary.items())),
        }

    payload = {
        "schema_version": "1.0",
        "repository": REPO_SLUG,
        "repository_url": REPO_URL,
        "license": "CC-BY-4.0",
        "total_events": len(sorted_records),
        "annual_reports": annual_reports,
        "categories": categories_summary,
        "years": years_summary,
        "events": [
            {
                "event_id": r.event_id,
                "date": r.date,
                "date_display": r.date_display,
                "year": r.year,
                "month": r.month,
                "category": r.category,
                "entities": r.entities,
                "region_scope": r.region_scope,
                "verification_level": r.verification_level,
                "headline": r.headline,
                "path": r.rel_path,
                "sources": list(r.sources),
            }
            for r in sorted_records
        ],
    }
    return json.dumps(payload, indent=2, ensure_ascii=True) + "\n"


def build_llms_txt(root: Path, records: list[EventRecord]) -> str:
    """Render llms.txt at repository root."""
    events_2026 = [r for r in records if r.year == "2026"]
    months_2026 = sorted({r.month for r in events_2026})
    events_2027 = [r for r in records if r.year == "2027"]
    months_2027 = sorted({r.month for r in events_2027})
    annual_reports = discover_annual_reports(root)

    lines = [
        "# AI Industry Timeline",
        "",
        "> Primary-sourced AI industry timeline, JSON/Markdown dataset & 154-page 2026 Annual Report PDF. Continuously updated by a frago agent cluster.",
        "",
        f"Canonical repository: {REPO_URL}",
        "",
        "All timeline records are written in English under `YYYY/MM/YYYY-MM-DD-<Entity>-<Concise-Title>.md` and licensed under CC BY 4.0.",
        "",
        "## Core Files",
        "",
        "- [Repository Overview](README.md): Mission, 2026 sample events, quickstart, and license summary",
        "- [Agent Guide](AGENTS.md): Machine-readable contract, search workflows, and category schema",
        "- [Contribution Guide](CONTRIBUTING.md): Submission, fact-correction, and historical backfill rules",
        "- [Structured Event Index](data/index.json): Machine-readable JSON index of all verified events and Release PDFs",
        "- [Static Portal Builder](scripts/build_site.py): Builds the GitHub Pages static search portal (sitemap.xml, robots.txt, Schema.org Dataset JSON-LD); `.github/workflows/pages.yml` auto-deploys once the repository is public",
        "- [Citation Metadata](CITATION.cff): CFF 1.2.0 citation metadata",
        "- [Content License](LICENSE): Creative Commons Attribution 4.0 International (CC BY 4.0)",
        "- [Code License](LICENSE-CODE): MIT License for validation scripts and workflows",
        "",
    ]
    if annual_reports:
        lines.extend(["## Annual Reports (PDF via GitHub Releases)", ""])
        for rep in annual_reports:
            size_mb = int(rep["size_bytes"]) / (1024 * 1024)
            pages = rep.get("pages", "")
            pages_note = f"{pages}-page, " if pages else ""
            lines.append(
                f"- [{rep['year']} Annual Report PDF]({rep['download_url']}): Compiled English annual synthesis PDF ({pages_note}{size_mb:.1f} MB, CC BY 4.0, GitHub Release `{rep['release_tag']}`)"
            )
        lines.append("")

    lines.extend(
        [
            "## Annual Archives",
            "",
        ]
    )
    if (root / "2027" / "README.md").is_file():
        if events_2027:
            lines.append(
                f"- [2027 Archive](2027/README.md): {len(events_2027)} verified primary-sourced events (January-December 2027)"
            )
            for month in months_2027:
                count = sum(1 for r in events_2027 if r.month == month)
                lines.append(
                    f"  - [{MONTH_NAMES.get(month, month)} 2027](2027/{month}/README.md): {count} events"
                )
        else:
            lines.append(
                "- [2027 Archive](2027/README.md): Active rolling archive — 0 verified events so far (January 2027 onward)"
            )
    lines.append(
        f"- [2026 Archive](2026/README.md): {len(events_2026)} verified primary-sourced events (January-December 2026)"
    )
    for month in months_2026:
        count = sum(1 for r in events_2026 if r.month == month)
        lines.append(
            f"  - [{MONTH_NAMES.get(month, month)} 2026](2026/{month}/README.md): {count} events"
        )
    for year in ("2025", "2024", "2023", "2022"):
        if (root / year / "README.md").is_file():
            lines.append(f"- [{year} Archive]({year}/README.md): Planned / To Be Backfilled")

    lines.append("")
    return "\n".join(lines)


def build_indexes(
    root: Path, records: list[EventRecord], overwrite_readmes: bool = False
) -> tuple[list[Path], list[Path]]:
    """
    Generate data/index.json and llms.txt; preserve curated 2026 READMEs unless
    missing or --overwrite-readmes is specified.
    """
    written: list[Path] = []
    preserved: list[Path] = []
    events_2026 = [r for r in records if r.year == "2026"]

    by_month: dict[str, list[EventRecord]] = {}
    for ev in events_2026:
        by_month.setdefault(ev.month, []).append(ev)

    for month, month_events in sorted(by_month.items()):
        month_dir = root / "2026" / month
        month_dir.mkdir(parents=True, exist_ok=True)
        month_readme = month_dir / "README.md"
        if not overwrite_readmes and is_curated_readme(month_readme):
            preserved.append(month_readme)
        else:
            month_readme.write_text(
                render_month_readme("2026", month, month_events), encoding="utf-8"
            )
            written.append(month_readme)

    year_2026_dir = root / "2026"
    year_2026_dir.mkdir(parents=True, exist_ok=True)
    year_2026_readme = year_2026_dir / "README.md"
    if not overwrite_readmes and is_curated_readme(year_2026_readme):
        preserved.append(year_2026_readme)
    else:
        year_2026_readme.write_text(
            render_2026_readme(root, events_2026), encoding="utf-8"
        )
        written.append(year_2026_readme)

    data_dir = root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    index_json_path = data_dir / "index.json"
    index_json_path.write_text(build_index_json(root, records), encoding="utf-8")
    written.append(index_json_path)

    llms_path = root / "llms.txt"
    llms_path.write_text(build_llms_txt(root, records), encoding="utf-8")
    written.append(llms_path)

    return written, preserved


def parse_args(argv: Iterable[str] | None = None) -> argparse.Namespace:
    default_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(
        description="Validate ai-industry-timeline event records and build repository indexes."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=default_root,
        help="Repository root directory (defaults to parent of scripts/).",
    )
    parser.add_argument(
        "--build-indexes",
        action="store_true",
        help="Generate data/index.json and llms.txt (preserving curated 2026 READMEs unless missing).",
    )
    parser.add_argument(
        "--overwrite-readmes",
        action="store_true",
        help="When used with --build-indexes, also regenerate curated 2026 READMEs.",
    )
    return parser.parse_args(list(argv) if argv is not None else None)


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_args(argv)
    root = args.root.resolve()
    records, errors = validate_repository(
        root, check_index_sync=not args.build_indexes
    )

    if errors:
        print(f"Validation FAILED with {len(errors)} error(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    if args.build_indexes:
        written, preserved = build_indexes(
            root, records, overwrite_readmes=args.overwrite_readmes
        )
        rel_written = [p.relative_to(root).as_posix() for p in written]
        print(
            f"Indexes built ({len(rel_written)} written, {len(preserved)} curated README(s) preserved): "
            f"{', '.join(rel_written)}"
        )
        records, post_errors = validate_repository(root, check_index_sync=True)
        if post_errors:
            print(
                f"Post-build validation FAILED with {len(post_errors)} error(s):",
                file=sys.stderr,
            )
            for err in post_errors:
                print(f"  - {err}", file=sys.stderr)
            return 1

    print(f"Validation PASSED: {len(records)} event file(s) checked, 0 errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
