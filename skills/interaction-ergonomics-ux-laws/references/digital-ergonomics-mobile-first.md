# Mobile-First Digital Ergonomics & Multi-Modal Input Engineering

This reference manual defines the anthropometric, biomechanical, visual, and multi-modal input standards required to engineer physically comfortable, low-error interfaces across smartphones, tablets, laptops, desktops, and 10-foot displays. All thresholds cite empirical observational studies and normative platform specifications.

---

## 1. Steven Hoober's Empirical Mobile Ergonomics Research

In *Designing Mobile Interfaces* (Hoober & Berkman, O'Reilly, 2011) and subsequent empirical observational studies conducted by 4ourth Mobile (observing 1,333+ people holding mobile devices in public spaces, published in UXmatters 2013 and refined in 2017), Steven Hoober established how humans physically hold and interact with touchscreen smartphones.

### 1.1 Empirical Smartphone Grip Breakdown

Observations of real-world device usage (walking, standing, seated in transit, resting) reveal three primary grip postures that users switch between dynamically every few seconds:

| Grip Posture | Empirical Share | Sub-Distribution & Biomechanics | Primary Interaction Surface |
| :--- | :---: | :--- | :--- |
| **One-Handed** | **49%** | **67% right thumb**, **33% left thumb**. Fingers wrap behind the chassis while the thumb sweeps an arc across the lower-to-middle screen. | Lower-center arc and center band; upper opposite corner requires destabilizing grip shift. |
| **Cradled** | **36%** | One hand supports the device like a tray; the opposite hand interacts (**72% index finger**, **28% thumb**). | Full viewport is reachable, though users still bias reading and tapping toward the center band. |
| **Two-Handed** | **15%** | Both hands hold the chassis (portrait or landscape); both thumbs interact simultaneously (typing, messaging, gaming). | Lower half and dual lateral arcs; upper-center band requires stretching both thumbs. |

**Architectural Consequence**: Because 49% of mobile interactions occur one-handed and 33% of one-handed users hold the phone in their left hand, primary controls MUST NOT assume right-handedness or two-handed cradling. Symmetrical bottom-anchored navigation serves both left-handed and right-handed one-handed users equally.

### 1.2 Thumb Zone Mapping

On modern `6.1"–6.9"` smartphones (`390×844` to `430×932` CSS px viewports), thumb reachability partitions the screen into three biomechanical zones:

```text
+---------------------------------------+
|  [HARD / "OW"]         [HARD / "OW"]  |  Top 20%: Rare settings, destructive
|   Top-Left               Top-Right    |  actions, passive status / title bar
+---------------------------------------+
|                                       |
|        [STRETCH / READING BAND]       |  Middle 50%: Hoober Center-Out
|      Primary reading & tap focus      |  precision zone (~7mm accuracy)
|         (Scroll content here)         |
+---------------------------------------+
|     [NATURAL / COMFORTABLE ARC]       |  Bottom 30%: Primary CTAs, Bottom
|  [Home]  [Search]  [Orders]  [Menu]   |  Tab Bar, Bottom Sheets, Compose
+---------------------------------------+
|      === Home Indicator Safe Area === |  env(safe-area-inset-bottom)
+---------------------------------------+
```

| Reachability Zone | Physical Effort | Approved UI Controls | Prohibited UI Controls |
| :--- | :--- | :--- | :--- |
| **Natural / Comfortable Arc** (Lower 30%, centered) | Zero grip shift; relaxed thumb joint rotation. | Bottom Tab Bar (3–5 top-level destinations), primary sticky CTA, bottom sheet action lists, chat composer. | Irreversible destructive actions (without confirmation) that could be triggered accidentally by palm or thumb rests. |
| **Stretch Zone** (Mid-upper band & opposite lower corner) | Moderate thumb extension or minor finger shift. | Secondary filters, contextual toolbar actions, search bar trigger, pull-to-refresh. | High-frequency core navigation items required on every screen. |
| **Hard-to-Reach ("Ow") Corners** (Top-left & top-right) | Forces grip destabilization, pinky-shelf strain, or second-hand recruitment. | Non-interactive page titles, passive status indicators, rare account settings, destructive delete/logout triggers. | Primary navigation menus ("hamburger" in top-left corner), primary creation buttons, frequent back/next controls. |

### 1.3 Hoober's Center-Out Precision Model (2017 Refinement)

Hoober's 2017 follow-up research demonstrated a critical refinement to naive bottom-only thumb-zone diagrams: **users do not keep their hand frozen at the bottom of the phone**. Instead, users continuously shift their grip and scroll content to bring both reading lines and tap targets into the **center 50% of the viewport**.

- **Reading Comfort Band**: 75% of mobile users read primarily within the middle third of the screen, scrolling text upward before engaging with inline links or buttons.
- **Empirical Touch Accuracy Gradient**:
  - **Center 50% of viewport**: Highest biomechanical accuracy — target hit dispersion is **~7 mm** (~44 CSS px).
  - **Screen edges and corners**: Lowest biomechanical accuracy — target hit dispersion widens to **~12 mm** (~72 CSS px) due to bezel collision, thumb angle distortion, and grip instability.
- **Engineering Rule**: Place dense interactive lists, inline card actions, and form inputs so they scroll naturally through the center 50% band. Keep edge-mounted controls (bottom tab bar items, corner close icons) generously sized (`>= 48×48 CSS px`) to compensate for reduced edge precision.

---

## 2. Interactive Target Size & Spacing Standards

Human touch precision is bounded by fingertip anthropometry, not display pixel density. The MIT Touch Lab (Dandekar, Raju & Srinivasan, 2003) measured average adult index fingertip width at `16–20 mm` (`45–57 px`) and thumb pad width at `25 mm` (`72 px`), establishing a minimum functional contact area of `~9–10 mm` (consistent with ISO 9241-9 / ISO 9241-411) to keep error rates below 1%.

### 2.1 Exact Cross-Platform Target Size Specification Table

| Standard / Platform | Minimum Target Size | Recommended Touch Size | Physical Equivalence | Scope & Normative Exceptions |
| :--- | :--- | :--- | :--- | :--- |
| **WCAG 2.2 SC 2.5.8 (Level AA)** | **`24×24 CSS px`** | `44×44 CSS px` | ~3.8 mm floor | **Hard accessibility release gate.** Allows undersized targets ONLY under 5 explicit exceptions: **Spacing** (a 24px diameter circle centered on the target bounding box intersects no other target and no other undersized target's 24px circle), **Equivalent** (an alternative control >= 24px exists on the same page), **Inline** (text links within a sentence/paragraph), **User Agent Control** (unmodified native browser controls), and **Essential** (legal/map pin geometry). |
| **WCAG 2.2 SC 2.5.5 (Level AAA)** | **`44×44 CSS px`** | `48×48 CSS px` | ~7.0 mm | Enhanced accessibility target for motor-impaired users, tremor accommodation, and mobile-first touch flows. |
| **Apple HIG (iOS / iPadOS)** | **`44×44 pt`** | `44×44 pt` | ~7.0 mm | Mandatory minimum hit region for all tappable controls in SwiftUI/UIKit and iOS Safari web apps. |
| **Google Material Design 3** | **`48×48 dp`** | `48×48 dp` | ~9.0 mm | Aligns with MIT Touch Lab / ISO 9241-9 finger pad width; applies even when the visible icon is `24×24 dp`. |
| **Microsoft Fluent / Windows** | **`40×40 epx`** | `44×44 epx` | ~7.5 mm | Effective pixels (`epx`) minimum for touch-capable Windows controls (`32×32 epx` permitted only for compact mouse-only desktop toolbars). |

### 2.2 Inter-Target Spacing & CSS Hit-Box Expansion

Even when individual targets meet `44×44 px`, zero-gap adjacency causes frequent fat-finger mis-taps—especially when a primary action sits next to a destructive action.

- **Minimum Inter-Target Gap**: Enforce **`>= 8px`** of non-interactive dead space between adjacent interactive hit boxes (`gap: 8px` or `0.5rem`). Increase to **`>= 16px`** between constructive ("Save") and destructive ("Delete") buttons.
- **Visual Icon vs. Interactive Hit Box Decoupling**: Designers often specify crisp `20×20 px` or `24×24 px` icons for visual balance. Never shrink the clickable `<button>` bounding box to `20×20 px`. Instead, expand the hit box to `44–48 px` using a transparent CSS pseudo-element (`::after`) so visual layout geometry remains compact while the touch area satisfies Apple HIG and Material 3.

### 2.3 Production CSS & TypeScript Hit-Box Expansion Pattern

```css
/* Crisp 24px visual icon with guaranteed 48x48px touch hit-box */
.icon-action {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 24px;
  height: 24px;
  padding: 0;
  border: 0;
  background: transparent;
  cursor: pointer;
  touch-action: manipulation; /* Eliminates 300ms double-tap zoom delay */
}

/* Transparent pseudo-element expands interactive area to 44x44px (24 + 10 + 10) */
.icon-action::after {
  content: '';
  position: absolute;
  inset: -10px;
  border-radius: 50%;
}

/* On coarse-pointer touch devices, expand further to 48x48px (24 + 12 + 12) */
@media (pointer: coarse) {
  .icon-action::after {
    inset: -12px;
  }
}

/* Enforce >= 8px gap between expanded hit-boxes in horizontal toolbars */
.icon-toolbar {
  display: flex;
  align-items: center;
  gap: 32px; /* 32px visual gap - (12px + 12px) inset overlap = 8px clean dead zone */
}
```

```ts
/**
 * Deterministic WCAG 2.2 SC 2.5.8 Target Size & Spacing Validator.
 * Verifies every interactive element either meets 24x24px (or 44x44px strict)
 * or satisfies the 24px spacing circle rule.
 */
export interface TargetAuditResult {
  element: Element;
  width: number;
  height: number;
  passesAA: boolean;
  passesTouch44: boolean;
  violationReason?: string;
}

export function auditInteractiveTargets(
  root: ParentNode = document,
  selector = 'a[href], button, input, select, textarea, [role="button"], [tabindex="0"]',
): TargetAuditResult[] {
  const nodes = Array.from(root.querySelectorAll(selector));
  const rects = nodes.map((el) => ({ el, rect: el.getBoundingClientRect() }));

  return rects.map(({ el, rect }) => {
    const passesTouch44 = rect.width >= 44 && rect.height >= 44;
    if (rect.width >= 24 && rect.height >= 24) {
      return { element: el, width: rect.width, height: rect.height, passesAA: true, passesTouch44 };
    }

    // Check 24px spacing circle exception (12px radius from center)
    const cx = rect.left + rect.width / 2;
    const cy = rect.top + rect.height / 2;
    const collides = rects.some((other) => {
      if (other.el === el) return false;
      const ox = Math.max(other.rect.left, Math.min(cx, other.rect.right));
      const oy = Math.max(other.rect.top, Math.min(cy, other.rect.bottom));
      const distance = Math.hypot(cx - ox, cy - oy);
      return distance < 12;
    });

    return {
      element: el,
      width: rect.width,
      height: rect.height,
      passesAA: !collides,
      passesTouch44: false,
      violationReason: collides
        ? `Target is ${Math.round(rect.width)}x${Math.round(rect.height)}px and intersects a neighbor within 24px diameter.`
        : undefined,
    };
  });
}
```

---

## 3. Visual, Postural, and Multi-Device Ergonomics

### 3.1 Viewing Distance & Angular Visual Acuity Scaling

Legibility is governed by **visual angle** ($\theta$), not absolute CSS pixels:

$$\theta = 2 \arctan\left(\frac{h}{2d}\right)$$

Where $h$ is the physical x-height of the glyph and $d$ is the eye-to-screen viewing distance. Per ISO 9241-303 and Legge & Bigelow (2011, *Journal of Vision*), fluent reading requires a character height subtending approximately `16–22 arcminutes` of visual angle. As viewing distance $d$ increases, font size and contrast stroke weights must scale proportionally.

| Device Class | Typical Viewing Distance ($d$) | Minimum Body Font Size | Optimal Line Height | Optimal Measure (Line Length) | Ergonomic Posture & Focus Rules |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Smartphone** | `30–40 cm` (12–16 in) | `16 px` (`1rem`) — prevents iOS Safari auto-zoom on `<input>` | `1.45–1.5` | `35–50 ch` | Neck flexion risk ("text neck"); keep reading blocks scannable with clear visual anchors. |
| **Tablet** | `45 cm` (18 in) | `16–18 px` (`1–1.125rem`) | `1.5` | `50–65 ch` | Support both portrait single-column and landscape split-view without cramped touch targets. |
| **Laptop / Desktop** | `60–70 cm` (24–28 in) | `16–18 px` (`1–1.125rem`) | `1.5–1.6` | `60–75 ch` | Top of viewport aligned with eye level; avoid ultra-wide `140ch` text lines that force horizontal neck panning. |
| **10-Foot TV / Living Room** | `2.5–3.5 m` (8–11.5 ft) | `24–32 px` (1080p) / `48–64 px` (4K) | `1.35–1.45` | `40–55 ch` | Overscan safe zone (`5%` margin), `>= 4px` high-contrast focus ring, D-pad 4-way spatial navigation. |

### 3.2 Safe-Area Insets & Hardware Occlusion

Modern mobile viewports include non-rectangular cutouts (Dynamic Island, camera notches, rounded display corners) and persistent OS gesture chrome (iOS Home Indicator bar, Android gesture pill).

1. **Viewport Declaration**: Enable edge-to-edge rendering via `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">`.
2. **Environment Variable Insets**: Apply `env(safe-area-inset-top)`, `env(safe-area-inset-right)`, `env(safe-area-inset-bottom)`, and `env(safe-area-inset-left)` to fixed headers, bottom navigation bars, floating action buttons, and landscape sidebars.
3. **Preserve Tap Height**: Add safe-area padding *outside* the `48–56 px` interactive content box (`box-sizing: content-box` or explicit `calc(56px + env(safe-area-inset-bottom, 0px))`) so the home indicator never steals height from bottom navigation tabs.

### 3.3 Virtual Keyboard Occlusion Handling

When a mobile user focuses an `<input>` or `<textarea>`, the software keyboard consumes 35–50% of the viewport height. Using legacy `100vh` causes fixed bottom submit buttons, chat composers, and form validation messages to disappear behind the keyboard or clip under mobile browser toolbars.

- **Viewport Units**: Replace `100vh` with `100dvh` (dynamic viewport height, adapting as URL bars collapse) or `100svh` (small viewport height, guaranteed visible even with browser chrome expanded).
- **Android Chrome Interactive Widget**: Declare `interactive-widget=resizes-content` in the viewport meta tag so the layout viewport resizes cleanly above the virtual keyboard.
- **iOS Safari & Cross-Browser `visualViewport` API**: Listen to `window.visualViewport` `resize` and `scroll` events to compute exact keyboard occlusion height and translate sticky bottom bars smoothly above the keyboard.

### 3.4 Production Safe-Area Shell & `useVisualViewportOffset` Hook

```css
.app-shell {
  display: grid;
  grid-template-rows: auto 1fr auto;
  min-height: 100dvh;
  padding-inline: env(safe-area-inset-left, 0px) env(safe-area-inset-right, 0px);
}

.app-header {
  position: sticky;
  top: 0;
  padding-top: env(safe-area-inset-top, 0px);
  z-index: 20;
}

.bottom-nav {
  position: sticky;
  bottom: 0;
  display: grid;
  grid-auto-flow: column;
  min-height: 56px;
  padding-bottom: env(safe-area-inset-bottom, 0px);
  transform: translate3d(0, calc(var(--keyboard-offset, 0px) * -1), 0);
  z-index: 20;
}
```

```ts
import { useEffect, useState } from 'react';

/**
 * Tracks virtual keyboard occlusion height in CSS pixels using the Visual Viewport API.
 * Bind the returned offset to a CSS custom property (--keyboard-offset) on sticky composers.
 */
export function useVisualViewportOffset(): number {
  const [keyboardOffset, setKeyboardOffset] = useState(0);

  useEffect(() => {
    const viewport = window.visualViewport;
    if (!viewport) return;

    const updateOffset = () => {
      const occluded = Math.max(0, window.innerHeight - viewport.height - viewport.offsetTop);
      // Ignore minor browser chrome shifts (< 100px); respond only to software keyboard
      setKeyboardOffset(occluded > 100 ? Math.round(occluded) : 0);
    };

    viewport.addEventListener('resize', updateOffset);
    viewport.addEventListener('scroll', updateOffset);
    updateOffset();

    return () => {
      viewport.removeEventListener('resize', updateOffset);
      viewport.removeEventListener('scroll', updateOffset);
    };
  }, []);

  return keyboardOffset;
}
```

---

## 4. Adaptive Multi-Modal Input Engineering

Modern devices are routinely hybrid (iPad with Magic Keyboard and Apple Pencil, Surface Pro with touchscreen and mouse, desktop monitors with voice control). Never infer input modality from viewport width (`max-width: 768px`) or User-Agent sniffing. Use **CSS Interaction Media Features (Media Queries Level 4)** and the **Pointer Events API**.

### 4.1 CSS Interaction Media Features Specification

| Media Query | Hardware Capability Detected | Mandatory UI Engineering Adaptation |
| :--- | :--- | :--- |
| `@media (pointer: coarse)` | Primary input has limited accuracy (finger on touchscreen, TV remote). | Enforce `>= 48×48 px` targets, `>= 8px` inter-target spacing, larger slider thumbs (`28–32px`), generous row height (`>= 48px`). |
| `@media (pointer: fine)` | Primary input is high-precision (mouse, trackpad, stylus). | Compact density permitted (`32–36px` toolbar buttons, strictly `>= 24px` WCAG AA floor); subtle hover elevation. |
| `@media (any-pointer: coarse)` | At least one available input is coarse (2-in-1 laptop with touchscreen). | Prevent micro-controls below `36px` on critical workflows even when a mouse is attached. |
| `@media (hover: hover)` | Primary input can conveniently hover over elements. | Enable non-essential hover previews, subtle background tinting, and tooltip amplification. |
| `@media (hover: none)` | Primary input cannot hover (touchscreen smartphones/tablets). | **Iron Rule**: Never hide actions, edit/delete icons, or dropdown menus behind `:hover`. Render visible inline controls or explicit tap-to-toggle overflow buttons. |

### 4.2 Five-Modality Engineering Support Matrix

| Input Modality | Engineering Contract & Mandatory Implementation |
| :--- | :--- |
| **1. Touch** | `touch-action: manipulation` on buttons; `>= 44–48px` hit targets; single-pointer button alternative for every multi-finger or path-based gesture (WCAG 2.5.1 Pointer Gestures); cancel-on-up (`click`) rather than firing on `pointerdown` (WCAG 2.5.2 Pointer Cancellation). |
| **2. Mouse / Trackpad** | Smooth hover affordances gated inside `@media (hover: hover)`; right-click context menus mirrored in visible `...` overflow buttons; support scroll wheel and trackpad pinch/pan without hijacking native scroll inertia. |
| **3. Keyboard** | Full operability without pointer (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, arrow keys per WAI-ARIA APG); high-contrast `:focus-visible` ring (`2–3px solid`, `outline-offset: 2px`, `>= 3:1` contrast per WCAG 2.4.11 & 2.4.13); never apply `outline: none` without a replacement. |
| **4. Stylus / Pen** | Use unified Pointer Events (`onPointerDown`, `onPointerMove`) inspecting `event.pointerType === 'pen'`; apply `touch-action: none` strictly on drawing/signature canvases for palm rejection; read `event.pressure` and `event.tiltX`/`tiltY` when relevant. |
| **5. Voice Control** | Satisfy **WCAG 2.5.3 Label in Name**: every visible text label MUST appear verbatim as a contiguous substring of the control's accessible name (`aria-label` or text content) so Apple Voice Control, Android Voice Access, and Dragon NaturallySpeaking users can say "Click Save" and hit the target deterministically. |

### 4.3 Adaptive Multi-Modal CSS Stylesheet

```css
/* Default: mobile-first coarse-pointer safe density */
.data-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  min-height: 48px;
  padding: 8px 16px;
  gap: 12px;
}

.data-row__actions {
  display: flex;
  gap: 8px;
  opacity: 1; /* Always visible on (hover: none) touch devices */
}

/* Fine pointer + hover-capable enhancement */
@media (pointer: fine) and (hover: hover) {
  .data-row {
    min-height: 40px;
    padding: 6px 12px;
  }

  /* Reveal secondary row actions on hover OR keyboard focus-within */
  .data-row__actions {
    opacity: 0;
    transition: opacity 120ms linear;
  }

  .data-row:hover .data-row__actions,
  .data-row:focus-within .data-row__actions {
    opacity: 1;
  }
}

/* Universal keyboard focus indicator */
:is(a, button, input, select, textarea, [tabindex]):focus-visible {
  outline: 2px solid var(--color-focus-ring, #005fcc);
  outline-offset: 2px;
}
```

---

## 5. Anti-Patterns & Explicit Failure Modes

### 5.1 Good vs. Bad Engineering Comparison

| Ergonomic Scenario | Good Engineering Pattern | Anti-Pattern (Reject in Review) |
| :--- | :--- | :--- |
| **Mobile Primary Navigation** | Bottom Tab Bar with 3–5 labeled destinations (`>= 48px` height + `env(safe-area-inset-bottom)`). | Top-left hamburger menu icon (`24×24px`) hiding all core destinations in the hardest-to-reach "Ow" zone. |
| **Table Row Actions** | Inline visible overflow button (`...`) on touch; `:hover` + `:focus-within` reveal on fine-pointer desktops. | `opacity: 0` actions revealed solely on `:hover` (completely inaccessible on touchscreens and keyboards). |
| **Form Input Font Size** | `font-size: 16px` (`1rem`) minimum on all `<input>`, `<select>`, and `<textarea>` elements. | `13px` or `14px` inputs on iOS Safari, triggering disorienting automatic viewport zoom on focus. |
| **Voice Control Accessibility** | `<button aria-label="Delete invoice 1042">Delete</button>` (visible "Delete" is in accessible name). | `<button aria-label="Remove item">Delete</button>` (Voice Control command "Click Delete" fails completely). |
| **Swipe-to-Delete Gesture** | Swipe reveals action AND row exposes a visible `...` menu containing "Delete" (WCAG 2.5.1 compliant). | Swipe-only deletion with no single-tap button equivalent and no undo toast. |

### 5.2 Explicit Failure Modes

1. **Failure Mode: Top-Corner Primary Navigation Trap**
   - **Symptom**: One-handed mobile users (49% of sessions) repeatedly shift grip, drop devices, or abandon secondary sections.
   - **Root Cause**: Translating a desktop top-bar navigation layout directly to mobile without remapping to Hoober's lower thumb arc.
   - **Deterministic Fix**: Move top-level navigation (3–5 items) to a Bottom Tab Bar; reserve the top bar for passive titles, back navigation, and rare settings.

2. **Failure Mode: Hover-Only Action Lockout**
   - **Symptom**: Mobile, tablet, and keyboard users cannot edit, copy, or delete items in lists or cards.
   - **Root Cause**: Coupling action visibility exclusively to `:hover` without `@media (hover: hover)` guards or `:focus-within` support.
   - **Deterministic Fix**: Render actions visible by default; gate hover-reveal opacity transitions strictly inside `@media (pointer: fine) and (hover: hover)` paired with `:focus-within`.

3. **Failure Mode: Fat-Finger Destructive Collision**
   - **Symptom**: High accidental cancellation or deletion rates on mobile confirmation bars and inline toolbars.
   - **Root Cause**: Placing `24–32px` buttons with `0–4px` spacing immediately adjacent to destructive actions, ignoring MIT Touch Lab `~9mm` contact pad geometry.
   - **Deterministic Fix**: Enforce `>= 44–48px` hit targets (via CSS `::after` expansion if needed) and `>= 8px` inter-target spacing (`>= 16px` before destructive actions).

4. **Failure Mode: Phantom Keyboard Occlusion**
   - **Symptom**: Focusing an input inside a modal or chat screen pushes the "Submit" button behind the iOS/Android software keyboard with no way to scroll to it.
   - **Root Cause**: Sizing shells with fixed `100vh` and ignoring `visualViewport` geometry.
   - **Deterministic Fix**: Use `100dvh`, add `interactive-widget=resizes-content`, and bind `useVisualViewportOffset()` to sticky action bars.

5. **Failure Mode: Safe-Area Home-Indicator Clipping**
   - **Symptom**: Bottom tab bar labels overlap the iOS Home Indicator pill, causing users to accidentally trigger OS app-switching instead of tapping navigation tabs.
   - **Root Cause**: Omitting `viewport-fit=cover` and `padding-bottom: env(safe-area-inset-bottom, 0px)`.
   - **Deterministic Fix**: Apply `env(safe-area-inset-bottom)` outside the `56px` interactive tab bar height.

6. **Failure Mode: Voice Control Label-in-Name Mismatch**
   - **Symptom**: Voice Control users speak the exact visible text on a button and nothing activates.
   - **Root Cause**: Overriding visible button text with a synonym in `aria-label` (violating WCAG 2.5.3).
   - **Deterministic Fix**: Always start `aria-label` with the exact visible label string, or omit `aria-label` when the visible text is already self-descriptive.
