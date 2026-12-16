---
name: ania-kubow-shorts
description: >
  Practical modern CSS, UI components, scroll-driven animations, responsive layout,
  HTML/JS Web APIs, AI/agent workflows, and frontend developer techniques curated
  from Code with Ania Kubów YouTube Shorts. Use when building UI components,
  styling/animating web interfaces, or applying modern zero-JS CSS and web platform patterns.
---

# Code with Ania Kubów — Frontend & Design Shorts Skill

> **Library Snapshot:** **322** actionable patterns curated from **443** cataloged Shorts (121 non-actionable/unavailable Shorts excluded).
> **Latest Batch:** `2026-12-15` · **Master Sheet:** [Code with Ania Kubów — YouTube Shorts Skills Library](https://docs.google.com/spreadsheets/d/19Ze0yKYnEidDa2MRuI_9DY4GaDDnCKZvve6muJogP4w/edit)

## Progressive Disclosure Workflow

Do **not** load all reference files at once. Follow this two-tier lookup:

1. **Match the task** to 1–2 categories in the routing table below.
2. **Read only the matching `references/*.md` file(s)** and scan the `Keywords` and `Trigger (When & Where)` columns to pick the exact pattern(s) to apply.
3. **Verify browser support before shipping** cutting-edge CSS (see guardrails below).

## Category Routing Table

| Category | Reference File | Patterns | Typical Triggers |
| :--- | :--- | :---: | :--- |
| CSS UI Component | `references/css-ui-components.md` | 20 | Building interactive UI controls, color pickers, modals, accordions, tooltips, toggles, popovers, and zero-JS widgets |
| CSS Animation & Effects | `references/css-animations-effects.md` | 49 | Creating scroll-driven animations, animated gradient borders, hover/reveal effects, transitions, and motion polish |
| CSS Layout & Responsive | `references/css-layout-responsive.md` | 18 | Designing responsive grids, masonry layouts, anchor positioning, container queries, subgrid, and alignment patterns |
| CSS Styling & Utilities | `references/css-styling-utilities.md` | 28 | Applying modern CSS functions, theming (`light-dark()`), color contrast, typography, custom properties, and utility tricks |
| HTML & Media | `references/html-media.md` | 27 | Using semantic HTML elements, native `<dialog>`/`<details>`, forms, SVG/canvas tricks, and accessible media patterns |
| JavaScript & Web APIs | `references/javascript-web-apis.md` | 30 | Implementing browser APIs, DOM/observer helpers, modern JS utilities, state helpers, and interactive client behavior |
| APIs & Integrations | `references/apis-integrations.md` | 31 | Connecting external APIs, databases, auth, webhooks, payments, and backend/full-stack service integrations |
| AI & Agents | `references/ai-agents.md` | 58 | Building LLM workflows, AI coding agent patterns, MCP integrations, prompt/tool pipelines, and AI-powered app features |
| Dev Tools, Security & Productivity | `references/dev-tools-productivity.md` | 61 | Improving SEO, performance, DevTools debugging, CLI/Git workflows, security hygiene, and developer productivity |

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
