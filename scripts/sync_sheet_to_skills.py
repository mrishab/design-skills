#!/usr/bin/env python3
"""Sync the Code with Ania Kubów YouTube Shorts library CSV into Agent Skill files.

Generates:
  - skills/ania-kubow-shorts/SKILL.md
  - skills/ania-kubow-shorts/references/<category>.md

Usage:
  python3 scripts/sync_sheet_to_skills.py --csv data/ania-kubow-shorts.csv
  python3 scripts/sync_sheet_to_skills.py --url "<GOOGLE_SHEET_CSV_URL>" --save-csv data/ania-kubow-shorts.csv
"""

from __future__ import annotations

import argparse
import csv
import io
import re
import sys
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CSV = REPO_ROOT / "data" / "ania-kubow-shorts.csv"
SKILL_DIR = REPO_ROOT / "skills" / "ania-kubow-shorts"
REFS_DIR = SKILL_DIR / "references"

SHEET_URL = "https://docs.google.com/spreadsheets/d/19Ze0yKYnEidDa2MRuI_9DY4GaDDnCKZvve6muJogP4w/edit"

# Ordered canonical categories: (Category Name, reference filename, short trigger summary)
CATEGORY_CONFIG: List[Tuple[str, str, str]] = [
    (
        "CSS UI Component",
        "css-ui-components.md",
        "Building interactive UI controls, color pickers, modals, accordions, tooltips, toggles, popovers, and zero-JS widgets",
    ),
    (
        "CSS Animation & Effects",
        "css-animations-effects.md",
        "Creating scroll-driven animations, animated gradient borders, hover/reveal effects, transitions, and motion polish",
    ),
    (
        "CSS Layout & Responsive",
        "css-layout-responsive.md",
        "Designing responsive grids, masonry layouts, anchor positioning, container queries, subgrid, and alignment patterns",
    ),
    (
        "CSS Styling & Utilities",
        "css-styling-utilities.md",
        "Applying modern CSS functions, theming (`light-dark()`), color contrast, typography, custom properties, and utility tricks",
    ),
    (
        "HTML & Media",
        "html-media.md",
        "Using semantic HTML elements, native `<dialog>`/`<details>`, forms, SVG/canvas tricks, and accessible media patterns",
    ),
    (
        "JavaScript & Web APIs",
        "javascript-web-apis.md",
        "Implementing browser APIs, DOM/observer helpers, modern JS utilities, state helpers, and interactive client behavior",
    ),
    (
        "APIs & Integrations",
        "apis-integrations.md",
        "Connecting external APIs, databases, auth, webhooks, payments, and backend/full-stack service integrations",
    ),
    (
        "AI & Agents",
        "ai-agents.md",
        "Building LLM workflows, AI coding agent patterns, MCP integrations, prompt/tool pipelines, and AI-powered app features",
    ),
    (
        "Dev Tools, Security & Productivity",
        "dev-tools-productivity.md",
        "Improving SEO, performance, DevTools debugging, CLI/Git workflows, security hygiene, and developer productivity",
    ),
]


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return f"{slug}.md" if slug else "misc.md"


def escape_cell(value: str) -> str:
    """Clean and escape a string for safe single-line Markdown table rendering."""
    cleaned = " ".join((value or "").replace("\r", " ").replace("\n", " ").split())
    return cleaned.replace("|", "\\|")


def parse_trigger(routing: str, when_to_use: str) -> str:
    """Extract the trigger phrase from Agent Skill Routing, falling back to When to Use."""
    match = re.search(r"trigger:\s*([^|]+)", routing or "", flags=re.IGNORECASE)
    if match:
        trigger = match.group(1).strip()
        if trigger:
            return trigger
    return (when_to_use or "").strip()


def load_csv_text(csv_path: Path | None, url: str | None, save_csv: Path | None) -> str:
    if url:
        with urllib.request.urlopen(url, timeout=30) as resp:
            raw = resp.read().decode("utf-8-sig")
        if save_csv:
            save_csv.parent.mkdir(parents=True, exist_ok=True)
            save_csv.write_text(raw, encoding="utf-8")
        return raw
    if csv_path is None or not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")
    return csv_path.read_text(encoding="utf-8-sig")


def build_reference_markdown(
    category: str,
    trigger_summary: str,
    rows: List[Dict[str, str]],
) -> str:
    lines = [
        f"# {category}",
        "",
        f"> **Use this reference when:** {trigger_summary}.",
        f"> **Actionable patterns:** {len(rows)} (from [Code with Ania Kubów — YouTube Shorts Skills Library]({SHEET_URL}))",
        "",
        "| # | Keywords | Trigger (When & Where) | Implementation (How) | Source |",
        "| :---: | :--- | :--- | :--- | :--- |",
    ]
    for row in rows:
        num = escape_cell(row.get("#", ""))
        title = escape_cell(row.get("Title", "Short"))
        url = (row.get("URL") or "").strip()
        keywords = escape_cell(row.get("Code & Style Keywords", ""))
        trigger = escape_cell(
            parse_trigger(row.get("Agent Skill Routing", ""), row.get("When to Use", ""))
        )
        how = escape_cell(row.get("How", ""))
        what = escape_cell(row.get("What", ""))
        impl = how if how else what
        source_link = f"[{title}]({url})" if url else title
        lines.append(f"| {num} | {keywords} | {trigger} | {impl} | {source_link} |")
    lines.append("")
    return "\n".join(lines)


def build_skill_markdown(
    total_rows: int,
    actionable_count: int,
    skipped_count: int,
    category_counts: List[Tuple[str, str, int, str]],
    latest_batch: str,
) -> str:
    rows_md = "\n".join(
        f"| {cat} | `references/{filename}` | {count} | {summary} |"
        for cat, filename, count, summary in category_counts
    )
    return f"""---
name: ania-kubow-shorts
description: >
  Practical modern CSS, UI components, scroll-driven animations, responsive layout,
  HTML/JS Web APIs, AI/agent workflows, and frontend developer techniques curated
  from Code with Ania Kubów YouTube Shorts. Use when building UI components,
  styling/animating web interfaces, or applying modern zero-JS CSS and web platform patterns.
---

# Code with Ania Kubów — Frontend & Design Shorts Skill

> **Library Snapshot:** **{actionable_count}** actionable patterns curated from **{total_rows}** cataloged Shorts ({skipped_count} non-actionable/unavailable Shorts excluded).
> **Latest Batch:** `{latest_batch}` · **Master Sheet:** [Code with Ania Kubów — YouTube Shorts Skills Library]({SHEET_URL})

## Progressive Disclosure Workflow

Do **not** load all reference files at once. Follow this two-tier lookup:

1. **Match the task** to 1–2 categories in the routing table below.
2. **Read only the matching `references/*.md` file(s)** and scan the `Keywords` and `Trigger (When & Where)` columns to pick the exact pattern(s) to apply.
3. **Verify browser support before shipping** cutting-edge CSS (see guardrails below).

## Category Routing Table

| Category | Reference File | Patterns | Typical Triggers |
| :--- | :--- | :---: | :--- |
{rows_md}

## Implementation Guardrails

- **Progressive Enhancement & Fallbacks:** Several patterns use cutting-edge CSS features (`animation-timeline`, CSS Anchor Positioning, `background-clip: border-area`, `light-dark()`, `contrast-color()`, `sibling-index()`, `superellipse()`, `grid-template-rows: masonry`, `:has()`). Wrap experimental properties in `@supports (...)` and provide a clean baseline fallback unless the user targets only modern Chromium/Safari.
- **Accessibility First:** Honor `prefers-reduced-motion: reduce` for scroll-driven and keyframe animations, preserve keyboard focus states, and keep semantic HTML structure (`<button>`, `<dialog>`, `<details>`, `<label>`).
- **Prefer Zero-JS When Simpler:** Favor native CSS/HTML patterns (`:has()`, Popover API, `<dialog>`, scroll-driven animations) over custom JavaScript when browser support meets the project's requirements.

## Updating This Skill

Regenerate `SKILL.md` and `references/*.md` from the local snapshot or live Google Sheet CSV:

```bash
python3 scripts/sync_sheet_to_skills.py --csv data/ania-kubow-shorts.csv
```

See `CHANGELOG.md` for timestamped additions from each weekly sync.
"""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Sync Ania Kubów Shorts CSV into skills/ania-kubow-shorts/"
    )
    parser.add_argument(
        "--csv",
        type=Path,
        default=DEFAULT_CSV,
        help="Path to local CSV export (default: data/ania-kubow-shorts.csv)",
    )
    parser.add_argument(
        "--url",
        type=str,
        default=None,
        help="Optional live Google Sheet CSV export URL (overrides --csv)",
    )
    parser.add_argument(
        "--save-csv",
        type=Path,
        default=None,
        help="When using --url, also save the fetched CSV to this path",
    )
    args = parser.parse_args()

    csv_text = load_csv_text(args.csv, args.url, args.save_csv)
    reader = csv.DictReader(io.StringIO(csv_text))
    rows = list(reader)

    grouped: Dict[str, List[Dict[str, str]]] = defaultdict(list)
    actionable_count = 0
    skipped_count = 0
    batches: List[str] = []

    for row in rows:
        batch = (row.get("Batch") or "").strip()
        for date_str in re.findall(r"\d{4}-\d{2}-\d{2}", batch):
            batches.append(date_str)
        routing = (row.get("Agent Skill Routing") or "").strip().lower()
        if routing.startswith("apply: true"):
            cat = (row.get("Category") or "").strip() or "Dev Tools, Security & Productivity"
            grouped[cat].append(row)
            actionable_count += 1
        else:
            skipped_count += 1

    latest_batch = max(batches) if batches else datetime.now(timezone.utc).strftime("%Y-%m-%d")

    REFS_DIR.mkdir(parents=True, exist_ok=True)

    category_counts: List[Tuple[str, str, int, str]] = []
    seen_categories = set()

    for cat, filename, summary in CATEGORY_CONFIG:
        seen_categories.add(cat)
        cat_rows = grouped.get(cat, [])
        ref_path = REFS_DIR / filename
        ref_path.write_text(
            build_reference_markdown(cat, summary, cat_rows),
            encoding="utf-8",
        )
        category_counts.append((cat, filename, len(cat_rows), summary))

    # Handle any unexpected new categories gracefully
    for cat in sorted(grouped.keys()):
        if cat not in seen_categories:
            filename = slugify(cat)
            summary = f"Patterns categorized under {cat}"
            ref_path = REFS_DIR / filename
            ref_path.write_text(
                build_reference_markdown(cat, summary, grouped[cat]),
                encoding="utf-8",
            )
            category_counts.append((cat, filename, len(grouped[cat]), summary))

    skill_md = build_skill_markdown(
        total_rows=len(rows),
        actionable_count=actionable_count,
        skipped_count=skipped_count,
        category_counts=category_counts,
        latest_batch=latest_batch,
    )
    (SKILL_DIR / "SKILL.md").write_text(skill_md, encoding="utf-8")

    print(
        f"Synced {len(rows)} total rows -> {actionable_count} actionable patterns "
        f"({skipped_count} skipped) across {len(category_counts)} reference files."
    )
    for cat, filename, count, _ in category_counts:
        print(f"  - {cat}: {count} -> references/{filename}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
