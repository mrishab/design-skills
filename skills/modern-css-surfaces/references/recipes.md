# Modern CSS Surfaces — Production Recipes

Copy-pasteable recipes distilled from Code with Ania Kubów Shorts (`#437`, `#438`, `#441`).

---

## 1. Global Frosted-Glass Slider
**Source:** [#441 — Must do this with Glass Sliders! (CSS Tutorial)](https://www.youtube.com/shorts/0XnsUTG2IT4)

**How it works:** Store a single `--glass` value (`0` = clear glass, `1` = frosted/solid) on `:root`. Every glass button, bar, and panel computes both its `backdrop-filter: blur(...)` and its white tint alpha from `--glass`—nothing hardcodes its own blur. One line of JS syncs an `<input type="range">` into `--glass`.

```html
<label class="glass-control">
  <span>Glass Frost</span>
  <input id="glass-slider" type="range" min="0" max="1" step="0.01" value="0.5" />
</label>

<nav class="glass-surface">
  <button class="glass-surface">Home</button>
  <button class="glass-surface">Library</button>
</nav>
```

```css
:root {
  --glass: 0.5; /* 0 = clear, 1 = frosted solid */
}

.glass-surface {
  background: rgb(255 255 255 / calc(0.08 + var(--glass) * 0.72));
  -webkit-backdrop-filter: blur(calc(var(--glass) * 24px)) saturate(1.3);
  backdrop-filter: blur(calc(var(--glass) * 24px)) saturate(1.3);
  border: 1px solid rgb(255 255 255 / calc(0.18 + var(--glass) * 0.25));
}
```

```js
document.getElementById("glass-slider").addEventListener("input", (e) => {
  document.documentElement.style.setProperty("--glass", e.target.value);
});
```

---

## 2. Single-Image Product Color Picker
**Source:** [#438 — Apple’s color picker? Use ONe image! (Product color picker tutorial)](https://www.youtube.com/shorts/XzpFTYvHJ28)

**How it works:** Instead of shipping separate photos for every colorway, place a tint overlay masked to the recolorable product region over one neutral product photo and blend it with `mix-blend-mode: color` so shadows and highlights remain realistic. Use `:has(:checked)` on radio swatches to switch `--product-color` with zero JS.

```html
<div class="product-picker">
  <div class="product-stage">
    <img src="product-base.png" alt="Product" />
    <div class="product-tint" aria-hidden="true"></div>
  </div>
  <fieldset class="swatches" aria-label="Choose finish">
    <label><input type="radio" name="finish" value="silver" checked /> Silver</label>
    <label><input type="radio" name="finish" value="cobalt" /> Cobalt</label>
    <label><input type="radio" name="finish" value="sage" /> Sage</label>
  </fieldset>
</div>
```

```css
.product-picker {
  --product-color: #d8dce0;
}
.product-picker:has(input[value="cobalt"]:checked) { --product-color: #2c5aa0; }
.product-picker:has(input[value="sage"]:checked)   { --product-color: #6b8e78; }

.product-stage {
  position: relative;
  display: inline-block;
}

.product-stage img {
  display: block;
  width: 100%;
  height: auto;
}

.product-tint {
  position: absolute;
  inset: 0;
  background: var(--product-color);
  mix-blend-mode: color;
  -webkit-mask: url("product-mask.png") center / contain no-repeat;
  mask: url("product-mask.png") center / contain no-repeat;
  transition: background-color 220ms ease;
  pointer-events: none;
}
```

---

## 3. Animated Gradient Borders
**Source:** [#437 — New Gradient Borders? (CSS Tutorial)](https://www.youtube.com/shorts/KKcBxqhimM4)

**How it works:** Register an `<angle>` custom property via `@property`, apply a transparent border, and clip a `conic-gradient()` strictly to the border ring with `background-clip: border-area` so the interior stays genuinely transparent/frosted.

```css
@property --border-angle {
  syntax: "<angle>";
  inherits: false;
  initial-value: 0deg;
}

.gradient-border-card {
  border: 2px solid rgb(120 140 255 / 0.5); /* baseline fallback */
  border-radius: 16px;
  padding: 1.5rem;
}

@supports (background-clip: border-area) {
  .gradient-border-card {
    border: 2px solid transparent;
    background:
      conic-gradient(from var(--border-angle), #38bdf8, #a855f7, #ec4899, #38bdf8)
      border-box;
    background-clip: border-area;
  }

  @media (prefers-reduced-motion: no-preference) {
    .gradient-border-card {
      animation: spin-border 4s linear infinite;
    }
  }
}

@keyframes spin-border {
  to { --border-angle: 360deg; }
}
```
