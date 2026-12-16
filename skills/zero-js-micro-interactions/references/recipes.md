# Zero-JS Micro-Interactions — Production Recipes

Copy-pasteable recipes distilled from Code with Ania Kubów Shorts (`#442`, `#002`, `#003`).

---

## 1. CSS `random()` Confetti Burst Button
**Source:** [#442 — New Confetti Buttons! (CSS Tutorial)](https://www.youtube.com/shorts/4gzPdLP3GLI)

**How it works:** Stack 12 tiny invisible squares in the center of a `<label>` containing a checkbox. When `:checked`, a single CSS rule bursts each piece outward with `random()` X/Y `translate` offsets, a `random()` `rotate`, and an opacity fade-out—generating a fresh burst every reload in Chrome/Safari, with a deterministic `nth-child` fallback for Firefox.

```html
<label class="confetti-btn">
  <input type="checkbox" class="sr-only" />
  <span class="btn-label">Like</span>
  <span class="confetti-layer" aria-hidden="true">
    <i></i><i></i><i></i><i></i><i></i><i></i>
    <i></i><i></i><i></i><i></i><i></i><i></i>
  </span>
</label>
```

```css
.confetti-btn {
  position: relative;
  display: inline-flex;
  align-items: center;
  padding: 0.7rem 1.4rem;
  border-radius: 999px;
  background: #111827;
  color: #fff;
  font-weight: 600;
  cursor: pointer;
  user-select: none;
}

.confetti-btn:has(input:focus-visible) {
  outline: 2px solid #38bdf8;
  outline-offset: 3px;
}

.confetti-layer {
  position: absolute;
  inset: 0;
  pointer-events: none;
}

.confetti-layer i {
  position: absolute;
  top: 50%;
  left: 50%;
  width: 7px;
  height: 7px;
  border-radius: 2px;
  background: #f59e0b;
  opacity: 0;
  translate: -50% -50%;
}

.confetti-layer i:nth-child(3n)   { background: #ec4899; }
.confetti-layer i:nth-child(3n+1) { background: #38bdf8; }
.confetti-layer i:nth-child(3n+2) { background: #22c55e; }

/* Deterministic fallback coordinates for browsers without CSS random() (e.g., Firefox) */
.confetti-layer i:nth-child(1)  { --dx: -54px; --dy: -48px; --rot: 110deg; }
.confetti-layer i:nth-child(2)  { --dx:  46px; --dy: -56px; --rot: -95deg; }
.confetti-layer i:nth-child(3)  { --dx: -68px; --dy:  12px; --rot: 140deg; }
.confetti-layer i:nth-child(4)  { --dx:  64px; --dy:  18px; --rot: -130deg; }
.confetti-layer i:nth-child(5)  { --dx: -36px; --dy:  52px; --rot: 85deg; }
.confetti-layer i:nth-child(6)  { --dx:  38px; --dy:  48px; --rot: -75deg; }
.confetti-layer i:nth-child(7)  { --dx:   0px; --dy: -64px; --rot: 180deg; }
.confetti-layer i:nth-child(8)  { --dx: -48px; --dy: -18px; --rot: -155deg; }
.confetti-layer i:nth-child(9)  { --dx:  52px; --dy: -22px; --rot: 125deg; }
.confetti-layer i:nth-child(10) { --dx: -18px; --dy:  60px; --rot: -110deg; }
.confetti-layer i:nth-child(11) { --dx:  20px; --dy: -58px; --rot: 95deg; }
.confetti-layer i:nth-child(12) { --dx:  10px; --dy:  56px; --rot: -160deg; }

@media (prefers-reduced-motion: no-preference) {
  .confetti-btn:has(input:checked) .confetti-layer i {
    animation: confetti-pop 650ms cubic-bezier(0.16, 1, 0.3, 1) forwards;
  }

  /* Native CSS random() in Chrome & Safari: unique burst per element & reload */
  @supports (translate: random(-70px, 70px) random(-70px, 70px)) {
    .confetti-btn:has(input:checked) .confetti-layer i {
      --dx: random(-72px, 72px);
      --dy: random(-72px, 72px);
      --rot: random(-220deg, 220deg);
    }
  }
}

@keyframes confetti-pop {
  0%   { opacity: 1; translate: -50% -50%; rotate: 0deg; scale: 1; }
  75%  { opacity: 1; }
  100% { opacity: 0; translate: calc(-50% + var(--dx)) calc(-50% + var(--dy)); rotate: var(--rot); scale: 0.6; }
}
```

---

## 2. Self-Ticking SVG Checkbox
**Source:** [#002 — Self-ticking Checkboxes CSS Tutorial](https://www.youtube.com/shorts/f9dwY5G9a6g)

```css
.tick-path {
  fill: none;
  stroke: #fff;
  stroke-width: 2.5;
  stroke-linecap: round;
  stroke-linejoin: round;
  stroke-dasharray: 24;
  stroke-dashoffset: 24;
  transition: stroke-dashoffset 220ms ease-out;
}

input:checked + .checkbox-box .tick-path {
  stroke-dashoffset: 0;
}
```

---

## 3. Connected Segmented Pill Buttons
**Source:** [#003 — New Connected Buttons? (CSS Tutorial)](https://www.youtube.com/shorts/IqeftfMr5m4)

```css
.connected-group {
  display: inline-flex;
  gap: 2px;
}

.connected-group label {
  padding: 0.55rem 1.1rem;
  border-radius: 8px;
  background: #e5e7eb;
  cursor: pointer;
  transition: border-radius 220ms cubic-bezier(0.34, 1.56, 0.64, 1), background-color 180ms ease;
}

.connected-group label:first-child { border-radius: 999px 8px 8px 999px; }
.connected-group label:last-child  { border-radius: 8px 999px 999px 8px; }
.connected-group label:active      { border-radius: 4px; }
.connected-group label:has(:checked) {
  border-radius: 999px;
  background: #2563eb;
  color: #fff;
}
```
