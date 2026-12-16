---
name: zero-js-micro-interactions
description: >
  Zero-JavaScript CSS micro-interactions including native CSS random() confetti
  burst buttons, connected segmented pill buttons, and self-ticking SVG
  checkboxes. Use when adding tactile feedback to likes, toggles, checkboxes,
  and segmented controls without shipping animation libraries or JS event loops.
---

# Zero-JS CSS Micro-Interactions & Confetti

> **Progressive Disclosure Rule:** Pick the interaction pattern below, then open
> `references/recipes.md` for complete HTML/CSS recipes and browser fallbacks.

## When to Use This Skill
- Creating zero-JavaScript confetti or particle burst buttons on click/like using CSS `random()` and `:checked`.
- Upgrading native `<input type="checkbox">` elements with self-drawing SVG checkmarks (`stroke-dasharray` / `stroke-dashoffset`).
- Building Material-style connected segmented button groups where the active item morphs smoothly into a pill via `:has(:checked)` and `:active`.

## Pattern Routing Table

| Pattern | Core CSS Primitives | Reference Section | Source Short |
| :--- | :--- | :--- | :--- |
| **CSS `random()` Confetti Burst Button** | `random()`, `:checked`, `translate`, `rotate`, opacity fade-out | `references/recipes.md#1-css-random-confetti-burst-button` | [#442 New Confetti Buttons! (CSS Tutorial)](https://www.youtube.com/shorts/4gzPdLP3GLI) |
| **Self-Ticking SVG Checkbox** | `stroke-dasharray`, `stroke-dashoffset`, `:checked`, SVG `<path>` | `references/recipes.md#2-self-ticking-svg-checkbox` | [#002 Self-ticking Checkboxes CSS Tutorial](https://www.youtube.com/shorts/f9dwY5G9a6g) |
| **Connected Segmented Pill Buttons** | `:has(:checked)`, `:active`, `border-radius` spring transition | `references/recipes.md#3-connected-segmented-pill-buttons` | [#003 New Connected Buttons? (CSS Tutorial)](https://www.youtube.com/shorts/IqeftfMr5m4) |

## Guardrails
- **Browser Support for CSS `random()`:** Currently supported in modern Chrome and Safari, not Firefox yet. Always provide a deterministic per-particle fallback (e.g., `--dx`/`--dy` custom properties per `nth-child`) before overriding with `@supports (translate: random(-60px, 60px))` so Firefox users still see a burst.
- **Accessibility:** Use real `<input type="checkbox">` or `<input type="radio">` inside `<label>` with visible `:focus-visible` outlines, and disable particle motion under `@media (prefers-reduced-motion: reduce)`.
