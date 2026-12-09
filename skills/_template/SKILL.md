---
name: skill-name-slug
description: >
  One-to-two sentence trigger description explaining WHEN an AI agent should
  load this skill and WHAT concrete design, CSS, UI, or frontend tasks it covers.
---

# <Skill Display Name>

> **Progressive Disclosure Rule:** Keep this `SKILL.md` lean and scannable.
> Put detailed patterns, code recipes, and lookup tables inside `references/*.md`
> so agents only load the specific reference file needed for the current task.

## When to Use This Skill
- Describe the exact user intents, UI components, or engineering tasks that should activate this skill.
- List key technologies, CSS properties, or design patterns covered.

## How to Apply
1. Identify the matching category in the routing table below.
2. Read **only** the relevant file(s) in `references/` before writing code.
3. Prefer native CSS/HTML solutions where browser support fits the project's target browsers; add `@supports` fallbacks for experimental features.
4. Keep implementations accessible (semantic HTML, keyboard navigation, `prefers-reduced-motion`).

## Category Routing Table

| Category | Reference File | Patterns | Typical Triggers |
| :--- | :--- | :---: | :--- |
| Example Category | `references/example-category.md` | 0 | Describe when to load this reference |

## Maintenance & Updates
- Update `CHANGELOG.md` with a timestamped entry whenever patterns are added, revised, or removed.
- Keep `SKILL.md` counts synchronized with `references/*.md`.
