# Scroll-Driven CSS — Production Recipes

Copy-pasteable, progressive-enhancement recipes distilled from Code with Ania Kubów Shorts (`#439`, `#440`, `#443`).

---

## 1. Zoom-Through Video Text Knockout
**Source:** [#443 — Video Text? (CSS Tutorial)](https://www.youtube.com/shorts/QYcBFpxk_Bg)

**How it works:** Play a `<video>` fullscreen underneath a solid black overlay sheet containing huge white headline text with `mix-blend-mode: multiply`. Multiplying by black hides the video; multiplying by white reveals the video cleanly inside the letterforms. Scrolling scales the overlay up (~60×) toward a chosen letter gap (`transform-origin`) until the gap fills the entire viewport.

```html
<section class="video-zoom-track">
  <div class="video-zoom-stage">
    <video class="video-zoom-bg" autoplay muted loop playsinline src="hero.mp4"></video>
    <div class="video-zoom-mask" aria-label="Launch">
      <h1>LAUNCH</h1>
    </div>
  </div>
</section>
```

```css
.video-zoom-track {
  position: relative;
  height: 280vh;
}

.video-zoom-stage {
  position: sticky;
  top: 0;
  height: 100dvh;
  overflow: hidden;
}

.video-zoom-bg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.video-zoom-mask {
  position: absolute;
  inset: 0;
  display: grid;
  place-items: center;
  background: #000;
  color: #fff;
  mix-blend-mode: multiply;
  /* Aim transform-origin at the open counter/gap of a central letter (e.g., A or U) */
  transform-origin: 50% 52%;
}

.video-zoom-mask h1 {
  margin: 0;
  font-size: clamp(4rem, 18vw, 16rem);
  font-weight: 900;
  letter-spacing: -0.04em;
  line-height: 0.9;
}

@supports (animation-timeline: scroll()) {
  @media (prefers-reduced-motion: no-preference) {
    .video-zoom-mask {
      animation: zoom-through-text linear both;
      animation-timeline: scroll(root block);
      animation-range: 0% 70%;
    }
  }
}

@keyframes zoom-through-text {
  from { transform: scale(1); }
  to   { transform: scale(60); }
}
```

---

## 2. 3D Product Spin Flipbook
**Source:** [#440 — This 3D Product Spin? (CSS Tutorial)](https://www.youtube.com/shorts/fnVmxvD5ul0)

**How it works:** Arrange 36 product photos (each rotated 10°) side by side in one horizontal sprite strip. Show the strip through a viewport window exactly one frame wide (`overflow: hidden`) and slide it on scroll using `steps(35, end)` so the browser jumps one complete frame at a time and smoothly reverses when scrolling up.

```html
<section class="spin-track">
  <div class="spin-stage">
    <div class="spin-window" role="img" aria-label="360-degree product preview">
      <div class="spin-strip"></div>
    </div>
  </div>
</section>
```

```css
.spin-track {
  height: 300vh;
}

.spin-stage {
  position: sticky;
  top: 0;
  height: 100dvh;
  display: grid;
  place-items: center;
}

.spin-window {
  --frame-size: min(420px, 85vw);
  --frames: 36;
  width: var(--frame-size);
  aspect-ratio: 1;
  overflow: hidden;
}

.spin-strip {
  width: calc(var(--frame-size) * var(--frames));
  height: 100%;
  background: url("product-36-frames.webp") left center / 100% 100% no-repeat;
  will-change: transform;
}

@supports (animation-timeline: scroll()) {
  @media (prefers-reduced-motion: no-preference) {
    .spin-strip {
      animation: product-flipbook steps(35, end) both;
      animation-timeline: scroll(root block);
      animation-range: 0% 80%;
    }
  }
}

@keyframes product-flipbook {
  from { transform: translateX(0); }
  to   { transform: translateX(calc(-1 * var(--frame-size) * (var(--frames) - 1))); }
}
```

---

## 3. Scroll-Driven Inline Text Highlight
**Source:** [#439 — Apples Scroll Text Highlight is Easy to Make! (CSS Tutorial)](https://www.youtube.com/shorts/vvIk0RMghco)

**How it works:** Wrap editorial text in an inline `<span>` with a two-tone linear gradient clipped to text (`background-clip: text`), and animate `background-size` from `0% 100%` to `100% 100%` as the block enters the viewport.

```css
.scroll-highlight {
  color: rgba(255, 255, 255, 0.22);
  background-image: linear-gradient(#fff, #fff);
  background-repeat: no-repeat;
  background-size: 100% 100%;
  -webkit-background-clip: text;
  background-clip: text;
}

@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .scroll-highlight {
      background-size: 0% 100%;
      animation: fill-text-ribbon linear both;
      animation-timeline: view();
      animation-range: entry 20% cover 55%;
    }
  }
}

@keyframes fill-text-ribbon {
  to { background-size: 100% 100%; }
}
```
