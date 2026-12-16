---
name: modern-css-surfaces
description: >
  Modern CSS surface, material, and product-theming patterns: iOS 27-style
  global frosted-glass sliders, single-image product color pickers, and animated
  gradient borders. Use when building glassmorphism controls, e-commerce colorway
  switchers, or animated glowing borders with minimal or zero JavaScript.
---

# Modern CSS Surfaces, Glass & Borders

> **Progressive Disclosure Rule:** Select the matching pattern from the table below,
> then open `references/recipes.md` for production CSS recipes, `@supports` checks,
> and fallback behavior.

## When to Use This Skill
- Building a global clear-to-frosted glass slider (iOS 27 style) that synchronizes blur and tint alpha across buttons, bars, and panels via a single `:root` custom property.
- Implementing an Apple-style product color picker using **one** grayscale/neutral product image, `mix-blend-mode: color`, a CSS mask, and `:has(:checked)`.
- Creating animated gradient borders around transparent or frosted cards using `background-clip: border-area`, `conic-gradient()`, and `@property`.

## Pattern Routing Table

| Pattern | Core CSS Primitives | Reference Section | Source Short |
| :--- | :--- | :--- | :--- |
| **Global Frosted-Glass Slider (iOS 27)** | `:root` custom property (`0`–`1`), `calc()`, `backdrop-filter: blur()`, `rgb(... / alpha)`, `<input type="range">` | `references/recipes.md#1-global-frosted-glass-slider` | [#441 Must do this with Glass Sliders!](https://www.youtube.com/shorts/0XnsUTG2IT4) |
| **Single-Image Product Color Picker** | `mix-blend-mode: color`, `mask-image`, `:has(:checked)`, CSS custom properties | `references/recipes.md#2-single-image-product-color-picker` | [#438 Apple’s color picker? Use ONe image!](https://www.youtube.com/shorts/XzpFTYvHJ28) |
| **Animated Gradient Borders (`border-area`)** | `background-clip: border-area`, `conic-gradient()`, `@property`, `border: ... solid transparent` | `references/recipes.md#3-animated-gradient-borders` | [#437 New Gradient Borders? (CSS Tutorial)](https://www.youtube.com/shorts/KKcBxqhimM4) |

## Guardrails
- **Never Hardcode Per-Element Glass Blur:** In multi-surface glass UIs, always derive both `blur()` and tint opacity from a single shared `:root` variable (`--glass: 0..1`) so every component stays synchronized.
- **Browser Support for `background-clip: border-area`:** Currently supported in Safari and newer Chromium builds. Provide a clean `border-color` or dual-layer `padding-box` / `border-box` fallback inside `@supports not (background-clip: border-area)`.
- **Backdrop-Filter Prefix:** Include `-webkit-backdrop-filter` alongside `backdrop-filter` for older Safari/iOS compatibility.
