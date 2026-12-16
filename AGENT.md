# AGENT.md — AI Coding Agent Guide for `design-skills`

This file tells AI coding agents (Gemini, Claude Code, Cursor, Codex, etc.) how to discover, load, apply, validate, and extend skills in this repository.

## 1. Repository Architecture

This repository follows the **two-tier progressive disclosure** Agent Skills pattern:

```text
design-skills/
├── AGENT.md                          # You are here — agent operating instructions
├── README.md                         # Human-facing overview & setup
├── data/
│   └── ania-kubow-shorts.csv         # Authoritative tabular snapshot (source of truth)
├── scripts/
│   └── sync_sheet_to_skills.py       # Deterministic generator: CSV -> SKILL.md + references/*.md
└── skills/
    ├── _template/
    │   └── SKILL.md                  # Starter template for creating new skills
    ├── scroll-driven-css/            # Focused skill: video-text zoom, 3D flipbooks, text ribbons
    ├── modern-css-surfaces/          # Focused skill: glass sliders, color pickers, gradient borders
    ├── zero-js-micro-interactions/   # Focused skill: CSS random() confetti, checkboxes, pills
    └── ania-kubow-shorts/            # Full catalog (322 actionable patterns across 9 categories)
        ├── SKILL.md                  # Tier 1: Lean router & guardrails (read this first)
        ├── CHANGELOG.md              # Timestamped history of pattern additions
        └── references/               # Tier 2: Category lookup tables (load on demand)
```

## 2. How to Use Skills During Coding Tasks

Follow this exact sequence to minimize context bloat and maximize precision:

1. **Discover (Tier 1):** Scan `skills/*/SKILL.md` frontmatter (`name` and `description`) to check whether any skill matches the user's task. Prefer focused recipe skills (`scroll-driven-css`, `modern-css-surfaces`, `zero-js-micro-interactions`) when they match directly, and fall back to `ania-kubow-shorts` for broader frontend/CSS lookups.
2. **Route (Tier 1):** Read the matching `skills/<skill-name>/SKILL.md` and consult its routing table.
3. **Load Selectively (Tier 2):** Read **only** the 1–2 `references/*.md` files relevant to the current task. Never dump all reference files into context at once.
4. **Apply & Adapt:** Match the user's prompt against the `Keywords` and `Trigger (When & Where)` columns, then adapt the pattern to the user's framework (plain CSS, Tailwind, React, Vue, Next.js, etc.) without copying arbitrary demo class names.
5. **Respect Exclusions:** Patterns marked `apply: false` in `data/*.csv` (career vlogs, news, showcases, unavailable transcripts) are intentionally excluded from `references/*.md`. Do not pull them into coding implementations.

## 3. Browser Support & Accessibility Guardrails

Many curated frontend patterns showcase bleeding-edge CSS and Web Platform APIs. Before generating production code from a skill reference:

- **Check experimental CSS features:** Wrap newer features in `@supports (...)` with a sensible fallback unless the user explicitly targets only the latest Chromium/Safari:
  - Scroll-driven animations (`animation-timeline`, `animation-range`)
  - Native CSS randomness (`random()` — supported in modern Chrome/Safari, not Firefox yet; provide deterministic `nth-child` fallback values)
  - CSS Anchor Positioning (`anchor-name`, `position-anchor`, `position-area`)
  - Border/shape & color functions (`background-clip: border-area`, `light-dark()`, `contrast-color()`, `superellipse()`, `corner-shape`)
  - Layout & indexing (`grid-template-rows: masonry`, `sibling-index()`, `sibling-count()`)
- **Honor reduced motion:** Wrap keyframe, particle, and scroll-driven animations in `@media (prefers-reduced-motion: no-preference)` or provide a `@media (prefers-reduced-motion: reduce)` override.
- **Keep markup semantic & accessible:** Prefer native `<button>`, `<dialog>`, `<details>`, `<label>`, and ARIA attributes over clickable `<div>` widgets.

## 4. How to Update an Existing Skill

For `ania-kubow-shorts`, never hand-edit generated pattern counts in `SKILL.md` or manually diverge `references/*.md` from the CSV without regenerating:

1. Update `data/ania-kubow-shorts.csv` (from the weekly Google Sheet export or `--url`).
2. Run the sync script from the repo root:
   ```bash
   python3 scripts/sync_sheet_to_skills.py --csv data/ania-kubow-shorts.csv
   ```
3. Prepend a timestamped entry to `skills/ania-kubow-shorts/CHANGELOG.md` listing new patterns and updated reference files.
4. Verify with `git diff --stat` that counts in `SKILL.md`, `references/*.md`, and `README.md` stay consistent.

## 5. How to Add a New Skill to This Repo

When asked to create a new design, CSS, UX, or frontend skill:

1. Copy `skills/_template/SKILL.md` to `skills/<new-skill-slug>/SKILL.md` (lowercase kebab-case).
2. Keep `SKILL.md` concise (frontmatter + when-to-use + pattern/category routing table + guardrails).
3. Put detailed patterns, runnable code recipes, and lookup tables inside `skills/<new-skill-slug>/references/<topic>.md`.
4. Add `skills/<new-skill-slug>/CHANGELOG.md` with an initial timestamped release entry.
5. Register the new skill in the **Available Skills** table in root `README.md`.
