---
name: scroll-driven-css
description: >
  Pure-CSS scroll-driven hero reveals, video-text zoom knockouts, 3D sprite-strip
  product spin flipbooks, and scroll-linked text highlights. Use when building
  scroll-interactive landing pages, product showcases, or editorial text reveals
  without JavaScript scroll listeners, 3D engines, or canvas scrubbing.
---

# Scroll-Driven CSS Reveals & 3D Flipbooks

> **Progressive Disclosure Rule:** Use this router to pick the exact scroll pattern,
> then read `references/recipes.md` for copy-pasteable HTML/CSS implementations,
> `@supports` guards, and `prefers-reduced-motion` fallbacks.

## When to Use This Skill
- Creating hero sections that zoom through giant headline text directly into a fullscreen background video (`mix-blend-mode: multiply` + scroll scale).
- Building reversible 3D product spins on scroll using a horizontal sprite strip and `steps()` timing instead of WebGL/3D models or video scrubbing.
- Implementing Apple-style scroll-driven inline text highlight ribbons (`background-clip: text` + `background-size`).
- Pairing scroll progress (`animation-timeline: scroll()`, `animation-timeline: view()`) with sticky viewports and smooth reverse scrolling.

## Pattern Routing Table

| Pattern | Core CSS Primitives | Reference Section | Source Short |
| :--- | :--- | :--- | :--- |
| **Zoom-Through Video Text Knockout** | `mix-blend-mode: multiply`, `transform: scale()`, `transform-origin`, `animation-timeline: scroll()` | `references/recipes.md#1-zoom-through-video-text-knockout` | [#443 Video Text? (CSS Tutorial)](https://www.youtube.com/shorts/QYcBFpxk_Bg) |
| **3D Product Spin Flipbook (36-Frame Sprite)** | `steps(36)`, `overflow: hidden`, horizontal sprite strip, `animation-timeline: scroll()` | `references/recipes.md#2-3d-product-spin-flipbook` | [#440 This 3D Product Spin? (CSS Tutorial)](https://www.youtube.com/shorts/fnVmxvD5ul0) |
| **Scroll-Driven Inline Text Highlight** | `background-clip: text`, inline `<span>` ribbon, `background-size`, `animation-timeline: view()` | `references/recipes.md#3-scroll-driven-inline-text-highlight` | [#439 Apples Scroll Text Highlight is Easy to Make!](https://www.youtube.com/shorts/vvIk0RMghco) |

## Guardrails
- **Browser Support:** `animation-timeline: scroll()` and `view()` are supported in modern Chromium and Safari, with partial/flag support in Firefox. Always wrap scroll-driven keyframes in `@supports (animation-timeline: scroll())` and provide a clean static final state as the baseline.
- **Reduced Motion:** Wrap all scroll-driven zoom/spin motion in `@media (prefers-reduced-motion: no-preference)`.
- **Performance:** Animate `transform` (for video-text zoom and sprite translation) rather than `width`/`left` to stay on the compositor thread.
