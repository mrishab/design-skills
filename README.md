# design-skills

A reusable library of **Agent Skills** for modern CSS, UI components, animations, responsive layouts, and frontend engineering — structured with **two-tier progressive disclosure** so AI coding agents load only the exact patterns needed for a task.

## Available Skills

| Skill | Location | Actionable Patterns | Focus |
| :--- | :--- | :---: | :--- |
| **Ania Kubów Shorts** | [`skills/ania-kubow-shorts/SKILL.md`](skills/ania-kubow-shorts/SKILL.md) | **318** (from 439 Shorts) | Modern CSS UI components, scroll-driven animations, responsive layout, HTML/JS Web APIs, AI/agent workflows, and dev tools |

### `ania-kubow-shorts` Category Breakdown

| Category | Reference File | Patterns |
| :--- | :--- | :---: |
| CSS UI Component | [`css-ui-components.md`](skills/ania-kubow-shorts/references/css-ui-components.md) | 20 |
| CSS Animation & Effects | [`css-animations-effects.md`](skills/ania-kubow-shorts/references/css-animations-effects.md) | 46 |
| CSS Layout & Responsive | [`css-layout-responsive.md`](skills/ania-kubow-shorts/references/css-layout-responsive.md) | 18 |
| CSS Styling & Utilities | [`css-styling-utilities.md`](skills/ania-kubow-shorts/references/css-styling-utilities.md) | 27 |
| HTML & Media | [`html-media.md`](skills/ania-kubow-shorts/references/html-media.md) | 27 |
| JavaScript & Web APIs | [`javascript-web-apis.md`](skills/ania-kubow-shorts/references/javascript-web-apis.md) | 30 |
| APIs & Integrations | [`apis-integrations.md`](skills/ania-kubow-shorts/references/apis-integrations.md) | 31 |
| AI & Agents | [`ai-agents.md`](skills/ania-kubow-shorts/references/ai-agents.md) | 58 |
| Dev Tools, Security & Productivity | [`dev-tools-productivity.md`](skills/ania-kubow-shorts/references/dev-tools-productivity.md) | 61 |

## Repository Structure

```text
design-skills/
├── AGENT.md                                    # Agent operating instructions & guardrails
├── README.md                                   # Repository documentation
├── data/
│   └── ania-kubow-shorts.csv                   # Snapshot of master Google Sheet (439 rows)
├── scripts/
│   └── sync_sheet_to_skills.py                 # Regenerates SKILL.md + references/*.md from CSV
├── .github/workflows/
│   └── sync-ania-kubow-skills.yml              # Weekly Sunday automated PR workflow
└── skills/
    ├── _template/
    │   └── SKILL.md                            # Starter template for adding new skills
    └── ania-kubow-shorts/
        ├── SKILL.md                            # Tier-1 router & guardrails
        ├── CHANGELOG.md                        # Timestamped update history
        └── references/                         # Tier-2 category reference tables (9 files)
```

## Quickstart for AI Agents

Point your AI coding agent (Gemini, Claude Code, Cursor, Codex, etc.) at [`AGENT.md`](AGENT.md) or load any skill folder under `skills/`:

1. The agent reads `skills/<skill-name>/SKILL.md` first (Tier 1) to route the task.
2. It opens **only** the matching `references/*.md` file(s) (Tier 2) to apply concrete CSS/HTML/JS patterns without bloating its context window.

## Syncing Weekly Updates

The `ania-kubow-shorts` skill is backed by the live [Code with Ania Kubów — YouTube Shorts Skills Library](https://docs.google.com/spreadsheets/d/19Ze0yKYnEidDa2MRuI_9DY4GaDDnCKZvve6muJogP4w/edit) Google Sheet.

### Local Regeneration
```bash
python3 scripts/sync_sheet_to_skills.py --csv data/ania-kubow-shorts.csv
```

### Live Google Sheet Sync
```bash
python3 scripts/sync_sheet_to_skills.py \
  --url "<PUBLISHED_SHEET_CSV_URL>" \
  --save-csv data/ania-kubow-shorts.csv
```

### Automated Weekly PRs (GitHub Actions)
Add a repository secret named `ANIA_KUBOW_SHEET_CSV_URL` pointing to the published CSV export URL of the `Skills Library` tab. Every Sunday at `20:00 UTC` (or on manual `workflow_dispatch`), `.github/workflows/sync-ania-kubow-skills.yml` regenerates the skill files and opens a Pull Request if new patterns were added.

## Adding New Skills

1. Copy `skills/_template/SKILL.md` into `skills/<your-skill-name>/SKILL.md`.
2. Add category or topic reference tables under `skills/<your-skill-name>/references/`.
3. Add a `CHANGELOG.md` and register the skill in the **Available Skills** table above.
4. Follow the conventions in [`AGENT.md`](AGENT.md).
