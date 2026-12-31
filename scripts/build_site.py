#!/usr/bin/env python3
"""
Static search portal builder for ai-industry-timeline.

Compiles data/index.json, the event Markdown files, assets/previews/, and the
default social preview image into a self-contained static site (homepage search portal, annual/monthly archive
pages, one HTML page per event, sitemap.xml, robots.txt, Schema.org JSON-LD,
and machine-readable mirrors). Standard library only.

Copyright (c) 2026 ai-industry-timeline Contributors
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import datetime
import html
import json
from pathlib import Path
import re
import shutil
import sys
import xml.etree.ElementTree as ET

REPO_SLUG = "tsaijamey/ai-industry-timeline"
REPO_URL = f"https://github.com/{REPO_SLUG}"
DEFAULT_BASE_URL = "https://tsaijamey.github.io/ai-industry-timeline/"
LICENSE_URL = "https://creativecommons.org/licenses/by/4.0/"
SITE_NAME = "AI Industry Timeline"
SOCIAL_IMAGE_REL = "assets/social-preview.png"
SOCIAL_IMAGE_TYPE = "image/png"
SOCIAL_IMAGE_WIDTH = 1280
SOCIAL_IMAGE_HEIGHT = 640
SOCIAL_IMAGE_ALT = (
    "AI Industry Timeline — 769 verified 2026 events, 154-page annual report, "
    "JSON, Markdown, llms.txt, CC BY 4.0"
)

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

# (display label, entity query used by the client-side matcher)
ENTITY_TAGS: tuple[tuple[str, str], ...] = (
    ("OpenAI", "OpenAI"),
    ("Anthropic", "Anthropic"),
    ("DeepSeek", "DeepSeek"),
    ("NVIDIA", "NVIDIA"),
    ("Google", "Google"),
    ("Meta", "Meta"),
    ("Amazon", "Amazon"),
    ("Microsoft", "Microsoft"),
    ("EU", "EU"),
    ("US BIS", "BIS"),
    ("xAI", "xAI"),
    ("Alibaba", "Alibaba"),
    ("Huawei", "Huawei"),
    ("Apple", "Apple"),
    ("Mistral", "Mistral"),
)

PREVIEW_CAPTIONS: dict[str, str] = {
    "preview-00-P001-cover.png": "Cover — 2026 AI Industry Review & 2027 Outlook (154 pages)",
    "preview-01-P134-capex-fcf-upstream.png": (
        "p. 134 · Compute, Power & Cash Flow — US Big 4 hyperscalers guide 2026 "
        "CapEx above $720B as three turn Q3 FCF-negative."
    ),
    "preview-02-P129-openrouter-scissors.png": (
        "p. 129 · Models & Open Weights — Open-weight models carry ~80% of "
        "OpenRouter token volume yet capture ~31% of API spend."
    ),
    "preview-03-P124-freehand-minimalist.png": (
        "p. 124 · Agents & App Bifurcation — Microsoft Research's minimalist "
        "three-primitive Freehand shell sweeps 11/11 tests at -49% average cost."
    ),
    "preview-04-P143-2027-milestones.png": (
        "p. 143 · 2027 Outlook & Milestones — Ten locked statutory, trade, and "
        "hardware milestones scheduled across H1 and H2 2027."
    ),
}

INLINE_CODE_RE = re.compile(r"`([^`\n]+)`")
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
LIST_ITEM_RE = re.compile(r"^(\s*)[-*]\s+(.*)$")
CORE_SECTION_RE = re.compile(
    r"^##\s+(?:Core Facts & Metrics|Verified Facts & Metrics)\s*\n(.*?)(?=^##\s+|\Z)",
    re.MULTILINE | re.DOTALL,
)
CJK_RE = re.compile(r"[一-鿿]")
FORBIDDEN_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("Chinese characters", CJK_RE),
    ("local /Users/ path", re.compile(r"/Users/")),
    ("legacy repository name", re.compile(r"AI-Industry-Chronicle", re.IGNORECASE)),
    ("file:// URI", re.compile(r"file://", re.IGNORECASE)),
    ("localhost URL", re.compile(r"localhost", re.IGNORECASE)),
)
TEXT_SUFFIXES = {".html", ".txt", ".xml", ".json", ".jsonl", ".css", ".js"}
HREF_RE = re.compile(r'(?:href|src)\s*=\s*"([^"]*)"', re.IGNORECASE)
JSONLD_RE = re.compile(
    r'<script type="application/ld\+json">(.*?)</script>', re.DOTALL
)


def esc(value: object) -> str:
    """Escape text for safe use in HTML content and attributes."""
    return html.escape(str(value), quote=True)


# ---------------------------------------------------------------------------
# Markdown rendering (restricted, HTML-escaping subset)
# ---------------------------------------------------------------------------


def apply_emphasis(text: str) -> str:
    """Convert **bold** and *italic* markers in already-escaped text."""
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*(?!\*)([^*\n]+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", text)
    return text


def render_link(label_html: str, url: str) -> str:
    """Render a Markdown link; relative .md targets become sibling .html pages."""
    url = url.strip()
    if not url:
        return apply_emphasis(label_html)
    if url.startswith("#"):
        return f'<a href="{esc(url)}">{apply_emphasis(label_html)}</a>'
    scheme_match = re.match(r"^([a-zA-Z][a-zA-Z0-9+.-]*):", url)
    if scheme_match:
        if scheme_match.group(1).lower() not in ("http", "https"):
            return apply_emphasis(label_html)
        return (
            f'<a href="{esc(url)}" target="_blank" rel="noopener noreferrer">'
            f"{apply_emphasis(label_html)}</a>"
        )
    target = url.split("#", 1)[0]
    fragment = "#" + url.split("#", 1)[1] if "#" in url else ""
    if target.endswith(".md"):
        target = target[:-3] + ".html"
    if not target:
        return apply_emphasis(label_html)
    return f'<a href="{esc(target + fragment)}">{apply_emphasis(label_html)}</a>'


def render_inline(text: str) -> str:
    """Render inline Markdown (code, links, bold, italic) with HTML escaping."""
    placeholders: list[str] = []

    def stash(fragment: str) -> str:
        placeholders.append(fragment)
        return f"\x00{len(placeholders) - 1}\x00"

    def code_repl(match: re.Match[str]) -> str:
        return stash("<code>" + html.escape(match.group(1), quote=False) + "</code>")

    work = text.replace("\x00", "")
    work = INLINE_CODE_RE.sub(code_repl, work)
    work = html.escape(work, quote=False)

    def link_repl(match: re.Match[str]) -> str:
        label = match.group(1)
        url = html.unescape(match.group(2))
        return stash(render_link(label, url))

    work = LINK_RE.sub(link_repl, work)
    work = apply_emphasis(work)
    for idx in range(len(placeholders) - 1, -1, -1):
        work = work.replace(f"\x00{idx}\x00", placeholders[idx])
    return work


def render_blockquote(quote_lines: list[str]) -> str:
    """Render consecutive '>' lines as a blockquote with paragraph breaks."""
    paragraphs: list[str] = []
    current: list[str] = []
    for line in quote_lines:
        if line.strip():
            current.append(line.strip())
        elif current:
            paragraphs.append(" ".join(current))
            current = []
    if current:
        paragraphs.append(" ".join(current))
    parts: list[str] = []
    for paragraph in paragraphs:
        if paragraph.startswith(("—", "–", "--")):
            parts.append(f'<p class="quote-attribution">{render_inline(paragraph)}</p>')
        else:
            parts.append(f"<p>{render_inline(paragraph)}</p>")
    return "<blockquote>" + "".join(parts) + "</blockquote>"


def render_list(items: list[tuple[int, str]]) -> str:
    """Render (indent, text) list items into nested <ul> elements."""
    out: list[str] = []
    pos = 0

    def build(level: int) -> None:
        nonlocal pos
        out.append("<ul>")
        while pos < len(items):
            indent, text = items[pos]
            if indent < level:
                break
            if indent > level:
                build(indent)
                continue
            pos += 1
            out.append("<li>" + render_inline(text))
            if pos < len(items) and items[pos][0] > level:
                build(items[pos][0])
            out.append("</li>")
        out.append("</ul>")

    if items:
        build(items[0][0])
    return "".join(out)


def markdown_to_html(md_text: str) -> str:
    """Convert the body of an event Markdown file (from the first '## ' on)."""
    lines = md_text.splitlines()
    start = 0
    for idx, line in enumerate(lines):
        if line.startswith("## "):
            start = idx
            break
    lines = lines[start:]
    out: list[str] = []
    i = 0
    total = len(lines)
    while i < total:
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue
        heading = re.match(r"^(#{2,6})\s+(.*)$", stripped)
        if heading:
            level = len(heading.group(1))
            out.append(f"<h{level}>{render_inline(heading.group(2))}</h{level}>")
            i += 1
            continue
        if stripped.startswith(">"):
            quote_lines: list[str] = []
            while i < total and lines[i].strip().startswith(">"):
                content = lines[i].strip()[1:]
                if content.startswith(" "):
                    content = content[1:]
                quote_lines.append(content)
                i += 1
            out.append(render_blockquote(quote_lines))
            continue
        if LIST_ITEM_RE.match(line):
            items: list[tuple[int, str]] = []
            while i < total:
                current = lines[i]
                match = LIST_ITEM_RE.match(current)
                if match:
                    indent = len(match.group(1).expandtabs(4))
                    items.append((indent, match.group(2).strip()))
                    i += 1
                    continue
                if (
                    items
                    and current.strip()
                    and not current.lstrip().startswith((">", "#"))
                    and (current.startswith(" ") or current.startswith("\t"))
                ):
                    indent, text = items[-1]
                    items[-1] = (indent, text + " " + current.strip())
                    i += 1
                    continue
                break
            out.append(render_list(items))
            continue
        paragraph: list[str] = []
        while (
            i < total
            and lines[i].strip()
            and not lines[i].strip().startswith((">", "#"))
            and not LIST_ITEM_RE.match(lines[i])
        ):
            paragraph.append(lines[i].strip())
            i += 1
        out.append("<p>" + render_inline(" ".join(paragraph)) + "</p>")
    return "\n".join(out)


def strip_md_inline(text: str) -> str:
    """Return plain text from inline Markdown."""
    text = INLINE_CODE_RE.sub(lambda m: m.group(1), text)
    text = LINK_RE.sub(lambda m: m.group(1), text)
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"(?<!\*)\*(?!\*)([^*\n]+?)(?<!\*)\*(?!\*)", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def truncate_words(text: str, limit: int) -> str:
    """Truncate plain text at a word boundary with an ellipsis."""
    if len(text) <= limit:
        return text
    cut = text[: limit + 1]
    if " " in cut:
        cut = cut[: cut.rfind(" ")]
    return cut.rstrip(" ,;:.-") + "…"


def extract_summary(md_text: str, headline: str) -> str:
    """Extract a one-paragraph plain-text summary from the Core Facts section."""
    match = CORE_SECTION_RE.search(md_text)
    body = match.group(1) if match else md_text
    for block in re.split(r"\n\s*\n", body):
        lines = [line.strip() for line in block.splitlines() if line.strip()]
        if not lines:
            continue
        if lines[0].startswith(("-", ">", "#", "|")):
            continue
        plain = strip_md_inline(" ".join(lines))
        if len(plain) >= 40:
            return truncate_words(plain, 240)
    return headline


# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------


@dataclass
class EventView:
    event_id: str
    date: str
    date_display: str
    year: str
    month: str
    category: str
    entities: str
    region_scope: str
    verification_level: str
    headline: str
    rel_path: str
    sources: tuple[str, ...]
    summary: str
    body_html: str
    stem: str
    page_rel: str
    github_url: str
    source_url: str

    @property
    def year_month(self) -> str:
        return f"{self.year}-{self.month}"

    @property
    def lastmod(self) -> str:
        if self.date.endswith("-00"):
            return f"{self.year}-{self.month}-01"
        return self.date

    @property
    def schema_date(self) -> str:
        if self.date.endswith("-00"):
            return f"{self.year}-{self.month}"
        return self.date


def load_events(root: Path) -> tuple[dict[str, object], list[EventView]]:
    """Load data/index.json and render every event Markdown file."""
    index_path = root / "data" / "index.json"
    payload = json.loads(index_path.read_text(encoding="utf-8"))
    events: list[EventView] = []
    for raw in payload.get("events", []):
        rel_path = str(raw["path"])
        md_path = root / rel_path
        md_text = md_path.read_text(encoding="utf-8")
        stem = md_path.stem
        sources = tuple(str(url) for url in raw.get("sources", []))
        headline = str(raw.get("headline", ""))
        events.append(
            EventView(
                event_id=str(raw.get("event_id", "")),
                date=str(raw.get("date", "")),
                date_display=str(raw.get("date_display", raw.get("date", ""))),
                year=str(raw.get("year", "")),
                month=str(raw.get("month", "")),
                category=str(raw.get("category", "")),
                entities=str(raw.get("entities", "")),
                region_scope=str(raw.get("region_scope", "")),
                verification_level=str(raw.get("verification_level", "")),
                headline=headline,
                rel_path=rel_path,
                sources=sources,
                summary=extract_summary(md_text, headline),
                body_html=markdown_to_html(md_text),
                stem=stem,
                page_rel=f"events/{raw.get('year')}/{raw.get('month')}/{stem}.html",
                github_url=f"{REPO_URL}/blob/main/{rel_path}",
                source_url=sources[0] if sources else "",
            )
        )
    events.sort(key=lambda ev: (ev.date, ev.event_id, ev.rel_path))
    return payload, events


# ---------------------------------------------------------------------------
# HTML shell
# ---------------------------------------------------------------------------


def relative_root(page_rel: str) -> str:
    """Return the relative prefix from a page back to the site root."""
    return "../" * page_rel.count("/")


def jsonld_script(obj: object) -> str:
    """Serialize an object as an embedded JSON-LD script block."""
    payload = json.dumps(obj, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f'<script type="application/ld+json">\n{payload}\n</script>'


def render_header(root: str, pdf_url: str) -> str:
    return (
        '<header class="site-header">'
        '<div class="wrap header-inner">'
        f'<a class="brand" href="{root}index.html">{esc(SITE_NAME)}</a>'
        '<nav class="top-nav" aria-label="Primary">'
        f'<a href="{root}2026/index.html">2026 Archive</a>'
        f'<a href="{root}2027/index.html">2027 Rolling</a>'
        f'<a href="{esc(pdf_url)}">Download 2026 PDF</a>'
        f'<a class="btn-star" href="{esc(REPO_URL)}" target="_blank" '
        'rel="noopener noreferrer">★ Star on GitHub</a>'
        "</nav>"
        "</div>"
        "</header>"
    )


def render_footer(root: str) -> str:
    return (
        '<footer class="site-footer">'
        '<div class="wrap">'
        f"<p><strong>{esc(SITE_NAME)}</strong> — primary-sourced AI industry archive. "
        "Content licensed "
        f'<a href="{esc(LICENSE_URL)}" target="_blank" rel="noopener noreferrer">CC BY 4.0</a>; '
        f'code licensed MIT. Canonical source: <a href="{esc(REPO_URL)}" target="_blank" '
        f'rel="noopener noreferrer">github.com/{esc(REPO_SLUG)}</a>.</p>'
        f'<p><a href="{root}data/index.json">data/index.json</a> · '
        f'<a href="{root}data/events-2026.jsonl">data/events-2026.jsonl</a> · '
        f'<a href="{root}llms.txt">llms.txt</a> · '
        f'<a href="{root}sitemap.xml">sitemap.xml</a> · '
        f'<a href="{root}robots.txt">robots.txt</a></p>'
        "</div>"
        "</footer>"
    )


def render_page(
    *,
    page_rel: str,
    base_url: str,
    title: str,
    description: str,
    canonical: str,
    pdf_url: str,
    body: str,
    jsonld: object,
    og_type: str = "website",
    body_class: str = "",
    extra_head: str = "",
) -> str:
    root = relative_root(page_rel)
    class_attr = f' class="{esc(body_class)}"' if body_class else ""
    social_image_url = base_url + SOCIAL_IMAGE_REL
    return "\n".join(
        [
            "<!DOCTYPE html>",
            '<html lang="en">',
            "<head>",
            '<meta charset="utf-8">',
            '<meta name="viewport" content="width=device-width, initial-scale=1">',
            f"<title>{esc(title)}</title>",
            f'<meta name="description" content="{esc(description)}">',
            f'<link rel="canonical" href="{esc(canonical)}">',
            f'<meta property="og:site_name" content="{esc(SITE_NAME)}">',
            f'<meta property="og:type" content="{esc(og_type)}">',
            f'<meta property="og:title" content="{esc(title)}">',
            f'<meta property="og:description" content="{esc(description)}">',
            f'<meta property="og:url" content="{esc(canonical)}">',
            f'<meta property="og:image" content="{esc(social_image_url)}">',
            f'<meta property="og:image:type" content="{esc(SOCIAL_IMAGE_TYPE)}">',
            f'<meta property="og:image:width" content="{SOCIAL_IMAGE_WIDTH}">',
            f'<meta property="og:image:height" content="{SOCIAL_IMAGE_HEIGHT}">',
            f'<meta property="og:image:alt" content="{esc(SOCIAL_IMAGE_ALT)}">',
            '<meta name="twitter:card" content="summary_large_image">',
            f'<meta name="twitter:title" content="{esc(title)}">',
            f'<meta name="twitter:description" content="{esc(description)}">',
            f'<meta name="twitter:image" content="{esc(social_image_url)}">',
            f'<meta name="twitter:image:alt" content="{esc(SOCIAL_IMAGE_ALT)}">',
            '<meta name="license" content="CC BY 4.0">',
            f'<link rel="stylesheet" href="{root}assets/site.css">',
            extra_head,
            jsonld_script(jsonld),
            "</head>",
            f"<body{class_attr}>",
            render_header(root, pdf_url),
            body,
            render_footer(root),
            "</body>",
            "</html>",
            "",
        ]
    )


# ---------------------------------------------------------------------------
# JSON-LD builders
# ---------------------------------------------------------------------------


def dataset_jsonld(
    payload: dict[str, object], base_url: str, events: list[EventView]
) -> dict[str, object]:
    reports = payload.get("annual_reports", [])
    pdf_url = str(reports[0]["download_url"]) if reports else ""
    latest = max((ev.lastmod for ev in events), default="2026-12-31")
    total = len(events)
    return {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": "AI Industry Timeline — 2026 Verified AI Industry Events",
        "alternateName": SITE_NAME,
        "description": (
            f"A primary-sourced, English-language chronology of {total} verified AI "
            "industry events in 2026, each linked to a public primary source, with "
            "structured JSON/JSONL indexes and a 154-page annual report PDF. "
            "Licensed CC BY 4.0."
        ),
        "url": base_url,
        "image": base_url + SOCIAL_IMAGE_REL,
        "license": LICENSE_URL,
        "creator": {
            "@type": "Organization",
            "name": "AI Industry Timeline Contributors",
            "url": REPO_URL,
        },
        "publisher": {
            "@type": "Organization",
            "name": "AI Industry Timeline Contributors",
            "url": REPO_URL,
        },
        "temporalCoverage": "2026-01-01/2026-12-31",
        "datePublished": "2026-12-31",
        "dateModified": latest,
        "inLanguage": "en",
        "isAccessibleForFree": True,
        "keywords": [
            "AI industry timeline",
            "artificial intelligence",
            "2026 AI events",
            "AI policy",
            "AI funding",
            "AI models",
            "AI benchmarks",
            "AI market data",
            "primary sources",
        ],
        "size": f"{total} events",
        "citation": f"{REPO_URL}#citation--license",
        "distribution": [
            {
                "@type": "DataDownload",
                "name": "Structured Event Index (JSON)",
                "encodingFormat": "application/json",
                "contentUrl": base_url + "data/index.json",
            },
            {
                "@type": "DataDownload",
                "name": "Streaming Event Records (JSON Lines)",
                "encodingFormat": "application/x-ndjson",
                "contentUrl": base_url + "data/events-2026.jsonl",
            },
            {
                "@type": "DataDownload",
                "name": "2026 Annual Report (PDF, 154 pages)",
                "encodingFormat": "application/pdf",
                "contentUrl": pdf_url,
            },
            {
                "@type": "DataDownload",
                "name": "LLM Entry Map (llms.txt)",
                "encodingFormat": "text/plain",
                "contentUrl": base_url + "llms.txt",
            },
        ],
    }


def event_jsonld(ev: EventView, canonical: str, base_url: str) -> dict[str, object]:
    return {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": ev.headline,
        "description": ev.summary,
        "datePublished": ev.schema_date,
        "dateModified": ev.schema_date,
        "url": canonical,
        "image": base_url + SOCIAL_IMAGE_REL,
        "mainEntityOfPage": {"@type": "WebPage", "@id": canonical},
        "articleSection": f"{CATEGORY_LABELS.get(ev.category, ev.category)} ({ev.category})",
        "keywords": ev.entities,
        "inLanguage": "en",
        "license": LICENSE_URL,
        "identifier": ev.event_id,
        "isPartOf": {
            "@type": "Dataset",
            "name": SITE_NAME,
            "url": base_url,
        },
        "author": {
            "@type": "Organization",
            "name": "AI Industry Timeline Contributors",
            "url": REPO_URL,
        },
        "publisher": {
            "@type": "Organization",
            "name": "AI Industry Timeline Contributors",
            "url": REPO_URL,
        },
        "citation": list(ev.sources),
    }


def collection_jsonld(
    name: str, description: str, canonical: str, base_url: str, events: list[EventView]
) -> dict[str, object]:
    return {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": name,
        "description": description,
        "url": canonical,
        "image": base_url + SOCIAL_IMAGE_REL,
        "inLanguage": "en",
        "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": base_url},
        "mainEntity": {
            "@type": "ItemList",
            "numberOfItems": len(events),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": pos,
                    "url": base_url + ev.page_rel,
                    "name": ev.headline,
                }
                for pos, ev in enumerate(events, start=1)
            ],
        },
    }


# ---------------------------------------------------------------------------
# Page builders
# ---------------------------------------------------------------------------


def search_record(ev: EventView) -> dict[str, str]:
    return {
        "i": ev.event_id,
        "d": ev.date,
        "dd": ev.date_display,
        "ym": ev.year_month,
        "c": ev.category,
        "e": ev.entities,
        "h": ev.headline,
        "s": ev.summary,
        "u": ev.page_rel,
        "g": ev.github_url,
        "o": ev.source_url,
    }


def render_home_page(
    payload: dict[str, object],
    events: list[EventView],
    previews: list[tuple[str, str]],
    base_url: str,
    pdf_url: str,
) -> str:
    total = len(events)
    report = payload.get("annual_reports", [])
    pages = int(report[0].get("pages", 154)) if report else 154
    months_summary = payload.get("years", {}).get("2026", {}).get("months", {})
    cat_counts = {code: 0 for code in CATEGORY_LABELS}
    for ev in events:
        if ev.category in cat_counts:
            cat_counts[ev.category] += 1
    available_months = sorted({ev.month for ev in events if ev.year == "2026"})

    parts: list[str] = []
    parts.append("<main>")
    parts.append('<section class="hero"><div class="wrap">')
    parts.append('<p class="eyebrow">Primary-sourced AI industry archive · 2026</p>')
    parts.append("<h1>AI Industry Timeline</h1>")
    parts.append(
        '<p class="lede">Every event is a dated, standalone record bound to a public '
        "primary source — filings, official releases, regulatory notices, transcripts, "
        f"and papers. Search {total} verified 2026 events below, or download the full "
        "dataset and annual report.</p>"
    )
    parts.append('<ul class="stats">')
    parts.append(f"<li><strong>{total}</strong> Verified 2026 Events</li>")
    parts.append(f"<li><strong>{pages}</strong>-Page Annual Report PDF</li>")
    parts.append("<li><strong>CC BY 4.0</strong> Open License</li>")
    parts.append("</ul>")
    parts.append('<div class="actions">')
    parts.append(
        f'<a class="btn btn-primary" href="{esc(pdf_url)}">Download 2026 PDF</a>'
    )
    parts.append(
        f'<a class="btn btn-star" href="{esc(REPO_URL)}" target="_blank" '
        'rel="noopener noreferrer">★ Star on GitHub</a>'
    )
    parts.append('<a class="btn" href="2026/index.html">Browse 2026 Archive</a>')
    parts.append("</div>")
    parts.append("</div></section>")

    # Search and filters
    parts.append('<section class="search-section" id="search"><div class="wrap">')
    parts.append('<h2 class="section-title">Search &amp; Filter</h2>')
    parts.append('<form class="search-bar" role="search" onsubmit="return false;">')
    parts.append(
        '<label class="visually-hidden" for="search-input">Search events</label>'
    )
    parts.append(
        '<input id="search-input" type="search" placeholder="Search headlines, '
        'entities, summaries, or event IDs — e.g. DeepSeek, HBM, 2026-12-P01" '
        'autocomplete="off" spellcheck="false">'
    )
    parts.append("</form>")
    parts.append('<div class="filter-grid">')
    parts.append('<div class="filter-group">')
    parts.append('<span class="filter-label">Month</span>')
    parts.append('<select id="filter-month" aria-label="Filter by month">')
    parts.append('<option value="">All months (2026)</option>')
    for month in available_months:
        count = int(months_summary.get(month, 0))
        parts.append(
            f'<option value="2026-{esc(month)}">{esc(MONTH_NAMES[month])} 2026 '
            f"({count})</option>"
        )
    parts.append("</select>")
    parts.append("</div>")
    parts.append('<div class="filter-group">')
    parts.append('<span class="filter-label">Category</span>')
    parts.append('<div class="chips">')
    for code, label in CATEGORY_LABELS.items():
        parts.append(
            f'<button type="button" class="chip" data-filter-category="{code}" '
            f'aria-pressed="false">{code} · {esc(label)} ({cat_counts[code]})</button>'
        )
    parts.append("</div>")
    parts.append("</div>")
    parts.append('<div class="filter-group">')
    parts.append('<span class="filter-label">Entities</span>')
    parts.append('<div class="chips">')
    for label, query in ENTITY_TAGS:
        parts.append(
            f'<button type="button" class="chip" data-filter-entity="{esc(query)}" '
            f'aria-pressed="false">{esc(label)}</button>'
        )
    parts.append("</div>")
    parts.append("</div>")
    parts.append("</div>")
    parts.append('<div class="result-bar">')
    parts.append(
        '<p class="result-count" id="result-count" aria-live="polite">'
        f"Showing {total} of {total} events</p>"
    )
    parts.append(
        '<button type="button" class="link-button" id="reset-filters" hidden>'
        "Reset filters</button>"
    )
    parts.append("</div>")
    parts.append('<ol class="results" id="results"></ol>')
    parts.append(
        '<p class="empty-state" id="empty-state" hidden>No events match the '
        "current search and filters.</p>"
    )
    parts.append(
        '<div class="more-row"><button type="button" class="btn" id="load-more" '
        "hidden>Show more events</button></div>"
    )
    parts.append("</div></section>")

    # Month navigation
    parts.append('<section class="block" id="archive"><div class="wrap">')
    parts.append('<h2 class="section-title">Browse the 2026 Archive by Month</h2>')
    parts.append('<ul class="month-grid">')
    for month in MONTH_NAMES:
        count = int(months_summary.get(month, 0))
        if month in available_months:
            parts.append(
                f'<li><a class="month-card" href="2026/{month}/index.html">'
                f"<strong>{esc(MONTH_NAMES[month])} 2026</strong>"
                f"<span>{count} events</span></a></li>"
            )
        else:
            parts.append(
                f'<li><span class="month-card"><strong>{esc(MONTH_NAMES[month])} 2026'
                f"</strong><span>0 events</span></span></li>"
            )
    parts.append("</ul>")
    parts.append(
        '<p class="result-count" style="margin-top:0.9rem;">'
        '<a href="2026/index.html">2026 annual archive</a> · '
        '<a href="2027/index.html">2027 rolling archive</a></p>'
    )
    parts.append("</div></section>")

    # Previews
    if previews:
        parts.append('<section class="block" id="report"><div class="wrap">')
        parts.append(
            f'<h2 class="section-title">Inside the {pages}-Page 2026 Annual Report</h2>'
        )
        parts.append(
            '<p class="result-summary">Selected spreads from the compiled annual '
            f'synthesis PDF (CC BY 4.0). <a href="{esc(pdf_url)}">Download the full '
            "PDF</a>.</p>"
        )
        parts.append('<div class="preview-grid">')
        for filename, caption in previews:
            parts.append("<figure>")
            parts.append(
                f'<a href="{esc(pdf_url)}"><img src="assets/previews/{esc(filename)}" '
                f'alt="{esc(caption)}" loading="lazy"></a>'
            )
            parts.append(f"<figcaption>{esc(caption)}</figcaption>")
            parts.append("</figure>")
        parts.append("</div>")
        parts.append("</div></section>")

    # Open data mirrors
    parts.append('<section class="block" id="data"><div class="wrap">')
    parts.append('<h2 class="section-title">Open Data &amp; Machine-Readable Mirrors</h2>')
    parts.append('<ul class="link-list">')
    parts.append(
        '<li><a href="data/index.json"><code>data/index.json</code></a> — full '
        f"structured index of all {total} events and Release PDF metadata.</li>"
    )
    parts.append(
        '<li><a href="data/events-2026.jsonl"><code>data/events-2026.jsonl</code></a> '
        "— one JSON event per line for streaming pipelines and RAG ingestion.</li>"
    )
    parts.append(
        '<li><a href="llms.txt"><code>llms.txt</code></a> — concise LLM entry map '
        "for the repository.</li>"
    )
    parts.append(
        '<li><a href="sitemap.xml"><code>sitemap.xml</code></a> · '
        '<a href="robots.txt"><code>robots.txt</code></a> — crawl metadata for '
        "search engines and AI crawlers.</li>"
    )
    parts.append(
        f'<li><a href="{esc(REPO_URL)}" target="_blank" rel="noopener noreferrer">'
        "GitHub repository</a> — canonical Markdown source, issues, and history.</li>"
    )
    parts.append("</ul>")
    parts.append("</div></section>")
    parts.append("</main>")

    search_json = json.dumps(
        [search_record(ev) for ev in events], ensure_ascii=False, separators=(",", ":")
    ).replace("</", "<\\/")
    extra_head = (
        f'<script type="application/json" id="event-data">{search_json}</script>\n'
        '<script src="assets/site.js" defer></script>'
    )

    title = f"{SITE_NAME} — {total} Verified 2026 AI Industry Events"
    description = (
        f"Search {total} primary-sourced AI industry events from 2026 by keyword, "
        "month, category, and entity. Includes a 154-page annual report PDF and "
        "open JSON/JSONL datasets under CC BY 4.0."
    )
    return render_page(
        page_rel="index.html",
        base_url=base_url,
        title=title,
        description=description,
        canonical=base_url,
        pdf_url=pdf_url,
        body="\n".join(parts),
        jsonld=dataset_jsonld(payload, base_url, events),
        og_type="website",
        body_class="home",
        extra_head=extra_head,
    )


def render_event_row(
    ev: EventView, root: str, include_summary: bool = True
) -> str:
    """Render one event list row for archive pages."""
    href = root + ev.page_rel
    badge = (
        f'<span class="badge badge-{esc(ev.category.lower())}">{esc(ev.category)}</span>'
        if ev.category
        else ""
    )
    date_attr = f' datetime="{esc(ev.date)}"' if not ev.date.endswith("-00") else ""
    parts = ['<li class="result">']
    parts.append('<div class="result-meta">')
    parts.append(f'<time class="result-date"{date_attr}>{esc(ev.date_display)}</time>')
    parts.append(badge)
    parts.append(f'<span class="result-entities">{esc(ev.entities)}</span>')
    parts.append("</div>")
    parts.append(
        f'<h3 class="result-title"><a href="{esc(href)}">{esc(ev.headline)}</a></h3>'
    )
    if include_summary and ev.summary:
        parts.append(f'<p class="result-summary">{esc(ev.summary)}</p>')
    parts.append('<div class="result-links">')
    parts.append(f'<a href="{esc(href)}">Event page</a>')
    parts.append('<span class="dot">·</span>')
    parts.append(
        f'<a href="{esc(ev.github_url)}" target="_blank" rel="noopener noreferrer">'
        "GitHub source</a>"
    )
    if ev.source_url:
        parts.append('<span class="dot">·</span>')
        parts.append(
            f'<a href="{esc(ev.source_url)}" target="_blank" '
            'rel="noopener noreferrer">Primary source</a>'
        )
    parts.append("</div>")
    parts.append("</li>")
    return "".join(parts)


def render_month_page(
    year: str, month: str, month_events: list[EventView], base_url: str, pdf_url: str
) -> str:
    page_rel = f"{year}/{month}/index.html"
    root = relative_root(page_rel)
    month_name = MONTH_NAMES[month]
    title = f"{month_name} {year} — {SITE_NAME}"
    description = (
        f"{len(month_events)} verified primary-sourced AI industry events from "
        f"{month_name} {year} ({year}-{month}), each linked to its public primary "
        "source and standalone record."
    )
    canonical = base_url + page_rel

    cat_counts = {code: 0 for code in CATEGORY_LABELS}
    for ev in month_events:
        if ev.category in cat_counts:
            cat_counts[ev.category] += 1

    parts: list[str] = ["<main>"]
    parts.append(
        f'<nav class="breadcrumbs wrap" aria-label="Breadcrumb">'
        f'<a href="{root}index.html">Home</a><span class="sep">/</span>'
        f'<a href="{root}{year}/index.html">{year}</a><span class="sep">/</span>'
        f"<span>{esc(month_name)} {year}</span></nav>"
    )
    parts.append('<div class="wrap">')
    parts.append('<header class="page-header">')
    parts.append(f'<p class="eyebrow">{year}-{month} archive</p>')
    parts.append(f"<h1>{esc(month_name)} {year}</h1>")
    parts.append(
        f'<p class="lede">{len(month_events)} verified events in {esc(month_name)} '
        f"{year}, ordered chronologically and bound to public primary sources.</p>"
    )
    parts.append('<div class="cat-chips">')
    for code, label in CATEGORY_LABELS.items():
        if cat_counts[code] == 0:
            continue
        parts.append(
            f'<a class="cat-chip" href="{root}index.html?month={year}-{month}&amp;'
            f'cat={code}">{code} · {esc(label)} ({cat_counts[code]})</a>'
        )
    parts.append("</div>")
    parts.append("</header>")
    parts.append('<ol class="timeline-list">')
    for ev in month_events:
        parts.append(render_event_row(ev, root))
    parts.append("</ol>")
    parts.append("</div>")

    # Prev / next month navigation
    pager: list[str] = []
    if month != "01":
        prev_month = f"{int(month) - 1:02d}"
        pager.append(
            f'<a class="prev" href="{root}{year}/{prev_month}/index.html">← '
            f"{esc(MONTH_NAMES[prev_month])} {year}</a>"
        )
    else:
        pager.append("<span></span>")
    if month != "12":
        next_month = f"{int(month) + 1:02d}"
        pager.append(
            f'<a class="next" href="{root}{year}/{next_month}/index.html">'
            f"{esc(MONTH_NAMES[next_month])} {year} →</a>"
        )
    else:
        pager.append(
            f'<a class="next" href="{root}{year}/index.html">← {year} annual '
            "archive</a>"
        )
    parts.append(f'<nav class="pager wrap" aria-label="Pagination">{"".join(pager)}</nav>')
    parts.append("</main>")

    return render_page(
        page_rel=page_rel,
        base_url=base_url,
        title=title,
        description=description,
        canonical=canonical,
        pdf_url=pdf_url,
        body="\n".join(parts),
        jsonld=collection_jsonld(title, description, canonical, base_url, month_events),
        og_type="website",
    )


def render_year_page(
    payload: dict[str, object],
    year: str,
    year_events: list[EventView],
    base_url: str,
    pdf_url: str,
) -> str:
    page_rel = f"{year}/index.html"
    root = relative_root(page_rel)
    title = f"{year} Annual Archive — {SITE_NAME}"
    description = (
        f"Browse all {len(year_events)} verified primary-sourced AI industry events "
        f"from {year} by month and category, with links to each standalone record "
        "and public primary source."
    )
    canonical = base_url + page_rel

    by_month: dict[str, list[EventView]] = {m: [] for m in MONTH_NAMES}
    cat_counts = {code: 0 for code in CATEGORY_LABELS}
    for ev in year_events:
        by_month.setdefault(ev.month, []).append(ev)
        if ev.category in cat_counts:
            cat_counts[ev.category] += 1

    parts: list[str] = ["<main>"]
    parts.append(
        f'<nav class="breadcrumbs wrap" aria-label="Breadcrumb">'
        f'<a href="{root}index.html">Home</a><span class="sep">/</span>'
        f"<span>{year}</span></nav>"
    )
    parts.append('<div class="wrap">')
    parts.append('<header class="page-header">')
    parts.append(f'<p class="eyebrow">{year} annual archive</p>')
    parts.append(f"<h1>{year} Annual Archive</h1>")
    parts.append(
        f'<p class="lede">{len(year_events)} verified primary-sourced AI industry '
        f"events organized across all 12 months of {year}.</p>"
    )
    parts.append('<div class="actions">')
    parts.append(
        f'<a class="btn btn-primary" href="{esc(pdf_url)}">Download {year} PDF</a>'
    )
    parts.append(
        f'<a class="btn btn-star" href="{esc(REPO_URL)}" target="_blank" '
        'rel="noopener noreferrer">★ Star on GitHub</a>'
    )
    parts.append("</div>")
    parts.append("</header>")

    parts.append('<section class="block"><div class="table-wrap">')
    parts.append('<table class="data-table">')
    parts.append("<thead><tr>")
    parts.append('<th scope="col">Month</th><th scope="col" class="num">Events</th>')
    for code in CATEGORY_LABELS:
        parts.append(f'<th scope="col" class="num">{code}</th>')
    parts.append("</tr></thead><tbody>")
    for month, month_name in MONTH_NAMES.items():
        m_events = by_month.get(month, [])
        counts = {c: sum(1 for e in m_events if e.category == c) for c in CATEGORY_LABELS}
        parts.append("<tr>")
        parts.append(
            f'<td><a href="{root}{year}/{month}/index.html">{esc(month_name)} '
            f"{year}</a></td>"
        )
        parts.append(f'<td class="num">{len(m_events)}</td>')
        for code in CATEGORY_LABELS:
            parts.append(f'<td class="num">{counts[code]}</td>')
        parts.append("</tr>")
    parts.append("</tbody></table>")
    parts.append("</div></section>")

    parts.append('<section class="block"><h2 class="section-title">Category Distribution</h2>')
    parts.append('<div class="table-wrap"><table class="data-table"><thead><tr>')
    parts.append('<th scope="col">Category</th><th scope="col">Code</th>')
    parts.append('<th scope="col" class="num">Events</th></tr></thead><tbody>')
    for code, label in CATEGORY_LABELS.items():
        parts.append(
            f'<tr><td><a href="{root}index.html?cat={code}">{esc(label)}</a></td>'
            f"<td><code>{code}</code></td>"
            f'<td class="num">{cat_counts[code]}</td></tr>'
        )
    parts.append(
        f'<tr><td><strong>Total</strong></td><td>—</td>'
        f'<td class="num"><strong>{len(year_events)}</strong></td></tr>'
    )
    parts.append("</tbody></table></div></section>")
    parts.append("</div></main>")

    return render_page(
        page_rel=page_rel,
        base_url=base_url,
        title=title,
        description=description,
        canonical=canonical,
        pdf_url=pdf_url,
        body="\n".join(parts),
        jsonld=collection_jsonld(title, description, canonical, base_url, year_events),
        og_type="website",
    )


def render_rolling_page(
    year: str, events: list[EventView], base_url: str, pdf_url: str
) -> str:
    page_rel = f"{year}/index.html"
    root = relative_root(page_rel)
    title = f"{year} Rolling Archive — {SITE_NAME}"
    description = (
        f"The {year} rolling archive records primary-source-verified AI industry "
        "events from January 1 onward as they occur."
    )
    canonical = base_url + page_rel
    parts: list[str] = ["<main>"]
    parts.append(
        f'<nav class="breadcrumbs wrap" aria-label="Breadcrumb">'
        f'<a href="{root}index.html">Home</a><span class="sep">/</span>'
        f"<span>{year}</span></nav>"
    )
    parts.append('<div class="wrap">')
    parts.append('<header class="page-header">')
    parts.append(f'<p class="eyebrow">{year} rolling archive</p>')
    parts.append(f"<h1>{year} Rolling Archive</h1>")
    parts.append(
        f'<p class="lede">Active rolling intake for {year}. '
        f"{len(events)} verified events published so far.</p>"
    )
    parts.append('<div class="actions">')
    parts.append(
        f'<a class="btn" href="{root}2026/index.html">Browse 2026 Archive</a>'
    )
    parts.append(
        f'<a class="btn btn-star" href="{esc(REPO_URL)}" target="_blank" '
        'rel="noopener noreferrer">★ Star on GitHub</a>'
    )
    parts.append("</div>")
    parts.append("</header>")
    if events:
        parts.append('<ol class="timeline-list">')
        for ev in events:
            parts.append(render_event_row(ev, root))
        parts.append("</ol>")
    else:
        parts.append(
            '<p class="empty-state">No verified events published for '
            f"{year} yet. New primary-sourced records will appear here as they are "
            f'validated; follow <a href="{esc(REPO_URL)}" target="_blank" '
            'rel="noopener noreferrer">the repository</a> for updates.</p>'
        )
    parts.append("</div></main>")
    return render_page(
        page_rel=page_rel,
        base_url=base_url,
        title=title,
        description=description,
        canonical=canonical,
        pdf_url=pdf_url,
        body="\n".join(parts),
        jsonld=collection_jsonld(title, description, canonical, base_url, events),
        og_type="website",
    )


def render_event_page(
    ev: EventView,
    prev_ev: EventView | None,
    next_ev: EventView | None,
    base_url: str,
    pdf_url: str,
) -> str:
    page_rel = ev.page_rel
    root = relative_root(page_rel)
    canonical = base_url + page_rel
    month_name = MONTH_NAMES.get(ev.month, ev.month)
    title = f"{ev.headline} — {SITE_NAME}"
    description = truncate_words(ev.summary, 160)
    cat_label = CATEGORY_LABELS.get(ev.category, ev.category)

    parts: list[str] = ["<main>"]
    parts.append(
        f'<nav class="breadcrumbs wrap" aria-label="Breadcrumb">'
        f'<a href="{root}index.html">Home</a><span class="sep">/</span>'
        f'<a href="{root}{ev.year}/index.html">{ev.year}</a><span class="sep">/</span>'
        f'<a href="{root}{ev.year}/{ev.month}/index.html">{esc(month_name)} '
        f'{ev.year}</a><span class="sep">/</span>'
        f"<span>{esc(ev.event_id)}</span></nav>"
    )
    parts.append('<article class="wrap">')
    parts.append('<header class="event-header">')
    parts.append('<p class="event-kicker">')
    parts.append(
        f'<span class="badge badge-label badge-{esc(ev.category.lower())}">'
        f"{esc(ev.category)} · {esc(cat_label)}</span>"
    )
    if ev.date.endswith("-00"):
        parts.append(f'<time>{esc(ev.date_display)}</time>')
    else:
        parts.append(
            f'<time datetime="{esc(ev.date)}">{esc(ev.date_display)}</time>'
        )
    parts.append(f'<span>{esc(ev.event_id)}</span>')
    parts.append("</p>")
    parts.append(f"<h1>{esc(ev.headline)}</h1>")
    parts.append('<dl class="meta-bar">')
    meta_pairs = [
        ("Event ID", ev.event_id),
        ("Date", ev.date_display),
        ("Category", f"{cat_label} ({ev.category})"),
        ("Entities", ev.entities),
        ("Region / Scope", ev.region_scope),
        ("Verification Level", ev.verification_level),
    ]
    for label, value in meta_pairs:
        if not value:
            continue
        parts.append(f"<div><dt>{esc(label)}</dt><dd>{esc(value)}</dd></div>")
    parts.append("</dl>")
    parts.append('<p class="event-actions">')
    parts.append(
        f'<a class="btn" href="{esc(ev.github_url)}" target="_blank" '
        'rel="noopener noreferrer">View Markdown on GitHub</a>'
    )
    if ev.source_url:
        parts.append(
            f'<a class="btn" href="{esc(ev.source_url)}" target="_blank" '
            'rel="noopener noreferrer">Primary Source</a>'
        )
    parts.append(
        f'<a class="btn btn-star" href="{esc(REPO_URL)}" target="_blank" '
        'rel="noopener noreferrer">★ Star on GitHub</a>'
    )
    parts.append("</p>")
    parts.append("</header>")
    parts.append(f'<div class="prose">\n{ev.body_html}\n</div>')
    parts.append("</article>")

    pager: list[str] = []
    if prev_ev is not None:
        pager.append(
            f'<a class="prev" href="{root}{prev_ev.page_rel}">← {esc(prev_ev.headline)}</a>'
        )
    else:
        pager.append("<span></span>")
    if next_ev is not None:
        pager.append(
            f'<a class="next" href="{root}{next_ev.page_rel}">{esc(next_ev.headline)} →</a>'
        )
    else:
        pager.append(
            f'<a class="next" href="{root}{ev.year}/{ev.month}/index.html">'
            f"All {esc(month_name)} {ev.year} events →</a>"
        )
    parts.append(f'<nav class="pager wrap" aria-label="Pagination">{"".join(pager)}</nav>')
    parts.append("</main>")

    return render_page(
        page_rel=page_rel,
        base_url=base_url,
        title=title,
        description=description,
        canonical=canonical,
        pdf_url=pdf_url,
        body="\n".join(parts),
        jsonld=event_jsonld(ev, canonical, base_url),
        og_type="article",
        body_class="event-page",
    )


# ---------------------------------------------------------------------------
# Site assembly
# ---------------------------------------------------------------------------


def prepare_out(out: Path, root: Path) -> None:
    """Create a clean output directory, refusing unsafe targets."""
    out = out.resolve()
    root = root.resolve()
    if out == root or root.is_relative_to(out) or (out / ".git").exists():
        raise SystemExit(f"Refusing to use unsafe output directory: {out}")
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def build_robots(base_url: str) -> str:
    return (
        "User-agent: *\n"
        "Allow: /\n"
        "\n"
        f"Sitemap: {base_url}sitemap.xml\n"
    )


def build_sitemap(entries: list[tuple[str, str]]) -> str:
    """Serialize (loc, lastmod) pairs into a sitemap XML document."""
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for loc, lastmod in entries:
        lines.append("  <url>")
        lines.append(f"    <loc>{esc(loc)}</loc>")
        lines.append(f"    <lastmod>{esc(lastmod)}</lastmod>")
        lines.append("  </url>")
    lines.append("</urlset>")
    lines.append("")
    return "\n".join(lines)


def build_jsonl(events: list[EventView], base_url: str) -> str:
    lines: list[str] = []
    for ev in events:
        record = {
            "event_id": ev.event_id,
            "date": ev.date,
            "date_display": ev.date_display,
            "year": ev.year,
            "month": ev.month,
            "category": ev.category,
            "category_label": CATEGORY_LABELS.get(ev.category, ev.category),
            "entities": ev.entities,
            "region_scope": ev.region_scope,
            "verification_level": ev.verification_level,
            "headline": ev.headline,
            "summary": ev.summary,
            "path": ev.rel_path,
            "url": base_url + ev.page_rel,
            "github_url": ev.github_url,
            "sources": list(ev.sources),
        }
        lines.append(json.dumps(record, ensure_ascii=False, separators=(",", ":")))
    return "\n".join(lines) + "\n"


def discover_previews(root: Path) -> list[tuple[str, str]]:
    preview_dir = root / "assets" / "previews"
    if not preview_dir.is_dir():
        return []
    previews: list[tuple[str, str]] = []
    for path in sorted(preview_dir.glob("*.png")):
        caption = PREVIEW_CAPTIONS.get(path.name, path.stem.replace("-", " "))
        previews.append((path.name, caption))
    return previews


def build_site(root: Path, out: Path, base_url: str) -> dict[str, object]:
    """Build the complete static site into out and return build statistics."""
    if not base_url.endswith("/"):
        base_url += "/"
    payload, events = load_events(root)
    reports = payload.get("annual_reports", [])
    pdf_url = str(reports[0]["download_url"]) if reports else f"{REPO_URL}/releases/latest"
    previews = discover_previews(root)

    prepare_out(out, root)

    pages: dict[str, str] = {}
    pages["index.html"] = render_home_page(payload, events, previews, base_url, pdf_url)

    events_by_year: dict[str, list[EventView]] = {}
    events_by_month: dict[tuple[str, str], list[EventView]] = {}
    for ev in events:
        events_by_year.setdefault(ev.year, []).append(ev)
        events_by_month.setdefault((ev.year, ev.month), []).append(ev)

    for year in ("2026", "2027"):
        year_events = events_by_year.get(year, [])
        if year == "2026":
            pages[f"{year}/index.html"] = render_year_page(
                payload, year, year_events, base_url, pdf_url
            )
        else:
            pages[f"{year}/index.html"] = render_rolling_page(
                year, year_events, base_url, pdf_url
            )

    for month in MONTH_NAMES:
        month_events = events_by_month.get(("2026", month), [])
        pages[f"2026/{month}/index.html"] = render_month_page(
            "2026", month, month_events, base_url, pdf_url
        )

    for (year, month), month_events in sorted(events_by_month.items()):
        for pos, ev in enumerate(month_events):
            prev_ev = month_events[pos - 1] if pos > 0 else None
            next_ev = month_events[pos + 1] if pos + 1 < len(month_events) else None
            pages[ev.page_rel] = render_event_page(
                ev, prev_ev, next_ev, base_url, pdf_url
            )

    for page_rel, content in pages.items():
        write_text(out / page_rel, content)

    # Static assets and machine-readable mirrors
    asset_dir = Path(__file__).resolve().parent / "site_assets"
    for name in ("site.css", "site.js"):
        source = asset_dir / name
        if not source.is_file():
            raise SystemExit(f"Missing site asset: {source}")
        target = out / "assets" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)

    social_source = root / SOCIAL_IMAGE_REL
    if not social_source.is_file():
        raise SystemExit(f"Missing social preview image: {social_source}")
    social_target = out / SOCIAL_IMAGE_REL
    social_target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(social_source, social_target)

    preview_dir = root / "assets" / "previews"
    if preview_dir.is_dir():
        target_dir = out / "assets" / "previews"
        target_dir.mkdir(parents=True, exist_ok=True)
        for png in sorted(preview_dir.glob("*.png")):
            shutil.copyfile(png, target_dir / png.name)

    for rel in ("llms.txt", "data/index.json"):
        source = root / rel
        if source.is_file():
            target = out / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)

    write_text(out / "data" / "events-2026.jsonl", build_jsonl(events, base_url))

    # Optional webmaster verification files (flat copy to site root)
    verify_dir = root / "webmaster-verify"
    copied_verify: list[str] = []
    if verify_dir.is_dir():
        for candidate in sorted(verify_dir.iterdir()):
            if candidate.is_file() and candidate.suffix.lower() in (".html", ".txt"):
                shutil.copyfile(candidate, out / candidate.name)
                copied_verify.append(candidate.name)

    # robots.txt and sitemap.xml
    write_text(out / "robots.txt", build_robots(base_url))

    latest_overall = max((ev.lastmod for ev in events), default="2026-12-31")
    sitemap_entries: list[tuple[str, str]] = [(base_url, latest_overall)]
    sitemap_entries.append((base_url + "2026/index.html", latest_overall))
    for month in MONTH_NAMES:
        month_events = events_by_month.get(("2026", month), [])
        lastmod = max((ev.lastmod for ev in month_events), default=latest_overall)
        sitemap_entries.append((base_url + f"2026/{month}/index.html", lastmod))
    sitemap_entries.append((base_url + "2027/index.html", latest_overall))
    for ev in events:
        sitemap_entries.append((base_url + ev.page_rel, ev.lastmod))
    write_text(out / "sitemap.xml", build_sitemap(sitemap_entries))

    return {
        "base_url": base_url,
        "root": root,
        "out": out,
        "pages": pages,
        "events": events,
        "sitemap_entries": sitemap_entries,
        "pdf_url": pdf_url,
        "verify_files": copied_verify,
        "previews": previews,
    }


# ---------------------------------------------------------------------------
# Self-checks (--check)
# ---------------------------------------------------------------------------


def dir_size(path: Path) -> int:
    return sum(p.stat().st_size for p in path.rglob("*") if p.is_file())


def human_size(num_bytes: int) -> str:
    value = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB"):
        if value < 1024 or unit == "GB":
            return f"{value:.1f} {unit}" if unit != "B" else f"{int(value)} B"
        value /= 1024
    return f"{value:.1f} GB"


def check_site(build: dict[str, object]) -> list[str]:
    """Validate the generated site: pages, links, JSON-LD, sitemap, hygiene."""
    out: Path = build["out"]  # type: ignore[assignment]
    base_url: str = build["base_url"]  # type: ignore[assignment]
    pages: dict[str, str] = build["pages"]  # type: ignore[assignment]
    events: list[EventView] = build["events"]  # type: ignore[assignment]
    sitemap_entries: list[tuple[str, str]] = build["sitemap_entries"]  # type: ignore[assignment]
    errors: list[str] = []

    verify_files = set(build.get("verify_files", []))  # type: ignore[arg-type]
    html_files = sorted(
        p
        for p in out.rglob("*.html")
        if not (p.parent == out and p.name in verify_files)
    )
    expected_event_pages = {ev.page_rel for ev in events}
    actual_event_pages = {
        p.relative_to(out).as_posix()
        for p in html_files
        if p.relative_to(out).as_posix().startswith("events/")
    }
    missing_events = sorted(expected_event_pages - actual_event_pages)
    extra_events = sorted(actual_event_pages - expected_event_pages)
    if missing_events:
        errors.append(f"Missing event pages ({len(missing_events)}): {missing_events[:5]}")
    if extra_events:
        errors.append(f"Unexpected event pages ({len(extra_events)}): {extra_events[:5]}")
    expected_total = 1 + 1 + 12 + 1 + len(events)
    if len(html_files) != expected_total:
        errors.append(
            f"HTML page count {len(html_files)} != expected {expected_total}"
        )

    # Sitemap completeness
    sitemap_path = out / "sitemap.xml"
    if not sitemap_path.is_file():
        errors.append("sitemap.xml missing")
    else:
        try:
            tree = ET.parse(sitemap_path)
        except ET.ParseError as exc:
            errors.append(f"sitemap.xml is not valid XML: {exc}")
        else:
            ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
            locs = [node.text or "" for node in tree.getroot().findall("sm:url/sm:loc", ns)]
            expected_locs = {loc for loc, _ in sitemap_entries}
            if set(locs) != expected_locs:
                errors.append(
                    f"sitemap.xml URL set mismatch: {len(locs)} found vs "
                    f"{len(expected_locs)} expected"
                )
            if len(locs) != len(set(locs)):
                errors.append("sitemap.xml contains duplicate URLs")
            for loc in locs:
                if not loc.startswith(base_url):
                    errors.append(f"sitemap.xml URL outside base URL: {loc}")
                    continue
                rel = loc[len(base_url):] or "index.html"
                if not (out / rel).is_file():
                    errors.append(f"sitemap.xml URL has no matching file: {loc}")
            for ev in events:
                if base_url + ev.page_rel not in set(locs):
                    errors.append(f"sitemap.xml missing event URL: {ev.page_rel}")
                    break

    # robots.txt
    robots_path = out / "robots.txt"
    if not robots_path.is_file():
        errors.append("robots.txt missing")
    else:
        robots_text = robots_path.read_text(encoding="utf-8")
        if f"Sitemap: {base_url}sitemap.xml" not in robots_text:
            errors.append("robots.txt missing Sitemap directive")
        if "User-agent: *" not in robots_text or "Allow: /" not in robots_text:
            errors.append("robots.txt missing User-agent/Allow rules")

    # Mirrors
    for rel in ("data/index.json", "data/events-2026.jsonl", "llms.txt"):
        if not (out / rel).is_file():
            errors.append(f"Missing mirror file: {rel}")
    jsonl_path = out / "data" / "events-2026.jsonl"
    if jsonl_path.is_file():
        jsonl_lines = [
            line for line in jsonl_path.read_text(encoding="utf-8").splitlines() if line
        ]
        if len(jsonl_lines) != len(events):
            errors.append(
                f"events-2026.jsonl has {len(jsonl_lines)} lines, expected {len(events)}"
            )
        for idx, line in enumerate(jsonl_lines):
            try:
                json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"events-2026.jsonl line {idx + 1} invalid JSON: {exc}")
                break
    root: Path = build["root"]  # type: ignore[assignment]
    for rel in ("data/index.json", "llms.txt"):
        source = root / rel
        copy = out / rel
        if source.is_file() and copy.is_file() and copy.read_bytes() != source.read_bytes():
            errors.append(f"Mirror file out of sync with repository: {rel}")

    # Social preview image must exist in the build and be byte-identical to source
    social_source = root / SOCIAL_IMAGE_REL
    social_out = out / SOCIAL_IMAGE_REL
    if not social_out.is_file():
        errors.append(f"Missing generated social preview image: {SOCIAL_IMAGE_REL}")
    elif not social_source.is_file():
        errors.append(f"Missing repository social preview image: {SOCIAL_IMAGE_REL}")
    elif social_out.read_bytes() != social_source.read_bytes():
        errors.append(
            "Generated social preview image is not byte-identical to repository source"
        )

    social_url = base_url + SOCIAL_IMAGE_REL
    required_social_meta = (
        f'<meta property="og:image" content="{esc(social_url)}">',
        f'<meta property="og:image:type" content="{esc(SOCIAL_IMAGE_TYPE)}">',
        f'<meta property="og:image:width" content="{SOCIAL_IMAGE_WIDTH}">',
        f'<meta property="og:image:height" content="{SOCIAL_IMAGE_HEIGHT}">',
        f'<meta property="og:image:alt" content="{esc(SOCIAL_IMAGE_ALT)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="twitter:title"',
        '<meta name="twitter:description"',
        f'<meta name="twitter:image" content="{esc(social_url)}">',
        f'<meta name="twitter:image:alt" content="{esc(SOCIAL_IMAGE_ALT)}">',
    )

    # Per-page checks: metadata, JSON-LD, internal links
    dataset_checked = 0
    article_checked = 0
    for html_path in html_files:
        rel = html_path.relative_to(out).as_posix()
        content = html_path.read_text(encoding="utf-8")
        if "<title>" not in content:
            errors.append(f"{rel}: missing <title>")
        if 'rel="canonical"' not in content:
            errors.append(f"{rel}: missing canonical link")
        if 'name="description"' not in content:
            errors.append(f"{rel}: missing meta description")
        for og in ("og:title", "og:description", "og:type", "og:url"):
            if f'property="{og}"' not in content:
                errors.append(f"{rel}: missing {og}")
        for meta_tag in required_social_meta:
            if meta_tag not in content:
                errors.append(f"{rel}: missing social metadata tag {meta_tag}")

        blocks = JSONLD_RE.findall(content)
        if not blocks:
            errors.append(f"{rel}: missing JSON-LD block")
        parsed: list[dict[str, object]] = []
        for block in blocks:
            try:
                obj = json.loads(block)
            except json.JSONDecodeError as exc:
                errors.append(f"{rel}: invalid JSON-LD ({exc})")
                continue
            if not isinstance(obj, dict) or "@context" not in obj or "@type" not in obj:
                errors.append(f"{rel}: JSON-LD missing @context/@type")
                continue
            parsed.append(obj)

        if rel == "index.html":
            datasets = [o for o in parsed if o.get("@type") == "Dataset"]
            if not datasets:
                errors.append("index.html: missing Schema.org Dataset JSON-LD")
            else:
                ds = datasets[0]
                for key in (
                    "name",
                    "description",
                    "url",
                    "license",
                    "creator",
                    "temporalCoverage",
                    "keywords",
                    "distribution",
                    "image",
                ):
                    if key not in ds or not ds[key]:
                        errors.append(f"index.html Dataset JSON-LD missing '{key}'")
                if ds.get("image") != social_url:
                    errors.append(
                        f"index.html Dataset JSON-LD image is not {social_url}"
                    )
                dist = ds.get("distribution")
                if isinstance(dist, list):
                    urls = {str(item.get("contentUrl", "")) for item in dist if isinstance(item, dict)}
                    for required in (
                        base_url + "data/index.json",
                        base_url + "data/events-2026.jsonl",
                        str(build["pdf_url"]),
                    ):
                        if required not in urls:
                            errors.append(
                                f"index.html Dataset distribution missing {required}"
                            )
                if not str(ds.get("license", "")).startswith(LICENSE_URL):
                    errors.append("index.html Dataset license is not CC BY 4.0 URL")
                dataset_checked += 1
        elif rel.startswith("events/"):
            articles = [o for o in parsed if o.get("@type") in ("Article", "NewsArticle", "WebPage")]
            if not articles:
                errors.append(f"{rel}: missing Article JSON-LD")
            else:
                art = articles[0]
                for key in ("headline", "datePublished", "url", "image"):
                    if not art.get(key):
                        errors.append(f"{rel}: Article JSON-LD missing '{key}'")
                if art.get("image") != social_url:
                    errors.append(
                        f"{rel}: Article JSON-LD image is not {social_url}"
                    )
                article_checked += 1
        else:
            collections = [o for o in parsed if o.get("@type") in ("CollectionPage", "WebPage")]
            if not collections:
                errors.append(f"{rel}: missing CollectionPage/WebPage JSON-LD")
            elif collections[0].get("image") != social_url:
                errors.append(
                    f"{rel}: CollectionPage JSON-LD image is not {social_url}"
                )

        # Internal link check
        page_dir = html_path.parent
        for target in HREF_RE.findall(content):
            target = html.unescape(target).strip()
            if not target or target.startswith("#"):
                continue
            if target.startswith(("mailto:", "tel:", "data:", "javascript:")):
                continue
            if target.startswith(base_url):
                path_part = target[len(base_url):].split("#", 1)[0].split("?", 1)[0]
                candidate = out / path_part if path_part else out / "index.html"
                if not candidate.exists():
                    errors.append(f"{rel}: internal absolute link missing: {target}")
                continue
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                if not target.startswith(("http://", "https://")):
                    errors.append(f"{rel}: disallowed link scheme: {target}")
                continue
            path_part = target.split("#", 1)[0].split("?", 1)[0]
            if not path_part:
                continue
            candidate = (page_dir / path_part).resolve()
            try:
                candidate.relative_to(out.resolve())
            except ValueError:
                errors.append(f"{rel}: internal link escapes site root: {target}")
                continue
            if not candidate.exists():
                errors.append(f"{rel}: broken internal link: {target}")

    # Hygiene scan over generated text files
    scanned = 0
    for path in sorted(out.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        rel = path.relative_to(out).as_posix()
        if rel == "data/index.json" or rel == "llms.txt":
            # Mirrors are validated by validate_chronicle.py; still scan them.
            pass
        text = path.read_text(encoding="utf-8", errors="replace")
        scanned += 1
        for label, pattern in FORBIDDEN_PATTERNS:
            match = pattern.search(text)
            if match:
                errors.append(
                    f"{rel}: hygiene violation — {label} ({match.group(0)!r})"
                )

    if dataset_checked != 1:
        errors.append(f"Expected 1 Dataset JSON-LD on homepage, found {dataset_checked}")
    if article_checked != len(events):
        errors.append(
            f"Expected {len(events)} event Article JSON-LD blocks, found {article_checked}"
        )

    build["scanned_text_files"] = scanned
    return errors


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    default_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(
        description="Build the AI Industry Timeline static search portal."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=default_root,
        help="Repository root directory (defaults to parent of scripts/).",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("site"),
        help="Output directory for the generated site (default: site/).",
    )
    parser.add_argument(
        "--base-url",
        default=DEFAULT_BASE_URL,
        help=f"Canonical site base URL (default: {DEFAULT_BASE_URL}).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Run internal link, JSON-LD, sitemap, and hygiene self-checks after building.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    root = args.root.resolve()
    out = args.out if args.out.is_absolute() else (Path.cwd() / args.out)
    base_url = args.base_url
    if not base_url.endswith("/"):
        base_url += "/"

    build = build_site(root, out, base_url)
    pages: dict[str, str] = build["pages"]  # type: ignore[assignment]
    events: list[EventView] = build["events"]  # type: ignore[assignment]
    sitemap_entries: list[tuple[str, str]] = build["sitemap_entries"]  # type: ignore[assignment]

    print(f"Static site built at {out}")
    print(
        f"  HTML pages: {len(pages)} "
        f"(1 home + 1 annual + 12 monthly + 1 rolling + {len(events)} events)"
    )
    print(f"  Sitemap URLs: {len(sitemap_entries)}")
    print(f"  Output size: {human_size(dir_size(out))}")
    if build["verify_files"]:
        print(f"  Webmaster verification files copied: {', '.join(build['verify_files'])}")

    if args.check:
        errors = check_site(build)
        if errors:
            print(f"Self-checks FAILED with {len(errors)} error(s):", file=sys.stderr)
            for err in errors:
                print(f"  - {err}", file=sys.stderr)
            return 1
        print(
            f"Self-checks PASSED: {len(pages)} pages, {len(sitemap_entries)} sitemap URLs, "
            f"JSON-LD valid on every page, 0 broken internal links, "
            f"{build.get('scanned_text_files', 0)} text files scanned clean."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
