# Neuromarketing & Pre-Attentive Visual Processing

This engineering reference codifies visual neuroscience, pre-attentive perception, oculomotor mechanics, and dual-process cognitive allocation into deterministic UI/UX architecture and front-end specifications.

---

## 1. Theoretical Foundations

### 1.1 Feature Integration Theory (Anne Treisman & Garry Gelade, 1980)

Anne Treisman's **Feature Integration Theory (FIT)** establishes that visual processing operates in two distinct, sequential stages:

1. **Pre-Attentive Stage (Parallel Feature Registration)**: Early visual cortex areas (V1, V2, V4, MT/V5) automatically decompose the retinal image into separate, retinotopic **feature maps** (color, orientation, spatial frequency, motion, curvature, luminance). This stage operates in parallel across the entire visual field within $100\text{–}250\text{ ms}$, independent of set size ($O(1)$).
2. **Focused Attention Stage (Serial Feature Binding)**: Combining two or more features belonging to the same object (for example, locating a *red circle* among *red squares* and *blue circles*) requires a serial "attentional spotlight" scanning a master map of locations. Focused attention binds co-located features into coherent object files. When attention is overloaded or time is constrained, features from neighboring elements miscombine, producing **illusory conjunctions** (e.g., a user misattributing a red error badge on row A to the adjacent status label on row B).

### 1.2 Guided Search 6.0 (Jeremy M. Wolfe, 2021)

Jeremy Wolfe's **Guided Search 6.0 (GS6)** extends FIT by demonstrating that visual search is rarely purely parallel or purely blind serial scanning. Instead, an **activation map** guides the deployment of attention using **five distinct sources of guidance**:

1. **Bottom-Up Salience (Stimulus-Driven)**: Local feature contrast (a high-luminance button on a muted surface, a moving badge in a static viewport).
2. **Top-Down Feature Guidance (User-Driven)**: Active search templates held in working memory (e.g., "find the green Confirm button" or "find the search icon").
3. **Scene Structure & Semantics (Scene Guidance)**: Learned spatial priors about interface anatomy (primary navigation at top/left, search at top-right, primary confirmation at bottom-right of a dialog). Violating scene syntax forces exhaustive search even when visual contrast is high.
4. **Prior History (Priming & Selection History)**: Recently attended features or locations receive temporary activation boosts across consecutive screens.
5. **Value / Reward Association**: Features previously associated with high utility or reward capture attention faster than neutral distractors.

GS6 also introduces the **Functional Visual Field (FVF)** — the area around current fixation from which a specific target can be resolved without making another eye movement — and **Hybrid Search** (simultaneously searching the visual display while matching against a set of candidate items stored in memory).

### 1.3 Visual Thinking for Design (Colin Ware, 2008 / 2021)

Colin Ware frames interface perception as a rapid loop of **visual queries** executed against externalized visual displays. Rather than loading an entire page into memory, the brain uses the screen as an external memory buffer, executing $3\text{–}4$ visual queries per second via eye movements. Effective UI engineering ensures that every primary user task maps directly to a low-level cortical **pop-out channel** so the answer to a visual query emerges before conscious deliberation.

### 1.4 Dual-Process Theory: System 1 vs. System 2 (Daniel Kahneman, 2011)

Daniel Kahneman and Shane Frederick (2002) and Kahneman (*Thinking, Fast and Slow*, 2011) formalize human cognition into two interacting modes:

- **System 1 (Fast, Automatic, Parallel, Associative)**: Operates effortlessly below conscious awareness, driven by pre-attentive visual cues, learned schemas, emotional valence, and cognitive ease. Governs first-impression credibility ($50\text{ ms}$ aesthetic judgment, Lindgaard et al., 2006), visual scanning, and habitual interaction.
- **System 2 (Slow, Effortful, Serial, Deliberative)**: Allocates limited working memory and executive control to analytical comparison, rule verification, error checking, and impulse override. System 2 is metabolically "lazy" and defaults to endorsing System 1's impressions unless explicitly interrupted by surprise, ambiguity, or deliberate interface friction.

---

## 2. Complete Pre-Attentive Visual Attributes Taxonomy

To engineer reliable pop-out perception, designers and engineers must draw exclusively from the **20 empirically verified pre-attentive attributes** organized across **4 sensory groups** (Healey & Enns, 2012; Ware, 2021; Treisman, 1985). No attribute outside these four groups produces reliable $O(1)$ pre-attentive detection.

### 2.1 Group 1: Form (11 Attributes)

| # | Attribute | Cortical / Perceptual Mechanism | Practical UI/UX & DataViz Application | Precision / Engineering Constraint |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Line Orientation** | V1 orientation-selective simple/complex cells | Trend arrows (up/down/flat), sort chevrons, diagonal hazard hatching | Minimum angular separation $\ge 30^\circ$ for rapid pop-out; avoid $> 4$ distinct angles |
| 2 | **Line Length** | Spatial extent detectors in V1/V2 | Bar charts, progress bars, inline spark-bars, skill/quota meters | Most accurate quantitative channel (Cleveland & McGill, 1984); always anchor baseline at `0` |
| 3 | **Line Width / Stroke Weight** | Spatial frequency & edge-width channels | Active navigation underline, emphasized table divider, primary chart series | Require $\ge 2\times$ stroke ratio (e.g., `1px` vs. `2.5px–3px`) to pop out reliably |
| 4 | **Collinearity** | Association field contour integration | Grid alignment, timeline rails, form label/input left-edge alignment | Breaking collinearity by $\ge 8\text{ px}$ creates immediate visual hierarchy or misalignment noise |
| 5 | **Size / Area** | Multi-scale spatial filters | Typographic scale, bubble plots, primary vs. secondary button footprint | Require $\ge 1.5\times$ linear dimension delta (area scales quadratically; never map values to radius alone) |
| 6 | **Curvature** | V4 curvature-tuned neurons | Rounded pill badges among sharp rectangular cards, smooth spline vs. step lines | Effective only when contrast between curved and angular forms is pronounced |
| 7 | **Spatial Grouping / Clustering** | Gestalt proximity integration | Card grids, form fieldsets, segmented action toolbars | Maintain $\ge 2:1$ ratio between inter-group spacing and intra-group spacing |
| 8 | **Added Marks** | Local feature presence/absence asymmetry | Notification dots, required-field asterisks, external-link glyph, unread indicator | Asymmetric search: *presence* of a mark pops out far faster than *absence* of a mark |
| 9 | **Numerosity** | Subitizing visual system (exact count up to 4) | Rating stars, stepper dots, pagination indicators, small item counts | Pre-attentive subitizing holds strictly for $n \le 4$; above 4, users switch to serial counting |
| 10 | **Shape / Form** | V4 / IT contour and geometric templates | Semantic status icons (circle = info, triangle = warning, octagon/square = error) | Limit to $\le 4\text{–}5$ maximally distinct geometric silhouettes; pair with luminance/hue |
| 11 | **Enclosure** | Boundary-defined region grouping | Borders, alert banners, focus rings, highlighted pricing tier cards, modal containers | Strongest grouping cue; overrides proximity and similarity when boundaries are continuous |

### 2.2 Group 2: Color (3 Attributes)

| # | Attribute | Cortical / Perceptual Mechanism | Practical UI/UX & DataViz Application | Precision / Engineering Constraint |
| :-: | :--- | :--- | :--- | :--- |
| 12 | **Hue** | Opponent-process channels (Red–Green, Blue–Yellow) | Categorical series encoding, brand accent isolation, semantic status coding | Never use hue alone (WCAG 2.2 SC 1.4.1); cap categorical hues at $\le 6$ distinct steps; ~8% of males have red–green CVD |
| 13 | **Luminance / Intensity / Value** | Magnocellular achromatic brightness channel | Primary CTA contrast, disabled state dimming, dark/light elevation hierarchy, choropleth intensity | Strongest pre-attentive channel for reading and edge detection; enforce WCAG 2.2 AA ($\ge 4.5:1$ text, $\ge 3:1$ UI) and APCA $L^c$ |
| 14 | **Saturation (Chroma)** | Chromatic purity relative to achromatic gray | Highlighting active focus vs. desaturated neutral chrome, muted background series | Reserve high-chroma OKLCH tokens ($C \ge 0.16$) exclusively for primary actions and critical alerts |

### 2.3 Group 3: Spatial Position (3 Attributes)

| # | Attribute | Cortical / Perceptual Mechanism | Practical UI/UX & DataViz Application | Precision / Engineering Constraint |
| :-: | :--- | :--- | :--- | :--- |
| 15 | **2D Spatial Position** | Retinotopic spatial coordinate mapping | Scatterplots, Kanban lanes, sticky headers, Z/F-pattern anchor placement | Highest-accuracy encoding for quantitative data (Cleveland & McGill); preserves scene guidance |
| 16 | **Stereoscopic Depth** | Binocular disparity (V1/V2/MT) | XR/spatial UI layers, depth-separated HUD elements | Unavailable on standard 2D flat displays; do not rely on binocular disparity for web/mobile |
| 17 | **Convex / Concave Shading (Lighting Direction)** | Shape-from-shading (top-left light-source prior) | Raised interactive buttons vs. recessed input wells, elevation shadows, toggle tracks | Maintain a single consistent global light source (top-down) across all elevation tokens |

### 2.4 Group 4: Motion (3 Attributes)

| # | Attribute | Cortical / Perceptual Mechanism | Practical UI/UX & DataViz Application | Precision / Engineering Constraint |
| :-: | :--- | :--- | :--- | :--- |
| 18 | **Flicker / Pulse** | Magnocellular temporal-transient detectors (strongest in periphery) | Live recording indicator, critical real-time system alert, skeleton loading shimmer | Extremely disruptive to reading; strictly limit to $\le 1$ active element; enforce WCAG 2.2 SC 2.3.1 ($< 3$ flashes/sec) and `prefers-reduced-motion` static fallback |
| 19 | **Direction of Motion** | MT/V5 direction-selective neurons | Drawer slide-in/out revealing spatial origin, toast entry, directional progress | Direction must mirror spatial mental model (e.g., back navigation slides right, forward slides left) |
| 20 | **Velocity** | Temporal-spatial speed tuning in MT/V5 | Ease-out deceleration for entering elements, physics-based scroll momentum, urgency differentiation | Keep micro-transitions within $150\text{–}300\text{ ms}$; avoid continuous high-velocity background motion |

---

## 3. Pop-Out Search ($O(1)$) vs. Conjunctive Search ($O(n)$)

The single most consequential performance distinction in visual UI engineering is whether a user can locate a target via **pop-out search** or is forced into **conjunctive search**.

### 3.1 Quantitative Reaction-Time Models

- **Pop-Out (Feature) Search**: The target differs from all distractors on at least one unique pre-attentive attribute (e.g., one high-chroma button among neutral outlines). Reaction time ($RT$) is constant with respect to the number of distractors ($n$):
  $$RT_{\text{pop-out}}(n) \approx 200\text{–}250\text{ ms}, \quad \frac{d(RT)}{dn} < 5\text{ ms/item}$$
- **Conjunctive Search**: The target shares at least one feature with one subset of distractors and another feature with a second subset (e.g., finding a *solid blue circle* among *solid gray circles* and *hollow blue squares*). Attention must visit items serially:
  $$RT_{\text{conjunctive}}(n) = RT_0 + k \cdot n, \quad k \approx 20\text{–}40\text{ ms/item (target present)}, \; 40\text{–}80\text{ ms/item (target absent)}$$

### 3.2 Engineering Implications

1. **Primary CTA Isolation Rule**: Within any single viewport fold, only **one** element may occupy the highest-salience visual tier (high chroma + high luminance contrast + solid fill enclosure). Giving three buttons the same filled brand accent converts CTA discovery from $O(1)$ pop-out into $O(n)$ conjunctive scanning.
2. **Orthogonal Channel Pairing**: When encoding two independent variables in a dashboard or data table (e.g., *status severity* and *category*), assign them to **orthogonal** cortical channels (e.g., luminance/hue for severity, shape/enclosure for category) rather than overloading two attributes inside the same channel (e.g., two similar hues).
3. **Search Asymmetry Rule**: Users detect the *presence* of a feature (a red dot on an unread row, a check mark on a selected card) in $O(1)$ time, whereas detecting the *absence* of a feature among marked items degrades to $O(n)$ serial search. Always apply the distinguishing mark to the **exception** or **actionable** state, never to the majority baseline state.

---

## 4. Visual Saliency & Oculomotor Mechanics

### 4.1 Retinal Eccentricity Zones

At a typical desktop viewing distance of $57\text{ cm}$ ($1^\circ$ of visual angle $\approx 1\text{ cm}$ on screen):

| Retinal Zone | Visual Angle | Approximate Screen Diameter (at 57 cm) | Sensory Characteristics | UI Placement Rule |
| :--- | :--- | :--- | :--- | :--- |
| **Foveal Vision** | $0^\circ\text{–}2^\circ$ | $\sim 2\text{ cm}$ ($\sim 75\text{ px}$ at 96 DPI) | Peak cone density, $100\%$ visual acuity, full color discrimination | Only place dense text, numeric values, and fine controls where the user is actively fixated |
| **Parafoveal Vision** | $2^\circ\text{–}5^\circ$ | $\sim 5\text{ cm}$ ($\sim 190\text{ px}$) | Rapidly declining acuity; extracts word lengths, layout boundaries, and coarse color | Position inline validation messages, tooltips, and helper cues within $2^\circ\text{–}5^\circ$ of the active input field |
| **Peripheral Vision** | $5^\circ\text{–}180^\circ$ | Beyond $5\text{ cm}$ | Rod-dominated, poor acuity and color, hyper-sensitive to **motion** and **luminance transients** | Never place critical static text errors in a far-corner toast; use subtle luminance/motion only for urgent off-axis alerts |

### 4.2 Eye Movement Physiology

- **Saccades**: Ballistic eye jumps lasting $20\text{–}40\text{ ms}$ at velocities of $300\text{–}700^\circ/\text{s}$, occurring $3\text{–}4$ times per second. During a saccade, **saccadic suppression** temporarily blocks visual input — users are functionally blind during movement.
- **Fixations**: Stable gaze pauses lasting $200\text{–}300\text{ ms}$ on average (rising to $400\text{–}600\text{ ms}$ during high cognitive load or ambiguous UI parsing). All visual information extraction occurs during fixations.
- **Change Blindness Consequence**: Because of saccadic suppression and narrow foveal span, silent DOM updates occurring $> 5^\circ$ away from the user's click target (e.g., an error banner injected at the top of a long form after clicking Submit at the bottom) frequently go completely unnoticed. Always anchor feedback within the user's current foveal/parafoveal field or programmatically move focus with an accessible announcement.

### 4.3 Visual Clutter & Feature Congestion Metrics

Ruth Rosenholtz et al. (2007) quantify visual clutter via two algorithmic metrics:
- **Feature Congestion (FC)**: Measures local covariance of color, luminance contrast, and orientation across spatial scales. High FC predicts degraded target acquisition because the background consumes the same pre-attentive channels needed by the foreground target.
- **Subband Entropy (SE)**: Measures the Shannon entropy required to encode the image across spatial frequency and orientation subbands.

**Operational Viewport Saliency Budget**:
- Maximum **1** primary pop-out anchor (high chroma + solid fill) per viewport fold.
- Maximum **1** active motion/pulse cue across the entire viewport (0 during reading-heavy tasks).
- Minimum **35%–45%** low-entropy negative space around primary conversion and decision clusters to keep Feature Congestion low.

---

## 5. System 1 vs. System 2 UX Allocation Matrix

Great behavioral engineering does not blindly maximize speed everywhere; it allocates cognitive modes deliberately based on risk and reversibility.

| Scenario / Workflow | Target Cognitive Mode | Engineering Objective | Concrete UI Mechanism |
| :--- | :--- | :--- | :--- |
| Hero value scan & primary CTA discovery | **System 1** | Sub-250ms visual hierarchy, zero ambiguity | Isolated primary button token, clear headline-to-CTA spatial grouping, low background clutter |
| Navigation & recurring workspace tasks | **System 1** | Spatial memory & muscle memory | Fixed scene-syntax landmarks, consistent icon + label pairs, predictable keyboard shortcuts |
| Status monitoring & anomaly triage | **System 1 -> System 2 handoff** | $O(1)$ anomaly pop-out, then $O(n)$ detail inspection | Muted baseline rows; red + triangle icon + border enclosure strictly on failed items |
| Multi-tier pricing or plan comparison | **Guided System 2** | Accurate mental model & regret-free selection | Structured comparison grid ($\le 4$ tiers), unit-cost normalization, transparent feature mapping |
| Permanent deletion, financial wire, API key revocation | **Protected System 2** | Interrupt autopilot and verify intent | Deliberate positive friction (type resource name or review explicit impact summary), neutral non-leading button labels, distinct destructive styling |
| Privacy & LGPD consent banner | **Protected System 2** | Informed, uncoerced choice | Equal luminance, size, and enclosure for "Accept all" and "Reject non-essential"; zero chromatic bias toward acceptance |

---

## 6. Practical CSS, HTML & Design-Token Implementation Patterns

### 6.1 CTA Chromatic Isolation & Multi-Channel Alert Hierarchy

```css
/* Tokenized pre-attentive hierarchy: isolate primary CTA via luminance + chroma + enclosure */
:root {
  --surface-canvas: oklch(0.985 0.004 250);
  --surface-muted: oklch(0.945 0.008 250);
  --text-primary: oklch(0.21 0.015 250);
  --cta-primary-bg: oklch(0.52 0.21 255);      /* High chroma + strong luminance contrast */
  --cta-primary-fg: oklch(0.99 0.002 255);     /* WCAG AA >= 4.5:1 verified */
  --cta-secondary-border: oklch(0.72 0.015 250);
  --alert-critical-bg: oklch(0.95 0.03 25);
  --alert-critical-border: oklch(0.55 0.20 25);
  --alert-critical-fg: oklch(0.32 0.14 25);
}

/* Primary action: O(1) pop-out via solid fill + high chroma + elevation */
.btn-primary {
  background: var(--cta-primary-bg);
  color: var(--cta-primary-fg);
  border: 2px solid transparent;
  font-weight: 600;
  box-shadow: 0 2px 6px oklch(0.25 0.08 255 / 0.24);
}

/* Secondary action: intentionally low chroma to prevent conjunctive competition */
.btn-secondary {
  background: transparent;
  color: var(--text-primary);
  border: 1.5px solid var(--cta-secondary-border);
  font-weight: 500;
}

/* Multi-channel alert: luminance + hue + left stroke weight + enclosure (CVD-safe) */
.alert-critical {
  display: grid;
  grid-template-columns: auto 1fr;
  gap: 0.75rem;
  padding: 0.875rem 1rem;
  background: var(--alert-critical-bg);
  color: var(--alert-critical-fg);
  border: 1px solid var(--alert-critical-border);
  border-inline-start-width: 4px; /* Pre-attentive stroke-weight & enclosure cue */
  border-radius: 0.5rem;
}
```

### 6.2 Motion Pre-Attentive Cue with Mandatory `prefers-reduced-motion` Guard

```css
/* Live status pulse: strictly <= 1 per viewport, < 1 Hz (far below WCAG 3 Hz threshold) */
.status-live-dot {
  inline-size: 0.625rem;
  block-size: 0.625rem;
  border-radius: 9999px;
  background: oklch(0.58 0.19 145);
  box-shadow: 0 0 0 0 oklch(0.58 0.19 145 / 0.55);
  animation: live-pulse 2.2s cubic-bezier(0.2, 0.8, 0.2, 1) infinite;
}

@keyframes live-pulse {
  0%   { box-shadow: 0 0 0 0 oklch(0.58 0.19 145 / 0.55); }
  70%  { box-shadow: 0 0 0 8px oklch(0.58 0.19 145 / 0); }
  100% { box-shadow: 0 0 0 0 oklch(0.58 0.19 145 / 0); }
}

/* Mandatory static fallback: replaces motion with high-contrast double-ring enclosure */
@media (prefers-reduced-motion: reduce) {
  .status-live-dot {
    animation: none;
    outline: 2px solid oklch(0.58 0.19 145 / 0.45);
    outline-offset: 2px;
  }
}
```

### 6.3 DataViz Pop-Out Encoding Pattern

```html
<!-- Emphasize the single target series via high chroma + 3px stroke; mute baseline series -->
<figure class="chart-card" aria-labelledby="chart-title">
  <figcaption id="chart-title">
    Checkout Latency (p95): <strong>Checkout v2 (highlighted, 180 ms)</strong> vs. 4 legacy regions
  </figcaption>
  <svg viewBox="0 0 400 160" role="img" aria-describedby="chart-desc">
    <desc id="chart-desc">Line chart showing Checkout v2 flat at 180 ms while four legacy regions average 540 ms.</desc>
    <!-- Baseline context series: low chroma, thin 1.25px stroke -->
    <polyline fill="none" stroke="oklch(0.76 0.01 250)" stroke-width="1.25" points="20,45 140,42 260,50 380,46" />
    <polyline fill="none" stroke="oklch(0.76 0.01 250)" stroke-width="1.25" points="20,58 140,62 260,55 380,60" />
    <!-- Target pop-out series: high chroma, 3px stroke, distinct end-node mark -->
    <polyline fill="none" stroke="oklch(0.52 0.21 255)" stroke-width="3" points="20,124 140,122 260,120 380,118" />
    <circle cx="380" cy="118" r="5" fill="oklch(0.52 0.21 255)" />
  </svg>
</figure>
```

---

## 7. Good vs. Bad Engineering Examples

| Pattern | Good Implementation (Pop-Out & Ethical) | Bad Implementation (Conjunctive / Manipulative) |
| :--- | :--- | :--- |
| **Action Hierarchy** | One solid high-chroma primary button ("Save changes"), one low-chroma ghost/outline secondary button ("Cancel") | Four equally saturated filled buttons ("Upgrade", "Share", "Export", "Save") competing in the same toolbar |
| **Form Error Feedback** | Inline error directly beneath the invalid input (within $2^\circ$ foveal span) using red border + warning triangle icon + `aria-describedby` message | Silent red border without text, or a single summary toast anchored at the top-right corner $15^\circ$ outside foveal focus |
| **Table Exception Scanning** | Neutral gray text for `Healthy` rows; high-contrast red badge + octagon icon exclusively on `Failed` rows (leverages feature-presence asymmetry) | Bright green, blue, yellow, and orange filled pills on every single row (high Feature Congestion; forces $O(n)$ search) |
| **Consent Banner** | Symmetric neutral buttons for "Accept all" and "Reject non-essential" so System 2 governs consent | High-chroma giant "Accept All" button paired with a low-contrast 11px gray "Manage settings" text link (visual misdirection / Sludge) |

---

## 8. Ethical Boundaries, Anti-Patterns & Failure Modes

### 8.1 Ethical Red Line: Visual Misdirection
Using pre-attentive dominance (high chroma, oversized area, peripheral pulse) to steer users toward an option that harms their autonomy or privacy — such as highlighting "Accept all tracking" while camouflaging "Reject all" or "Cancel subscription" — is classified as **Visual Interference / Sludge** and fails the release gate (`../trust-privacy-lgpd-engineering/SKILL.md`).

### 8.2 Catalog of Failure Modes

1. **Saliency Inflation (The "Everything Pops" Collapse)**: When product teams mark every card, badge, promo banner, and button as high-priority, Feature Congestion spikes and *nothing* pops out. Reaction time degrades from $220\text{ ms}$ to $> 1,500\text{ ms}$ serial scanning.
   - *Fix*: Enforce a strict single-anchor saliency budget per viewport fold.
2. **Hue-Only Status Encoding**: Distinguishing active vs. error states solely by green vs. red circles fails completely for protanopia and deuteranopia users (~8% of biological males) and violates WCAG 2.2 SC 1.4.1.
   - *Fix*: Pair hue with luminance delta ($\ge 3:1$), distinct geometric silhouette, and explicit text label.
3. **Peripheral Motion Hijacking**: Adding continuous pulsing badges, auto-playing hero videos, or animated promo tickers in the peripheral field triggers involuntary magnocellular orienting reflexes, interrupting foveal reading and increasing cognitive fatigue.
   - *Fix*: Remove decorative peripheral motion; reserve temporal cues strictly for transient user-initiated feedback or critical live alerts, always gated by `prefers-reduced-motion: reduce`.
4. **System 1 Autopilot on Destructive Actions**: Placing a brightly styled "Delete workspace" button in the exact spatial slot where "Continue" appeared on the prior screen exploits scene-syntax priming and causes catastrophic accidental deletions.
   - *Fix*: Break spatial and chromatic habit on destructive confirmation steps and require deliberate System 2 verification.
5. **Saccadic Blindness to Off-Axis Feedback**: Updating a cart counter or error banner far outside the user's $5^\circ$ parafoveal zone during a button click causes users to repeat clicks, triggering duplicate submissions.
   - *Fix*: Render immediate inline confirmation adjacent to the trigger element and announce via `aria-live="polite"`.
