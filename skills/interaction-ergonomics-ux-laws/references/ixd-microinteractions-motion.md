# Interaction Design, Microinteractions, and UI Motion Physics

This reference manual specifies the engineering architecture for Interaction Design (IxD), microinteraction state machines, functional UI motion physics, GPU compositing budgets, and vestibular accessibility. Every rule translates canonical HCI and animation theory into verifiable CSS, TypeScript, and React contracts.

---

## 1. Interaction Design (IxD) Five-Dimensional Architecture

Interaction Design defines the dialogue between a human and a computational system over time. Gillian Crampton Smith introduced the first four dimensions of an interaction design language in *Designing Interactions* (Moggridge, 2007), and Kevin Silver formalized the fifth dimension in *What Puts the Design in Interaction Design* (UXmatters, 2007).

Every interactive component handoff specification MUST account for all five dimensions before engineering implementation begins.

| Dimension | Canonical Author | Definition & Scope | Component Architecture Mapping | Verifiable Engineering Handoff Artifact |
| :--- | :--- | :--- | :--- | :--- |
| **1D: Words** | Crampton Smith (2007) | Meaningful, scannable text that communicates affordance, state, and outcome (labels, tooltips, validation errors, `aria-label`). | Props (`label`, `helperText`, `errorMessage`), i18n keys, accessible name computation. | Microcopy table + WCAG 2.5.3 Label-in-Name parity check. |
| **2D: Visual Representations** | Crampton Smith (2007) | Graphical elements that supplement words: typography, iconography, elevation surfaces, color contrast, state borders. | W3C DTCG semantic tokens (`color`, `typography`, `shadow`, `border`), SVG icon slots. | Tokenized Figma/CSS spec with verified WCAG 2.2 / APCA contrast ratios. |
| **3D: Physical Objects / Space** | Crampton Smith (2007) | The hardware medium (smartphone glass, trackpad, mechanical keyboard, stylus) and physical environment (one-handed transit, bright sunlight, desktop). | Input modality queries (`@media (pointer: coarse)`), target size geometry (`44–48px`), safe-area insets. | Cross-device target matrix + physical viewport constraints. |
| **4D: Time** | Crampton Smith (2007) | Media and transitions that unfold across temporal intervals: motion duration, easing curves, sound, haptics, polling intervals, debounce windows. | Motion tokens (`--duration-*`, `--ease-*`), spring physics configs, `requestAnimationFrame` loops, `prefers-reduced-motion` fallbacks. | Functional duration budget + cubic Bézier / spring parameter sheet. |
| **5D: Behavior** | Kevin Silver (2007) | The operational mechanics: how users act upon the interface (triggers, gestures, keyboard maps) and how the interface reacts (state machines, feedback, loops). | Finite State Machine (FSM) transitions, WAI-ARIA APG keyboard contracts, optimistic updates, error recovery. | State transition table + TypeScript event/state contract + Storybook interaction tests. |

### 1.1 Five-Dimensional Component Handoff Contract (TypeScript)

Representing all five dimensions in a typed contract prevents incomplete handoffs where visuals exist without temporal or behavioral definitions:

```ts
export type InputModality = 'touch' | 'mouse' | 'keyboard' | 'pen' | 'voice';

export interface InteractionDimensionSpec<TState extends string, TEvent extends string> {
  /** 1D: Words — visible text and assistive announcements */
  words: {
    visibleLabel: string;
    accessibleName: string; // Must contain visibleLabel (WCAG 2.5.3)
    stateAnnouncements: Partial<Record<TState, { message: string; politeness: 'polite' | 'assertive' }>>;
  };
  /** 2D: Visual Representations — semantic token bindings per state */
  visuals: Record<TState, { surfaceToken: string; foregroundToken: string; borderToken: string }>;
  /** 3D: Physical Objects / Space — minimum geometry and supported inputs */
  physical: {
    minHitTargetPx: number; // >= 44px touch, >= 24px fine pointer floor
    supportedModalities: readonly InputModality[];
    hapticPatternMs?: readonly number[];
  };
  /** 4D: Time — motion curve, duration ceiling, and reduced-motion override */
  time: {
    enterDurationMs: number;
    exitDurationMs: number; // 20–30% faster than enter
    easing: string;
    reducedMotionFallback: 'instant' | 'opacity-100ms';
  };
  /** 5D: Behavior — deterministic finite state machine */
  behavior: {
    initialState: TState;
    transitions: Record<TState, Partial<Record<TEvent, TState>>>;
    debounceMs?: number;
  };
}
```

---

## 2. Microinteractions Engineering Anatomy (Dan Saffer, 2013)

In *Microinteractions: Designing with Details* (O'Reilly, 2013), Dan Saffer defines a microinteraction as a contained product moment revolving around a single atomic use case (toggling a setting, muting audio, liking a post, pulling to refresh, copying a link). Every microinteraction consists of exactly four engineered components.

### 2.1 Component 1: Triggers

Triggers initiate the microinteraction. Engineering specifications MUST distinguish between **Manual Triggers** and **System Triggers**:

1. **Manual (User) Triggers**: Initiated directly by user intent via a control (button, switch, slider), gesture (swipe-to-archive, pull-to-refresh), keyboard chord (`Ctrl+K`, `Space`), or voice command.
   - **Rule**: Manual triggers must expose a clear visual signifier, reflect current state ("bring the data forward" — for example, showing an unread badge directly on the notification bell), and respond within `<= 100ms` (Nielsen's instantaneous response threshold).
2. **System Triggers**: Initiated automatically when a programmatic condition evaluates to true without direct user input (incoming WebSocket message, battery dropping below 15%, session token nearing expiration, network transitioning from `offline` to `online`, geofence entry).
   - **Rule**: System triggers must be rate-limited, interrupt-aware (never stealing keyboard focus from an active form field), and dismissible.

### 2.2 Component 2: Rules

Rules define what can and cannot happen once the trigger fires. Users never see rules directly; they infer rules through constraints and feedback.

- **Deterministic State Machine**: Model every microinteraction as a closed Finite State Machine (FSM) so impossible states (such as `isLoading: true` and `isError: true` simultaneously) cannot occur.
- **Guard Conditions & Edge Cases**:
  - **Idempotency / Double-Trigger Guard**: Ignore or debounce repeated clicks while an async transition is in `pending` state.
  - **Latency Thresholding**: Suppress loading spinners for operations completing in `< 200ms` (avoiding visual flicker); once a spinner appears, keep it visible for at least `300ms` so the user registers its meaning.
  - **Optimistic Rollback**: For low-risk reversible actions (bookmarks, likes, toggles), transition visually within `16ms` and execute deterministic rollback with an explicit error announcement if the network mutation fails.

### 2.3 Component 3: Feedback

Feedback illuminates the rules by confirming what happened across appropriate sensory channels without over-stimulating the user:

| Channel | Implementation Mechanism | Engineering Threshold & Constraint |
| :--- | :--- | :--- |
| **Visual** | GPU-composited state morph (`transform`, `opacity`, color token swap), inline status badge, checkmark stroke draw. | Immediate press response `50–100ms`; state confirmation `150–250ms`. Never rely on color alone (WCAG 1.4.1). |
| **Auditory** | Web Audio API synthesized earcons or short `< 150ms` audio cues. | Strictly opt-in or context-appropriate (messaging, call controls); respect OS silent/mute state; zero autoplay. |
| **Haptic** | `navigator.vibrate([10])` (Android Web), Core Haptics `UIImpactFeedbackGenerator(.light)` (iOS native). | Restrict to high-value tactile confirmations (toggle snap, destructive warning, pull-to-refresh threshold). Never vibrate on passive scrolls. |
| **Screen Reader** | ARIA live regions (`role="status"` / `aria-live="polite"` for confirmations; `role="alert"` / `aria-live="assertive"` for critical errors). | Mount the live region container in the DOM *before* injecting text; keep announcements concise (`<= 8` words). |

### 2.4 Component 4: Loops & Modes

- **Loops**: Meta-rules that govern what happens to a microinteraction over time and across repeated executions.
  - *Long-running loops*: Background sync indicators, upload progress bars, or exponential-backoff reconnection timers (`1s -> 2s -> 4s -> 8s` capped at `30s` with jitter).
  - *Progressive decay*: Onboarding tooltips or hint animations that play on the first 2 sessions and permanently suppress themselves once the user demonstrates mastery.
- **Modes**: A fork in the rules where the same input produces a different output (for example, `Caps Lock`, multi-select bulk editing mode, or audio recording mode).
  - *Mode Avoidance Principle* (Larry Tesler): Modes are a primary source of human error. Introduce a mode only when an infrequent task requires a distinct set of actions.
  - *Mandatory Mode Signifiers*: When a mode is active, visibly alter the container chrome (contextual action bar, tinted header, explicit active mode badge), trap or scope focus appropriately, and guarantee a single-action exit (`Escape` key and visible "Done" / "Cancel" button).

### 2.5 Production Example: Accessible Optimistic Toggle Microinteraction (React + TypeScript)

```tsx
import React, { useReducer, useRef, useState } from 'react';

type SaveState = 'idle' | 'pending' | 'saved' | 'error';
type SaveAction =
  | { type: 'TRIGGER' }
  | { type: 'RESOLVE'; saved: boolean }
  | { type: 'REJECT' }
  | { type: 'RESET_ERROR' };

function saveReducer(state: SaveState, action: SaveAction): SaveState {
  switch (state) {
    case 'idle':
      return action.type === 'TRIGGER' ? 'pending' : state;
    case 'saved':
      return action.type === 'TRIGGER' ? 'pending' : state;
    case 'pending':
      if (action.type === 'RESOLVE') return action.saved ? 'saved' : 'idle';
      if (action.type === 'REJECT') return 'error';
      return state;
    case 'error':
      if (action.type === 'TRIGGER') return 'pending';
      if (action.type === 'RESET_ERROR') return 'idle';
      return state;
  }
}

interface BookmarkButtonProps {
  itemId: string;
  initialSaved: boolean;
  onToggleRemote: (itemId: string, nextSaved: boolean) => Promise<void>;
}

export function BookmarkButton({ itemId, initialSaved, onToggleRemote }: BookmarkButtonProps) {
  const [state, dispatch] = useReducer(saveReducer, initialSaved ? 'saved' : 'idle');
  const [optimisticSaved, setOptimisticSaved] = useState(initialSaved);
  const [announcement, setAnnouncement] = useState('');
  const inFlightRef = useRef(false);

  async function handleTrigger() {
    // Rule: Idempotency guard prevents concurrent race conditions
    if (inFlightRef.current) return;
    inFlightRef.current = true;

    const nextSaved = !optimisticSaved;
    setOptimisticSaved(nextSaved); // Optimistic visual feedback (< 16ms)
    dispatch({ type: 'TRIGGER' });

    // Haptic feedback on coarse-pointer devices that support vibration
    if (typeof navigator !== 'undefined' && 'vibrate' in navigator) {
      navigator.vibrate(10);
    }

    try {
      await onToggleRemote(itemId, nextSaved);
      dispatch({ type: 'RESOLVE', saved: nextSaved });
      setAnnouncement(nextSaved ? 'Item saved to bookmarks.' : 'Item removed from bookmarks.');
    } catch {
      // Deterministic rollback on failure
      setOptimisticSaved(!nextSaved);
      dispatch({ type: 'REJECT' });
      setAnnouncement('Could not update bookmark. Please try again.');
    } finally {
      inFlightRef.current = false;
    }
  }

  return (
    <>
      <button
        type="button"
        aria-pressed={optimisticSaved}
        aria-busy={state === 'pending'}
        onClick={handleTrigger}
        className={`bookmark-btn ${optimisticSaved ? 'is-saved' : ''} ${state === 'error' ? 'is-error' : ''}`}
      >
        <span className="bookmark-btn__icon" aria-hidden="true" />
        <span className="bookmark-btn__label">
          {optimisticSaved ? 'Saved' : 'Save'}
        </span>
      </button>
      {/* Pre-mounted polite live region for assistive feedback */}
      <span role="status" aria-live="polite" className="sr-only">
        {announcement}
      </span>
    </>
  );
}
```

---

## 3. UI Motion Design & Physics

Functional UI motion serves exactly four cognitive purposes: **spatial orientation** (showing where elements come from and go to), **causality** (linking a trigger to its effect), **state continuity** (bridging asynchronous waits), and **attention guidance** (directing gaze without jarring cuts). Motion that serves none of these four functions is decorative noise and MUST be removed.

### 3.1 All 12 Principles of Disney Animation Translated to Functional UI Engineering

Frank Thomas and Ollie Johnston codified the 12 principles of animation in *The Illusion of Life: Disney Animation* (1981). Below is the complete, non-omissive translation of every principle into production UI engineering:

| # | Disney Principle | Original Animation Concept | Functional UI Engineering Translation | Concrete CSS / JS Technique | Engineering Misuse to Avoid |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | **Squash and Stretch** | Preserves volume while conveying mass, elasticity, and impact force. | Micro-tactile press feedback (`scale(0.97)` on pointerdown) and native-style rubber-band overscroll resistance at scroll boundaries. | `.btn:active { transform: scale(0.97); transition: transform 80ms var(--ease-out); }` | Exaggerated jelly distortion (`scaleX(1.3) scaleY(0.7)`) that warps typography and undermines trust. |
| **2** | **Anticipation** | Preparatory counter-movement signaling an imminent major action. | Subtle pre-action signifiers: hover lift (`translateY(-2px)`), swipe-to-delete icon peeking as drag starts, pull-to-refresh ring tension before threshold release. | `transform: translateY(-2px)` on `:hover`; gesture progress mapped to `0..1` before snap threshold. | Inserting artificial delay or reverse wind-up before a button click responds (violates `< 100ms` responsiveness). |
| **3** | **Staging** | Directing the viewer's eye unmistakably to the single focal event. | Dimming background content with a scrim (`rgba(0,0,0,0.48)`) and elevating a modal dialog, or spotlighting an active step while muting inactive siblings. | `::backdrop` opacity fade + dialog `scale(0.96 -> 1)` + `inert` attribute on background DOM. | Animating multiple unrelated panels simultaneously so the user's gaze splits across competing targets. |
| **4** | **Straight Ahead vs. Pose to Pose** | Drawing frame-by-frame sequentially vs. defining key poses and interpolating between them. | **Pose to Pose** = declarative CSS transitions / View Transitions between discrete states; **Straight Ahead** = physics-driven continuous gesture tracking (drag-to-dismiss sheets). | Pose-to-pose: CSS `@keyframes` / `transition`. Straight-ahead: Pointer Events + spring integrator per frame. | Using fixed-duration CSS keyframes for interruptible drag gestures (causes snapping and teleportation on release). |
| **5** | **Follow Through & Overlapping Action** | Secondary appendages settle slightly after the primary body stops; parts move at different rates. | Drawer or modal content fades/settles `25–40ms` after the container frame arrives; list items stagger slightly so motion feels cohesive rather than stamped. | Child `transition-delay: 30ms` with `transition-duration: 180ms` inside a `240ms` drawer entrance. | Long trailing delays (`> 200ms` total) that make the interface feel sluggish and unresponsive. |
| **6** | **Slow In and Slow Out** | Objects accelerate gradually from rest and decelerate smoothly to a stop. | Asymmetric cubic Bézier easing: strong deceleration (`ease-out`) on entrances for snappy arrival; acceleration (`ease-in`) on exits so elements clear fast. | `cubic-bezier(0.05, 0.7, 0.1, 1)` for entrances; `cubic-bezier(0.3, 0, 0.8, 0.15)` for exits. | Using `linear` easing for spatial movement, which looks mechanical and visually jarring. |
| **7** | **Arcs** | Natural physical trajectories follow curved paths rather than rigid straight vectors. | Shared-element transitions where a FAB or thumbnail expands diagonally toward a centered sheet using decoupled X/Y easing curves or CSS `offset-path`. | Parent translates X with `ease-in`, child translates Y with `ease-out` (producing a smooth parabolic arc). | Looping decorative arcs on standard list reordering or simple dropdown menus where straight vertical motion is clearer. |
| **8** | **Secondary Action** | A subordinate action that reinforces the main action without competing for primary attention. | After a "Pay" button morphs to a success surface (primary), an inline SVG checkmark draws its stroke (`stroke-dashoffset`) over `180ms` (secondary). | `@keyframes draw-check { from { stroke-dashoffset: 24; } to { stroke-dashoffset: 0; } }` | Confetti explosions or full-screen banners on routine CRUD saves that obscure the next workflow step. |
| **9** | **Timing** | Frame count establishes physical weight, emotional tone, and spatial scale. | Strict millisecond budgets proportional to travel distance and element area (`50ms` hover up to `500ms` hard ceiling for full-viewport transitions). | Semantic duration tokens (`--duration-micro`, `--duration-short`, `--duration-medium`, `--duration-long`). | Exceeding `500ms` for standard UI transitions or using identical durations for both tiny checkboxes and full-screen sheets. |
| **10** | **Exaggeration** | Amplifying key motion traits for clarity and legibility without breaking believability. | Subtle horizontal shake (`±6px`, 3 cycles, `300ms`) on an invalid password field or brief `scale(1.08)` pulse on a newly incremented cart badge. | `@keyframes shake-x { 0%,100% { transform: translateX(0); } 25% { transform: translateX(-6px); } 75% { transform: translateX(6px); } }` | Bouncing, spinning, or overshooting enterprise data tables and form inputs during routine navigation. |
| **11** | **Solid Drawing (Spatial Continuity)** | Consistent volume, perspective, weight, and 3D spatial rules across frames. | Coherent Z-axis elevation hierarchy (cards < sticky bars < popovers < modals < toasts) and consistent directional axes (forward = slide left, back = slide right). | Persistent `view-transition-name` anchors + directional `data-direction="forward" | "back"` routing rules. | Opening a bottom sheet from the top, or sliding a "Back" navigation step in the same direction as "Forward". |
| **12** | **Appeal** | Visual charisma, clarity of silhouette, and rhythmic polish that makes the system feel crafted. | Harmonic kinetic signature across the entire design system (unified spring damping, crisp optical alignment, zero jank, zero layout shift). | Enforcing shared motion tokens via lint rules and 60/120fps frame-budget verification in CI. | Mixing ad-hoc easing curves (`ease`, `ease-in-out`, `bounce`) across different pages of the same product. |

### 3.2 Cubic Bézier Easing Taxonomy

A CSS `cubic-bezier(x1, y1, x2, y2)` defines the progress curve $B(t) = (1-t)^3 P_0 + 3(1-t)^2 t P_1 + 3(1-t) t^2 P_2 + t^3 P_3$ with $P_0 = (0,0)$ and $P_3 = (1,1)$.

| Easing Token | CSS Value | Velocity Profile | Mandatory Usage Scope |
| :--- | :--- | :--- | :--- |
| `--ease-emphasized-decelerate` | `cubic-bezier(0.05, 0.7, 0.1, 1)` | Explosive initial velocity, long smooth deceleration tail. | **Entrances**: elements entering the viewport (modals, drawers, bottom sheets, toasts, popovers). Delivers immediate perceived speed. |
| `--ease-emphasized-accelerate` | `cubic-bezier(0.3, 0, 0.8, 0.15)` | Brief release, rapid acceleration off-screen. | **Exits**: elements leaving the viewport permanently or temporarily (dismissed toasts, closed drawers). |
| `--ease-standard` | `cubic-bezier(0.2, 0, 0, 1)` | Quick acceleration with extended deceleration. | **On-Screen State Morphs**: persistent elements resizing, moving, or reordering within the viewport (tab indicator slides, accordions, toggle thumbs). |
| `--ease-symmetric` | `cubic-bezier(0.4, 0, 0.2, 1)` | Balanced slow-in, slow-out. | Continuous symmetrical loops or bidirectional focus ring glides. |
| `--ease-linear` | `linear` (`cubic-bezier(0, 0, 1, 1)`) | Constant velocity ($\dot{x} = \text{const}$). | **Strictly restricted** to: opacity crossfades, color/background-color shifts, determinate progress bar fills, and continuous `360deg` loading spinner rotations. **Never** use for spatial translation or scaling. |

### 3.3 Spring Physics Modeling

Duration-based Bézier curves cannot naturally absorb live gesture velocity or mid-flight reversals. For interruptible, gesture-driven, and tactile UI transitions, model motion using a damped harmonic oscillator (Hooke's Law with viscous damping):

$$F = -kx - c\dot{x} \quad \Longrightarrow \quad m\ddot{x} + c\dot{x} + kx = 0$$

Where:
- $x$: displacement from the target rest position (px or normalized units)
- $\dot{x}$: instantaneous velocity (inherited directly from pointer/touch release velocity $\dot{x}_0$)
- $k$: stiffness / spring constant (controls snappiness and natural angular frequency $\omega_0 = \sqrt{k / m}$)
- $c$: damping coefficient (controls energy dissipation)
- $m$: mass (typically normalized to $m = 1$)

The dimensionless **damping ratio** $\zeta$ determines oscillation behavior:

$$\zeta = \frac{c}{2\sqrt{km}}$$

| Spring Regime | Damping Ratio ($\zeta$) | Recommended Parameters ($m = 1$) | Physical Behavior | UI Engineering Application |
| :--- | :--- | :--- | :--- | :--- |
| **Critically Damped** | $\zeta = 1.0$ | `stiffness: 320`, `damping: 35.8` | Fastest possible convergence to target with **zero overshoot**. | Enterprise modals, drawers, bottom sheets, dropdown menus, layout reflows. |
| **Gently Underdamped** | $\zeta \in [0.75, 0.95]$ | `stiffness: 380`, `damping: 31` ($\zeta \approx 0.80$) | Single subtle overshoot (`2–5%`) with crisp tactile settle. | Toggle switches, segmented controls, floating chips, drag-to-snap cards. |
| **Heavily Underdamped** | $\zeta < 0.65$ | Avoid in production UI | Multiple visible oscillations ("bouncy" wobble). | Prohibited in productivity/enterprise UI; degrades scannability and INP perception. |
| **Overdamped** | $\zeta > 1.0$ | Avoid in production UI | Sluggish asymptotic crawl toward rest position. | Prohibited; feels sticky and slow. |

**Interruptibility Requirement**: If a user taps to close a drawer while it is 40% through opening, a spring simulation preserves the current position $x(t)$ and instantaneous velocity $\dot{x}(t)$ and redirects the target to $0$. The drawer decelerates smoothly and reverses without velocity discontinuity or visual teleportation.

### 3.4 Functional Duration Budget Table

Duration scales with physical distance traveled and viewport coverage, capped at a hard ceiling of `500ms`. Exits MUST be **20–30% faster** than entrances because the user has already decided to dismiss the element and wants immediate access to what lies underneath.

| Tier | Token | Entrance Duration | Exit Duration (-20% to -30%) | Target UI Elements |
| :--- | :--- | :--- | :--- | :--- |
| **Micro** | `--duration-micro` | `50–100ms` | `50–80ms` | Hover states, `:active` press compression, ripple start, focus ring appearance. |
| **Short** | `--duration-short` | `150–200ms` | `100–150ms` | Toggles, checkboxes, radio dots, tooltips, small opacity crossfades, badge counters. |
| **Medium** | `--duration-medium` | `200–300ms` | `150–210ms` | Cards, dropdown menus, popovers, accordions, tab bar indicators, toast notifications. |
| **Long** | `--duration-long` | `300–400ms` | `210–280ms` | Modal dialogs, navigation drawers, mobile bottom sheets, command palettes. |
| **Viewport** | `--duration-viewport` | `400–500ms` | `300–350ms` | Full-viewport route transitions, shared-element hero expansions. **Hard ceiling: 500ms.** |

> **Hard Ceiling Rationale**: Jakob Nielsen's response-time limits establish `100ms` as instantaneous and `1,000ms` as the threshold where flow of thought breaks. Any UI transition exceeding `500ms` consumes over half the user's cognitive continuity budget and inflates perceived Interaction to Next Paint (INP).

### 3.5 Choreography, Spatial Continuity, and GPU-Composited Properties

1. **Stagger Budgets**: When revealing a list or grid of items, cap per-item stagger at `30–50ms` and enforce a **total stagger ceiling of `<= 200ms`**. For lists with more than 5 visible items, clamp `delay = Math.min(index * 35, 175)` so lower rows never wait seconds to appear.
2. **View Transitions API**: Use `document.startViewTransition()` with unique `view-transition-name` CSS properties for cross-route shared-element continuity, keeping pseudo-element animations (`::view-transition-old(root)`, `::view-transition-new(root)`) within `<= 350ms`.
3. **FLIP Technique (First, Last, Invert, Play — Paul Lewis)**: To animate layout changes (sorting a list, expanding a card) without triggering per-frame layout reflow:
   - **First**: Measure `el.getBoundingClientRect()` before the DOM update.
   - **Last**: Apply the DOM/layout change and measure the new `getBoundingClientRect()`.
   - **Invert**: Compute `dx = first.left - last.left`, `dy = first.top - last.top`, `sx = first.width / last.width`, `sy = first.height / last.height`, and apply `transform: translate3d(dx, dy, 0) scale(sx, sy)` with `transition: none`.
   - **Play**: On the next animation frame, enable `transition: transform 250ms var(--ease-standard)` and set `transform: none`.
4. **GPU-Composited Properties ONLY**:
   - **Permitted (Compositor Thread)**: `transform` (`translate3d`, `scale`, `rotate`), `opacity`, `clip-path`.
   - **Prohibited (Main-Thread Layout / Paint Thrashing)**: `top`, `left`, `right`, `bottom`, `width`, `height`, `margin`, `padding`, `border-width`, `font-size`, `box-shadow` (animate opacity on a pseudo-element holding the final `box-shadow` instead).
   - **Layer Promotion Discipline**: Apply `will-change: transform, opacity` strictly right before an animation starts and remove it upon `transitionend` to avoid exhausting GPU VRAM on mobile devices.

### 3.6 Mandatory Vestibular Safety (`prefers-reduced-motion`)

Approximately 35% of adults over age 40 experience vestibular dysfunction (Agrawal et al., *Archives of Internal Medicine*, 2009). Large spatial translations, parallax scrolling, continuous zooming, and spinning animations can trigger nausea, vertigo, and migraines.

**Non-Negotiable Vestibular Safety Rules**:
- **Disable**: Parallax scroll effects, full-viewport spatial slides (`translateX(100%)`), dramatic zoom/scale transitions, continuous spinning loaders, and auto-playing background video/carousels.
- **Preserve**: Short `<= 100ms` opacity crossfades (preserving state change awareness without sudden jarring flashes), color/border focus indicators, and essential determinate progress bars (replace spinning icons with subtle opacity pulses or stepped status text).

---

## 4. Production Engineering Artifacts

### 4.1 Production CSS Motion Token System & Reduced-Motion Override

```css
:root {
  /* 4D Time: Functional Duration Tokens */
  --duration-micro: 80ms;
  --duration-short: 180ms;
  --duration-short-exit: 130ms;
  --duration-medium: 260ms;
  --duration-medium-exit: 190ms;
  --duration-long: 340ms;
  --duration-long-exit: 240ms;
  --duration-viewport: 450ms;

  /* 4D Time: Cubic Bézier Easing Tokens */
  --ease-emphasized-decelerate: cubic-bezier(0.05, 0.7, 0.1, 1);
  --ease-emphasized-accelerate: cubic-bezier(0.3, 0, 0.8, 0.15);
  --ease-standard: cubic-bezier(0.2, 0, 0, 1);
  --ease-linear: linear;

  /* Spatial Motion Distances */
  --motion-distance-sm: 8px;
  --motion-distance-md: 24px;
}

/* GPU-Composited Dialog Entrance / Exit */
.dialog-surface {
  opacity: 0;
  transform: translate3d(0, var(--motion-distance-md), 0) scale(0.96);
  transition:
    opacity var(--duration-long-exit) var(--ease-linear),
    transform var(--duration-long-exit) var(--ease-emphasized-accelerate);
}

.dialog-surface[data-state='open'] {
  opacity: 1;
  transform: translate3d(0, 0, 0) scale(1);
  transition:
    opacity var(--duration-short) var(--ease-linear),
    transform var(--duration-long) var(--ease-emphasized-decelerate);
}

/* Mandatory Vestibular Safety Override */
@media (prefers-reduced-motion: reduce) {
  :root {
    --duration-micro: 1ms;
    --duration-short: 100ms;
    --duration-short-exit: 80ms;
    --duration-medium: 100ms;
    --duration-medium-exit: 80ms;
    --duration-long: 100ms;
    --duration-long-exit: 80ms;
    --duration-viewport: 100ms;
    --motion-distance-sm: 0px;
    --motion-distance-md: 0px;
  }

  .dialog-surface,
  .dialog-surface[data-state='open'] {
    transform: none;
    transition: opacity var(--duration-short) var(--ease-linear);
  }

  *,
  *::before,
  *::after {
    scroll-behavior: auto !important;
  }
}
```

### 4.2 Production TypeScript Spring Physics Hook with Velocity Preservation & Reduced-Motion Support

```ts
import { useEffect, useRef, useState } from 'react';

export interface SpringConfig {
  stiffness: number; // k (e.g., 320 for critically damped)
  damping: number;   // c (e.g., 35.8 for zeta = 1.0 when m = 1)
  mass?: number;     // m (default 1)
  precision?: number; // Rest threshold (default 0.01)
}

export const SPRING_PRESETS = {
  criticallyDamped: { stiffness: 320, damping: 35.8, mass: 1 }, // zeta = 1.00
  tactileSnap: { stiffness: 380, damping: 31.0, mass: 1 },      // zeta = 0.80
} as const satisfies Record<string, SpringConfig>;

export function usePrefersReducedMotion(): boolean {
  const [reduced, setReduced] = useState<boolean>(() =>
    typeof window !== 'undefined'
      ? window.matchMedia('(prefers-reduced-motion: reduce)').matches
      : false,
  );

  useEffect(() => {
    const mediaQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
    const onChange = (event: MediaQueryListEvent) => setReduced(event.matches);
    mediaQuery.addEventListener('change', onChange);
    return () => mediaQuery.removeEventListener('change', onChange);
  }, []);

  return reduced;
}

export function useSpringValue(
  target: number,
  config: SpringConfig = SPRING_PRESETS.criticallyDamped,
  initialVelocity = 0,
): number {
  const reducedMotion = usePrefersReducedMotion();
  const [value, setValue] = useState(target);
  const positionRef = useRef(target);
  const velocityRef = useRef(initialVelocity);
  const rafRef = useRef<number | null>(null);

  useEffect(() => {
    if (reducedMotion) {
      positionRef.current = target;
      velocityRef.current = 0;
      setValue(target);
      return;
    }

    const { stiffness, damping, mass = 1, precision = 0.01 } = config;
    let lastTime = performance.now();

    const step = (now: number) => {
      // Clamp dt to 32ms to prevent physics explosion after background tab resume
      const dt = Math.min((now - lastTime) / 1000, 0.032);
      lastTime = now;

      const displacement = positionRef.current - target;
      const springForce = -stiffness * displacement;
      const dampingForce = -damping * velocityRef.current;
      const acceleration = (springForce + dampingForce) / mass;

      velocityRef.current += acceleration * dt;
      positionRef.current += velocityRef.current * dt;

      const isAtRest =
        Math.abs(velocityRef.current) < precision &&
        Math.abs(positionRef.current - target) < precision;

      if (isAtRest) {
        positionRef.current = target;
        velocityRef.current = 0;
        setValue(target);
        rafRef.current = null;
        return;
      }

      setValue(positionRef.current);
      rafRef.current = requestAnimationFrame(step);
    };

    rafRef.current = requestAnimationFrame(step);
    return () => {
      if (rafRef.current !== null) cancelAnimationFrame(rafRef.current);
    };
  }, [target, config.stiffness, config.damping, config.mass, config.precision, reducedMotion]);

  return value;
}
```

---

## 5. Good vs. Bad Patterns & Explicit Failure Modes

### 5.1 Engineering Pattern Comparison

| Concern | Good Engineering Pattern | Anti-Pattern (Reject in Review) |
| :--- | :--- | :--- |
| **Accordion Expansion** | Animate `grid-template-rows: 0fr -> 1fr` or FLIP `transform`/`clip-path` with `240ms var(--ease-standard)`. | Animating `max-height: 0 -> 2000px` (causes severe easing distortion and lag on collapse). |
| **Drawer Dismissal** | Interruptible pointer drag inheriting release velocity into a critically damped spring (`zeta = 1.0`). | Locking pointer input until a `400ms` CSS keyframe finishes before accepting reverse swipe. |
| **List Entrance** | Stagger `30ms` per item capped at `180ms` total; items `>= 6` enter simultaneously. | Unbounded `index * 80ms` stagger on a 30-row table (`2.4s` total wait before row 30 appears). |
| **Shadow Elevation** | Pre-render elevated `box-shadow` on `::after` and transition only `::after { opacity: 0 -> 1 }`. | Directly transitioning `box-shadow` across hover states on 40 visible cards (main-thread repaint storms). |
| **Reduced Motion** | Replace spatial slides and zooms with `100ms linear` opacity crossfade; preserve progress indicators. | Setting `animation: none !important; transition: none !important` globally without testing (breaks JS `transitionend` listeners and hides indeterminate loaders). |

### 5.2 Explicit Failure Modes

1. **Failure Mode: Layout Thrashing & Dropped Frames (`< 60fps`)**
   - **Symptom**: Stuttering drawer slides or choppy card expansions on mid-tier Android devices; elevated INP and Long Animation Frames (LoAF).
   - **Root Cause**: Animating `height`, `width`, `top`, `left`, or reading `offsetHeight` inside a `requestAnimationFrame` write loop (forced synchronous layout).
   - **Deterministic Fix**: Restrict animations to `transform`, `opacity`, and `clip-path`. Batch all DOM reads before DOM writes (FLIP pattern).

2. **Failure Mode: Uninterruptible Gesture Lock**
   - **Symptom**: Tapping to close an opening menu does nothing until the entrance finishes, or the menu teleports back to its start position.
   - **Root Cause**: Driving interactive state with non-interruptible CSS `@keyframes` or disabling pointer events during animation.
   - **Deterministic Fix**: Use CSS `transition` (natively interruptible by the browser compositor) or velocity-preserving spring physics (`useSpringValue`).

3. **Failure Mode: Vestibular Trigger Violation**
   - **Symptom**: Users with `prefers-reduced-motion: reduce` enabled experience parallax scrolling, zoom-in modals, or rotating icons.
   - **Root Cause**: Hardcoding JS animation libraries or CSS transforms without querying `prefers-reduced-motion`.
   - **Deterministic Fix**: Gate every spatial transform and JS spring behind `@media (prefers-reduced-motion: reduce)` and `usePrefersReducedMotion()`, degrading cleanly to `<= 100ms` opacity crossfades.

4. **Failure Mode: Silent Async Microinteraction (Missing Assistive Feedback)**
   - **Symptom**: Sighted users see a toast or icon morph after clicking "Save", while screen-reader users hear nothing and assume the button is broken.
   - **Root Cause**: Rendering visual feedback only, or dynamically mounting a new `aria-live` element with text already inside it (which screen readers ignore).
   - **Deterministic Fix**: Pre-mount a persistent `role="status" aria-live="polite"` container and update its text content upon state transition.

5. **Failure Mode: Mode-Error Trap**
   - **Symptom**: Users accidentally delete or overwrite data because they did not realize the interface was still in bulk-edit or destructive mode.
   - **Root Cause**: Entering a behavioral mode without altering container chrome, lacking a visible mode banner, or failing to bind `Escape` to exit.
   - **Deterministic Fix**: Enforce high-contrast mode banners, explicit "Exit Mode" controls, and `Escape` key dismissal.
