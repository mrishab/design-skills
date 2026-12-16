# Changelog — `ania-kubow-shorts`

All notable additions and sync updates to the **Code with Ania Kubów — Frontend & Design Shorts Skill** are documented here in reverse chronological order.

## [2026-12-15] — Sync Update (`#440`–`#443`) & Standalone Skills Extraction

Synced **4** new actionable Shorts (`#440`–`#443`) from the live Google Sheet (bringing totals to **443** cataloged / **322** actionable):

| # | Title | Category | Code & Style Keywords | Source |
| :---: | :--- | :--- | :--- | :--- |
| 440 | This 3D Product Spin? (CSS Tutorial) | CSS Animation & Effects | `steps()`, scroll-driven animation, horizontal sprite strip, `overflow: hidden` | [Watch Short](https://www.youtube.com/shorts/fnVmxvD5ul0) |
| 441 | Must do this with Glass Sliders! (CSS Tutorial) | CSS Styling & Utilities | `:root` CSS custom property (`0`–`1`), `calc()`, `backdrop-filter: blur()`, white tint alpha, `<input type="range">` | [Watch Short](https://www.youtube.com/shorts/0XnsUTG2IT4) |
| 442 | New Confetti Buttons! (CSS Tutorial) | CSS Animation & Effects | CSS `random()`, `:checked`, `translate`, `rotate`, zero-JS confetti burst | [Watch Short](https://www.youtube.com/shorts/4gzPdLP3GLI) |
| 443 | Video Text? (CSS Tutorial) | CSS Animation & Effects | `mix-blend-mode: multiply`, `transform: scale()`, `transform-origin`, scroll-driven animation | [Watch Short](https://www.youtube.com/shorts/QYcBFpxk_Bg) |

- **Updated references:** `references/css-animations-effects.md` (+3, now 49), `references/css-styling-utilities.md` (+1, now 28).
- **Extracted standalone recipe skills:** `skills/scroll-driven-css/`, `skills/modern-css-surfaces/`, and `skills/zero-js-micro-interactions/`.
- **Skipped / failed:** 0.

## [2026-12-09] — Repository Initialization (`design-skills`)

- Migrated the curated skill library into the reusable `design-skills` Git repository structure (`skills/ania-kubow-shorts/`).
- Added authoritative CSV snapshot (`data/ania-kubow-shorts.csv`) containing **439** cataloged Shorts (**318** actionable patterns marked `apply: true`, **121** excluded/unavailable marked `apply: false`).
- Generated `SKILL.md` and all 9 category reference files under `skills/ania-kubow-shorts/references/` via `scripts/sync_sheet_to_skills.py`.
- Added root `README.md`, `AGENT.md`, reusable `skills/_template/SKILL.md`, and `.github/workflows/sync-ania-kubow-skills.yml`.

## [2026-12-06 19:23 PST] — Weekly Update (`#437`–`#439`)

Added **3** new actionable Shorts (bringing totals to **439** cataloged / **318** actionable):

| # | Title | Category | Code & Style Keywords | Source |
| :---: | :--- | :--- | :--- | :--- |
| 437 | New Gradient Borders? (CSS Tutorial) | CSS Animation & Effects | `background-clip: border-area`, `conic-gradient()`, `@property`, `border-box` | [Watch Short](https://www.youtube.com/shorts/KKcBxqhimM4) |
| 438 | Apple’s color picker? Use ONe image! (Product color picker tutorial) | CSS UI Component | `mix-blend-mode: color`, CSS `mask`, `:has(:checked)`, CSS custom properties | [Watch Short](https://www.youtube.com/shorts/XzpFTYvHJ28) |
| 439 | Apples Scroll Text Highlight is Easy to Make! (CSS Tutorial) | CSS Animation & Effects | `background-clip: text`, inline `<span>` ribbon, scroll-driven `background-size` | [Watch Short](https://www.youtube.com/shorts/vvIk0RMghco) |

- **Updated references:** `references/css-animations-effects.md` (+2), `references/css-ui-components.md` (+1).
- **Skipped / failed:** 0.

## [2026-11-28 23:04 PST] — Initial Library Release (`#001`–`#436`)

- Cataloged initial batch of **436** YouTube Shorts from [Code with Ania Kubów](https://www.youtube.com/@aniakubow/shorts) via Gemini Notebooks (Part 1 `#001`–`#300`, Part 2 `#301`–`#436`).
- Extracted transcript-grounded `What`, `How`, `When to Use`, `Category`, `Code & Style Keywords`, and `Agent Skill Routing` fields into the master Google Sheet.
- Curated **315** initial actionable patterns (`apply: true`) across 9 category reference files and excluded **121** non-actionable, minimal-audio, or failed-ingestion Shorts (`apply: false`).
