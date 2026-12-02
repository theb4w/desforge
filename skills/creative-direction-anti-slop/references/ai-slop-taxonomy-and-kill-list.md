# AI Design Slop: Scientific Taxonomy, Detection Heuristics & Kill-List

**AI Design Slop** is the predictable visual, typographic, structural, verbal, and interactive homogenization produced when large language models or hurried teams generate interfaces from unanchored statistical priors instead of brand truth, cross-domain research, and first-principles visual craft.

This manual provides the exhaustive `desforge` classification across all **6 Slop Domains**, maps every pattern directly to deterministic rules in `scripts/audit_design_slop.py`, demonstrates concrete **Bad (AI Slop)** versus **Good (Reference-Grounded Original Craft)** code and copy, and defines non-negotiable remediation protocols.

---

## 1. Scientific Mechanism: LLM Statistical Mode-Collapse in Design

Autoregressive language models generate CSS, JSX, SVG, and marketing prose by sampling high-probability next tokens conditioned on web-scale training corpora. Because public GitHub templates, Tailwind UI kits, SaaS landing-page aggregators, and dark-mode Dribbble showcases dominate web UI code distributions, unguided generation undergoes **distributional mode-collapse**:

1. **Prior Gravity (The Centroid Trap)**: Without explicit constraints derived from Brand Immersion and non-SaaS Reference Deconstruction, token probabilities collapse onto the single most frequent aesthetic cluster on the web: dark slate (`#0f172a`), indigo-violet gradients (`#6366f1` -> `#a855f7`), `Inter` or `Space Grotesk`, `rounded-2xl` frosted glass cards, sparkle emojis, and empty hyperbole (`"Supercharge your workflow"`).
2. **Autoregressive Self-Reinforcement**: Once a single cliché enters the generated context (for example, `#0f172a` or `"Next-generation"`), conditional probability sharply increases the likelihood of every companion cliché in the same training cluster (radial purple hero glow, `backdrop-blur-md`, 3-column pastel-icon card grid, purple-ringed `"Most Popular"` pricing tier).
3. **Commercial & Perceptual Harm**:
   - **Zero Brand Distinctiveness**: Covering the logo renders the product visually indistinguishable from hundreds of unrelated AI startups.
   - **Banner Blindness & Credibility Decay**: Expert buyers immediately recognize uncalibrated template output as low-effort software, undermining perceived reliability (Stanford Web Credibility Guidelines) before reading a single product claim.
   - **Accessibility & Performance Regression**: Stacked `backdrop-filter: blur`, animated conic borders, low-contrast pastel text over dark glows, and centered text walls degrade both WCAG 2.2 AA compliance and Core Web Vitals (INP, CLS).

---

## 2. Domain 1: Chromatic Slop

Chromatic Slop replaces deliberate, brand-derived perceptual colorimetry (OKLCH luminance control, chromatic temperature, and 60-30-10 surface hierarchy) with high-frequency dark-neon defaults.

### 2.1 Complete Chromatic Slop Pattern Catalog

#### 1A. Reflexive Tailwind Indigo/Violet/Purple/Pink Over Generic Slate Dark
- **Exact Mechanism**: Reflexive pairing of `#6366f1` (Indigo-500), `#8b5cf6` (Violet-500), `#a855f7` (Purple-500), `#7c3aed` (Violet-600), or `#ec4899` (Pink-500) accents on `#0f172a`, `#0b0f19`, `#09090b`, or `#020617` backgrounds regardless of industry, audience daylight context, or brand archetype.
- **Objective Detection Heuristic**: `audit_design_slop.py` rule `CHROMATIC_CLICHE_PALETTE` flags co-occurrence of Tailwind violet/indigo/magenta accent hexes or utility classes with generic dark-slate background hexes/classes (`-18` penalty; `-8` penalty for multi-violet cliché clusters even on light backgrounds).

#### 1B. Unmotivated Radial Purple/Cyan Glow Orbs Behind Hero Sections
- **Exact Mechanism**: Dropping oversized, low-opacity `radial-gradient` or `blur-3xl` purple/violet/cyan circular `<div>` orbs behind centered hero headlines to counterfeit visual "depth" and "futurism."
- **Objective Detection Heuristic**: `audit_design_slop.py` rule `CHROMATIC_HERO_GLOW_ORB` detects `radial-gradient` combined with violet/indigo/purple/fuchsia/cyan stops or Tailwind `blur-3xl` + `rounded-full` + cliché accent color utility stacks (`-8` penalty).

#### 1C. Rainbow & Neon `background-clip: text` Headline Gradients
- **Exact Mechanism**: Applying `linear-gradient` across `<h1>` glyphs via `-webkit-background-clip: text; color: transparent;` — reducing glyph luminance predictability, breaking WCAG 2.2 AA contrast at mid-gradient transitions, and screaming generic AI template.
- **Objective Detection Heuristic**: `audit_design_slop.py` rule `CHROMATIC_GRADIENT_TEXT` flags `background-clip: text` / `-webkit-background-clip: text` / `bg-clip-text` paired with `linear-gradient` or `bg-gradient-to-*` (`-10` penalty).

#### 1D. Uncalibrated High-Chroma Accents Violating 60-30-10 Restraint
- **Exact Mechanism**: Flooding > 25% of the viewport with saturated (`OKLCH C > 0.18`) backgrounds, badges, gradients, and borders simultaneously, destroying visual focal hierarchy and triggering sensory fatigue.
- **Objective Detection Heuristic**: Surface chroma budget review paired with `check_color_contrast.py`: **FAIL** if high-chroma accents occupy `> 10%` of viewport surface area or if text placed over accent surfaces falls below `4.5:1` contrast.

#### 1E. Dead Pure-Gray Neutrals Lacking Chromatic Temperature
- **Exact Mechanism**: Using mathematically sterile zero-chroma grays (`#000000`, `#111111`, `#333333`, `#808080`, `#cccccc`, `#ffffff`) with `OKLCH C = 0.000`, creating a flat, lifeless wireframing aesthetic unmoored from the brand's material world.
- **Objective Detection Heuristic**: Inspect neutral token definitions in CSS/DTCG JSON. **FAIL** if neutral scales carry zero intentional hue temperature (`C = 0` across all stops) without an explicit monochrome architectural thesis justification.

### 2.2 Concrete Comparison & Remediation Protocol (Domain 1)

**BAD (Chromatic AI Slop):**
```css
.hero-slop {
  background-color: #0f172a;
  color: #f8fafc;
  position: relative;
}
.hero-slop::before {
  content: "";
  position: absolute;
  width: 600px;
  height: 600px;
  background: radial-gradient(circle, rgba(139, 92, 246, 0.35), rgba(6, 182, 212, 0.08), transparent 70%);
  filter: blur(80px);
}
.hero-slop h1 {
  background: linear-gradient(90deg, #6366f1, #a855f7, #ec4899);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}
```

**GOOD (Reference-Grounded Original Craft — Calibrated OKLCH Mineral Canvas):**
```css
:root {
  --surface-canvas: oklch(0.972 0.008 85);     /* Warm limestone paper ground (60%) */
  --surface-panel: oklch(0.942 0.010 85);      /* Recessed ledger tone (30%) */
  --ink-primary: oklch(0.185 0.012 255);       /* Deep iron-slate ink (15.8:1 contrast) */
  --ink-muted: oklch(0.445 0.014 255);         /* Calibrated secondary ink (6.9:1 contrast) */
  --brand-primary: oklch(0.280 0.045 248);     /* Architectural blueprint navy (<= 8%) */
  --brand-signal: oklch(0.560 0.185 34);       /* Leica/Braun active alert vermilion (<= 2%) */
}
.hero-editorial {
  background-color: var(--surface-canvas);
  color: var(--ink-primary);
  border-bottom: 1px solid oklch(0.840 0.010 85);
}
.hero-editorial h1 {
  color: var(--ink-primary);
}
```

**Remediation Protocol**:
1. Re-anchor canvas polarity (`light`, `warm archival`, `mineral daylight`, or `calibrated dark`) to real user viewing environments from `brand-immersion-dossier.md`.
2. Build an 11-step neutral ramp in OKLCH with subtle brand hue tint (`C = 0.004–0.016`).
3. Delete all hero radial glow pseudo-elements and `background-clip: text` gradients; verify every foreground/background pair via `../visual-foundations-semiotics/scripts/check_color_contrast.py`.

---

## 3. Domain 2: Typographic Slop

Typographic Slop treats type as an invisible browser fallback instead of the primary architectural voice of the brand (which accounts for 70%–90% of interface pixel area).

### 3.1 Complete Typographic Slop Pattern Catalog

#### 2A. Reflexive Unjustified Default Sans (`Inter`, `Roboto`, `Space Grotesk`, `Plus Jakarta Sans`, `Poppins`)
- **Exact Mechanism**: Dropping `Inter` or `Space Grotesk` onto every project without brand justification or pairing contrast, erasing typographic voice across unrelated industries (medical, legal, financial, artisanal, industrial).
- **Objective Detection Heuristic**: `audit_design_slop.py` rule `TYPO_REFLEXIVE_SINGLE_STACK` flags stylesheets or tokens declaring `Inter`, `Space Grotesk`, `Plus Jakarta Sans`, `Poppins`, or `Roboto` without a deliberate contrasting editorial serif, display, or technical monospace family in the project's typography system (`-10` penalty).

#### 2B. Timid H1-to-Body Contrast Ratio
- **Exact Mechanism**: Setting body text to `16px` and hero `<h1>` to `28px–32px` (`1.75x–2.0x` ratio), producing an indecisive, flat page with weak entry point hierarchy.
- **Objective Detection Heuristic**: Compare `H1` computed font-size to body base size. **FAIL** on landing/editorial hero views when `H1 / body < 2.25` on desktop viewports (`>= 1024px`). Generate deterministic modular ratios with `../visual-foundations-semiotics/scripts/generate_type_scale.py`.

#### 2C. Lazy Center-Aligned Body Paragraphs Exceeding 3 Lines
- **Exact Mechanism**: Applying `text-align: center` indiscriminately to multi-sentence descriptions, feature explanations, and hero subheads (`> 3` lines), creating ragged left edges that disrupt saccadic eye return sweeps and slow reading speed.
- **Objective Detection Heuristic**: `audit_design_slop.py` rule `TYPO_CENTERED_WALL` flags `<p>` elements with `text-center` or `text-align: center` whose text exceeds 160 characters (`-6` penalty per violation).

#### 2D. Missing Typographic Pairing Tension
- **Exact Mechanism**: Using one uniform grotesque sans-serif across editorial headlines, body copy, metadata labels, code/IDs, and financial figures, eliminating semantic role differentiation.
- **Objective Detection Heuristic**: Inspect typography tokens for functional role separation (Display/Editorial vs. UI/Body vs. Technical/Data Monospace). **FAIL** if distinct semantic roles collapse into a single undifferentiated family without an explicit Swiss International mono-family grid thesis.

#### 2E. Missing Tabular Numerals (`tabular-nums`) on Quantitative Data
- **Exact Mechanism**: Rendering metrics, KPI counters, prices, timestamps, and table columns with proportional digits (`1` narrower than `8`), causing ragged decimal columns and horizontal layout jitter during live updates.
- **Objective Detection Heuristic**: Audit CSS for `.kpi`, `table`, `td`, `[data-numeric]`, and price elements. **FAIL** if `font-variant-numeric: tabular-nums` (or Tailwind `tabular-nums`) is absent on numerical data displays.

#### 2F. Unadjusted Default Tracking on Large Display Headlines
- **Exact Mechanism**: Leaving `letter-spacing: 0` on large `48px–72px` display headlines (making glyphs float loosely apart) or failing to apply positive tracking (`+0.06em` to `+0.10em`) on small uppercase micro-labels.
- **Objective Detection Heuristic**: Inspect display headline CSS rules (`>= 2.25rem`). **FAIL** if display headings lack calibrated negative tracking (`-0.015em` to `-0.035em`) and tightened line-height (`1.05`–`1.18`).

### 3.2 Concrete Comparison & Remediation Protocol (Domain 2)

**BAD (Typographic AI Slop):**
```css
body {
  font-family: "Inter", sans-serif;
  font-size: 16px;
}
.hero-title {
  font-size: 32px;
  font-weight: 700;
  line-height: 1.4;
  text-align: center;
}
.hero-copy {
  text-align: center;
  max-width: 780px;
  margin: 0 auto;
}
.price-cell {
  font-size: 15px;
}
```

**GOOD (Reference-Grounded Original Craft — Calibrated Role Pairing & Modular Scale):**
```css
:root {
  --font-display: "Newsreader", "Iowan Old Style", Georgia, serif;
  --font-ui: "IBM Plex Sans", -apple-system, BlinkMacSystemFont, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, SFMono-Regular, monospace;
}
body {
  font-family: var(--font-ui);
  font-size: 1rem;
  line-height: 1.55;
}
.hero-title {
  font-family: var(--font-display);
  font-size: clamp(2.5rem, 4.4vw, 4rem);
  font-weight: 500;
  line-height: 1.08;
  letter-spacing: -0.025em;
  text-align: left;
  max-width: 18ch;
}
.hero-copy {
  text-align: left;
  max-width: 58ch;
  line-height: 1.6;
}
.metric-cell {
  font-family: var(--font-mono);
  font-variant-numeric: tabular-nums;
  text-align: right;
}
```

**Remediation Protocol**:
1. Select a purposeful pairing grounded in the locked Creative Thesis (for example, Editorial Serif + Technical Sans + Mono, or Incised Display + Neo-Grotesk + Mono).
2. Run `../visual-foundations-semiotics/scripts/generate_type_scale.py` to generate exact `rem` and `clamp()` tokens with `H1/body >= 2.5x`.
3. Left-align all multi-line prose (`<= 65ch`), tighten display tracking/leading, and enforce `font-variant-numeric: tabular-nums` globally on tables, prices, timestamps, and metrics.

---

## 4. Domain 3: Layout & Structural Slop

Layout Slop clones one overworked marketing wireframe regardless of the product's actual buyer decision journey, information architecture, or spatial affordances.

### 4.1 Complete Layout & Structural Slop Pattern Catalog

#### 3A. The Canonical LLM SaaS Clone Sequence (10-Block Monoculture)
- **Exact Mechanism**: Mindlessly emitting the identical vertical sequence on every product landing page:
  1. Centered translucent pill eyebrow badge (`"✨ Announcing v2.0"`)
  2. Centered gradient-clipped `<h1>` headline
  3. Centered dual CTA buttons (`"Get Started Free"` + `"Book a Demo"`)
  4. Centered tilted/glowing generic dashboard screenshot
  5. Monotone grayscale `"Trusted by 10,000+ teams"` logo strip
  6. Symmetric 3-column icon-in-circle-card feature grid
  7. Generic `rounded-2xl` bento grid with fake mini-charts
  8. 3-column pricing table with a purple border ring and `"Most Popular"` pill on Tier 2
  9. Generic centered FAQ accordion
  10. Oversized 4-column dark footer
- **Objective Detection Heuristic**: `audit_design_slop.py` rule `LAYOUT_SAAS_CLONE_SEQUENCE` flags deliverables stacking `>= 3` signature clone markers simultaneously (glowing pill eyebrow + dual generic CTAs + `"Most Popular"` pricing highlight + logo strip + 3-col bento grid) (`-10` penalty).

#### 3B. Monotonous Equal-Weight Card Soup
- **Exact Mechanism**: Wrapping every piece of content (features, stats, quotes, specs, steps) in identical bordered boxes of equal visual weight, erasing macro-to-micro hierarchy and forcing linear scanning.
- **Objective Detection Heuristic**: Audit section compositions across the viewport. **FAIL** if two consecutive vertical sections repeat the exact same equal-width card grid geometry without typographic, proportional, or structural variation.

#### 3C. Gratuitous `backdrop-filter: blur` Glassmorphism Over Noisy/Dark Surfaces
- **Exact Mechanism**: Applying `backdrop-filter: blur(12px–24px)` and `rgba(255, 255, 255, 0.05)` borders to static content cards, pricing tiles, and hero panels that never scroll over dynamic media — muddying contrast and creating expensive GPU compositor repaints.
- **Objective Detection Heuristic**: `audit_design_slop.py` rule `SURFACE_BLUR_OVERUSE` fires when either a single file reaches `>= 3` hits (`backdropBlurPerFile`) or the audited bundle has `>= 3` total hits with bundle density `>= 1.5` hits per markup/style file (`backdropBlurBundleDensity`, `-10` penalty). Reserve translucent blur strictly for transient floating chrome (sticky toolbars or modal scrims) verified for `>= 4.5:1` worst-case contrast.

#### 3D. Uniform `16px`/`24px` (`rounded-2xl`/`rounded-3xl`) Border-Radius Everywhere
- **Exact Mechanism**: Slapping `border-radius: 16px` or `24px` uniformly on outer wrappers, inner nested cards, buttons, badges, and inputs without respecting brand geometry or mathematical concentric nesting (`R_inner = max(0, R_outer - padding)`).
- **Objective Detection Heuristic**: `audit_design_slop.py` rule `LAYOUT_ROUNDED_BENTO_SLOP` fires when either a single file reaches `>= 4` uniform `rounded-2xl`/`rounded-3xl`/`16px|20px|24px` hits (`roundedBentoPerFile`) or the audited bundle has `>= 4` total hits with bundle density `>= 2.5` hits per markup/style file (`roundedBentoBundleDensity`, `-8` penalty).

### 4.2 Concrete Comparison & Remediation Protocol (Domain 3)

**BAD (Layout & Structural AI Slop):**
```html
<section class="bg-slate-950 py-24 text-center">
  <span class="rounded-full bg-indigo-500/10 border border-indigo-400/30 px-4 py-1 text-indigo-300">
    ✨ Introducing Cairn AI 2.0
  </span>
  <h1 class="bg-gradient-to-r from-indigo-400 to-pink-400 bg-clip-text text-transparent">
    Next-Generation Bridge Analytics
  </h1>
  <div class="grid grid-cols-3 gap-6 mt-12">
    <div class="rounded-2xl bg-white/5 backdrop-blur-md border border-white/10 p-6">Card 1</div>
    <div class="rounded-2xl bg-white/5 backdrop-blur-md border border-white/10 p-6">Card 2</div>
    <div class="rounded-2xl bg-white/5 backdrop-blur-md border border-white/10 p-6">Card 3</div>
  </div>
</section>
```

**GOOD (Reference-Grounded Original Craft — Asymmetric Editorial Ledger Grid):**
```html
<section class="survey-hero" aria-labelledby="survey-hero-heading">
  <div class="survey-hero__grid">
    <header class="survey-hero__statement">
      <p class="eyebrow-index">SYSTEM SPEC // ISO 18649 TELEMETRY</p>
      <h1 id="survey-hero-heading">Continuous strain telemetry for long-span bridges.</h1>
      <p class="survey-hero__lead">
        Detect micro-fracture drift at 0.02 mm resolution across 240 live sensor nodes
        with zero field recalibration downtime.
      </p>
      <div class="survey-hero__actions">
        <a href="/field-report" class="btn-primary">Inspect sample span report</a>
        <a href="/specs" class="btn-outline">Read sensor datasheet (PDF)</a>
      </div>
    </header>
    <figure class="survey-hero__instrument" aria-label="Live Golden Gate Span B strain profile">
      <figcaption class="instrument-caption">SPAN 04-N · LIVE DEFLECTION · 14.82 MPa</figcaption>
      <table class="telemetry-ledger">
        <thead><tr><th>Node</th><th>Axis</th><th>Load (kN)</th><th>Margin</th></tr></thead>
        <tbody>
          <tr><td>SG-104</td><td>Z-Vert</td><td>412.6</td><td>94.2%</td></tr>
          <tr><td>SG-108</td><td>X-Shear</td><td>198.4</td><td>97.8%</td></tr>
        </tbody>
      </table>
    </figure>
  </div>
</section>
```

**Remediation Protocol**:
1. Break the 10-block clone sequence by architecting page cadence directly from customer decision stages (`../content-ux-writing-copy/SKILL.md` and `../information-architecture-patterns/SKILL.md`).
2. Alternate structural rhythms across sections: asymmetric split hero -> full-bleed technical specification ledger -> two-column editorial evidence block -> interactive proof table.
3. Strip `backdrop-filter: blur` from all static containers; derive a concentric radius scale (`radius.container`, `radius.card`, `radius.control`) obeying `R_inner = max(0, R_outer - padding)`.

---

## 5. Domain 4: Iconographic & Ornamental Slop

Ornamental Slop inserts cheap visual noise to compensate for weak typography, poor grid composition, or missing product evidence.

### 5.1 Complete Iconographic & Ornamental Slop Pattern Catalog

#### 4A. Raw Emojis Used as UI Icons or Section Markers
- **Exact Mechanism**: Injecting Unicode emojis (`✨`, `🚀`, `⚡`, `🔥`, `💡`, `🎯`) into headings, navigation tabs, feature lists, status badges, or CTA labels — rendering inconsistently across Windows, macOS, iOS, and Android, breaking stroke harmony, and reading immediately as raw LLM markdown output.
- **Objective Detection Heuristic**: `audit_design_slop.py` rule `ORNAMENTAL_EMOJI` flags every occurrence of `✨`, `🚀`, `⚡`, `🔥`, `💡`, and `🎯` inside UI source files (`.tsx`, `.jsx`, `.html`, `.css`, `.md`, `.json`) (`-4` per hit, capped at `-16`).

#### 4B. Pastel Circular Icon Containers Repeated Identically on Every Card
- **Exact Mechanism**: Placing generic Lucide/Heroicons glyphs inside identical `48x48px` pastel-tinted circles (`bg-indigo-100 text-indigo-600 rounded-full` or `bg-purple-500/20 rounded-xl`) at the top-left of every card in a grid — creating visual wallpaper that adds zero semantic scannability.
- **Objective Detection Heuristic**: Inspect feature/benefit grids. **FAIL** when `>= 3` sibling cards repeat identical tinted circular/squircle icon badges without distinct functional encoding or schematic proof.

#### 4C. Abstract Meaningless SVG Blobs, Sine Waves, and Mesh Backgrounds
- **Exact Mechanism**: Inserting amorphous organic SVG blobs, wavy section dividers, or multi-stop CSS mesh clouds behind content solely to "fill whitespace."
- **Objective Detection Heuristic**: Audit decorative `<svg>` assets lacking `role="img"` informational content. **FAIL** if decorative organic blobs or wave dividers exceed 10% of section height without direct brand-system geometric lineage.

#### 4D. Glossy Generic 3D Shapes (Floating Toruses, Glass Spheres, Isometric Cubes)
- **Exact Mechanism**: Embedding stock glossy 3D clay/glass primitives (floating chrome rings, translucent spheres, pastel isometric cubes) unrelated to what the software actually does.
- **Objective Detection Heuristic**: Visual evidence audit (`../content-ux-writing-copy/references/visual-storytelling-product-evidence.md`). **FAIL** if hero or feature visuals depict generic 3D geometry instead of real product artifacts, verifiable schematics, or domain photography.

#### 4E. Cliché AI Sparkle / Four-Point Star Icons Attached to Unrelated Features
- **Exact Mechanism**: Stamping the ubiquitous four-point "magic sparkles" icon (`Sparkles`, `Wand2`) onto buttons, search bars, filters, and section titles as generic visual shorthand for "smart" software.
- **Objective Detection Heuristic**: Audit icon imports and SVG labels. **FAIL** if sparkle/magic-wand iconography appears on deterministic actions (filter, sort, export, report, calculate) or more than once per viewport.

### 5.2 Concrete Comparison & Remediation Protocol (Domain 4)

**BAD (Iconographic & Ornamental AI Slop):**
```jsx
<div className="feature-card">
  <div className="h-12 w-12 rounded-full bg-purple-500/20 flex items-center justify-center">
    <span>⚡</span>
  </div>
  <h3>🚀 Blazing-Fast Insights ✨</h3>
  <p>AI-powered magic that unlocks hidden potential automatically.</p>
</div>
```

**GOOD (Reference-Grounded Original Craft — Indexed Schematic Structure & Unified Stroke Grid):**
```jsx
<article className="spec-item">
  <header className="spec-item__meta">
    <span className="spec-index" aria-hidden="true">01</span>
    <svg className="spec-glyph" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" aria-hidden="true">
      <path d="M3 12h4l3-7 4 14 3-7h4" strokeLinecap="square" strokeLinejoin="miter" />
    </svg>
  </header>
  <h3>Sub-millisecond strain anomaly alerts</h3>
  <p>Streams 1,000 Hz accelerometer telemetry and isolates resonant drift within 80 ms.</p>
</article>
```

**Remediation Protocol**:
1. Purge all raw Unicode emojis (`✨`, `🚀`, `⚡`, `🔥`, `💡`, `🎯`) from interface chrome, headings, and marketing copy.
2. Replace pastel icon circles with crisp typographic indices (`01`, `02`, `03`), unified-stroke SVG icons adhering to a strict 24x24px optical grid (`../brand-assets-visual-systems/SKILL.md`), or real domain micro-diagrams.
3. Replace abstract blobs, glossy 3D props, and sparkle icons with authentic product evidence (annotated UI frames, live data artifacts, architectural schematics, or documentary photography).

---

## 6. Domain 5: Verbal & Copy Slop

Verbal Slop destroys product credibility faster than any CSS flaw. Even a visually refined layout collapses into obvious AI output when headlines and microcopy rely on empty high-perplexity LLM buzzwords.

### 6.1 Complete Verbal & Copy Slop Pattern Catalog

#### 5A. Hollow Statistical LLM Buzzwords (Mandatory Kill-List)
The following phrases carry near-zero informational entropy and are **strictly prohibited** across headlines, subheads, feature descriptions, CTAs, and documentation:
- `Supercharge` / `Supercharge your...`
- `Elevate` / `Elevate your...`
- `Revolutionize` / `Revolutionary`
- `Unlock the power of` / `Unleash the power of` / `Harness the power of`
- `Seamless` / `Seamlessly`
- `Cutting-edge`
- `Next-generation` / `Next-gen`
- `Game-changing` / `Game-changer`
- `Transform your workflow` / `Transform the way you...`
- `Empowering teams` / `Empower your...`
- `Delve` / `Delve into`
- `Tapestry` / `Rich tapestry`
- `Holistic` / `Holistic solution`
- `Streamline effortlessly` / `Effortlessly streamline`
- `Frictionless synergy` / `Robust scalable solution`

- **Objective Detection Heuristic**: `audit_design_slop.py` rule `VERBAL_CLICHE` matches every term in this kill-list case-insensitively across `.html`, `.tsx`, `.jsx`, `.ts`, `.js`, `.md`, and `.json` deliverables (`-4` per unique phrase hit, capped at `-24`).

#### 5B. Adjective Stacking With Zero Product Proof
- **Exact Mechanism**: Stacking vague evaluative modifiers (`"intuitive, powerful, modern, all-in-one, enterprise-grade, lightning-fast platform"`) while omitting what the software actually ingests, computes, integrates with, or outputs.
- **Objective Detection Heuristic**: Noun-to-Verb-to-Evidence check (`../content-ux-writing-copy/references/direct-response-copywriting.md`). **FAIL** if a hero headline + subhead contains `>= 3` subjective adjectives and `0` concrete mechanisms, quantities, units, or named workflows.

#### 5C. Fake Generic Testimonials & Placeholder Personas
- **Exact Mechanism**: Inventing synthetic social proof using cliché LLM names and inflated titles (`"Sarah J., VP of Innovation at TechCorp"`, `"Alex M., Head of Growth at AcmeFlow"`, `"Marcus Chen, CTO at NexusAI"`) paired with generic praise (`"This tool completely transformed our workflow overnight!"`).
- **Objective Detection Heuristic**: `audit_design_slop.py` rule `VERBAL_FAKE_TESTIMONIAL` detects synthetic persona patterns (`VP of Innovation`, `TechCorp`, `AcmeFlow`, `NexusAI`, `Sarah J.`, `completely transformed our workflow`) (`-12` penalty). When customer testimonials are unavailable prior to launch, omit testimonial strips entirely and replace them with verifiable product benchmarks, methodology specs, or open technical documentation.

### 6.2 Concrete Comparison & Remediation Protocol (Domain 5)

**BAD (Verbal AI Slop):**
```html
<header>
  <h1>Supercharge Your Infrastructure With Next-Generation AI</h1>
  <p>
    Unlock the power of seamless, cutting-edge analytics to elevate your engineering team,
    transform your workflow, and streamline effortlessly with a holistic, game-changing platform.
  </p>
  <blockquote>
    "This revolutionary tool empowered our team overnight!"
    — Sarah J., VP of Innovation at TechCorp
  </blockquote>
</header>
```

**GOOD (Reference-Grounded Original Craft — Mechanism & Evidence-First Copy):**
```html
<header>
  <h1>Continuous load telemetry for steel and concrete bridges.</h1>
  <p>
    Stream 1,000 Hz fiber-optic strain gauges directly into AASHTO inspection logs.
    Cut manual span load-rating preparation from 14 engineering hours to 22 minutes.
  </p>
  <dl class="verified-benchmarks">
    <div><dt>Sampling Latency</dt><dd>18 ms p99 (field gateway to dashboard)</dd></div>
    <div><dt>Battery Autonomy</dt><dd>5.2 years on solar-buffered LiFePO4 nodes</dd></div>
    <div><dt>Compliance Export</dt><dd>Direct NBIS &amp; ISO 18649 XML ledger</dd></div>
  </dl>
</header>
```

**Remediation Protocol**:
1. Run `audit_design_slop.py` to list every banned cliché line by line.
2. Rewrite every flagged sentence using the **Mechanism -> Metric -> Outcome** formula: name the concrete input/mechanism, attach a verified quantity or physical unit, and state the observable operational outcome.
3. Delete all synthetic testimonials; never fabricate customer quotes or logos.

---

## 7. Domain 6: Interaction & UX Slop

Interaction Slop adds restless decorative motion, unrequested AI chrome, or shallow aesthetic imitation of famous developer tools while neglecting the real user's operational states.

### 7.1 Complete Interaction & UX Slop Pattern Catalog

#### 6A. Gratuitous Floating, Bouncing, or Pulsing Hero Elements
- **Exact Mechanism**: Attaching continuous CSS keyframe bobbing (`translateY(-10px)` infinite), `animate-bounce` arrows/badges, or `animate-pulse` decorative icons to static hero cards and marketing badges — stealing peripheral visual attention (pre-attentive motion capture) away from reading and violating vestibular comfort.
- **Objective Detection Heuristic**: `audit_design_slop.py` rule `INTERACTION_DECORATIVE_MOTION` flags `animate-bounce`, non-skeleton `animate-pulse`, and infinite vertical float keyframes (`translateY` inside `infinite` animations) (`-8` penalty).

#### 6B. Neon Animated Conic-Gradient / Beam Card Borders
- **Exact Mechanism**: Using rotating `@property --angle` `conic-gradient` borders or shooting neon light beams tracing around static feature cards, creating visual casino glare and sustained main-thread/GPU overhead.
- **Objective Detection Heuristic**: `audit_design_slop.py` rule `INTERACTION_CONIC_BEAM_BORDER` flags `conic-gradient` combined with `@keyframes` rotation or `animation:` on card/border selectors (`-8` penalty).

#### 6C. Unrequested Floating AI Chat-Assistant Bubbles
- **Exact Mechanism**: Injecting a persistent bottom-right glowing purple sparkle chat orb (`"Ask AI Assistant ✨"`) on pages where no conversational workflow was requested, obscuring page controls, mobile sticky footers, and keyboard tab order.
- **Objective Detection Heuristic**: `audit_design_slop.py` rule `INTERACTION_FLOATING_AI_CHAT` flags fixed bottom-right floating AI chat widgets (`Ask AI`, `AI Assistant`, `chat-bubble` paired with `position: fixed` / `fixed bottom-`) when not part of an explicitly specified support/copilot JTBD (`-8` penalty).

#### 6D. Shallow Linear/Stripe/Notion Visual Mimicry Detached from Domain JTBD
- **Exact Mechanism**: Copying Linear's ultra-dark keyboard-first purple-tinted chrome onto a senior-citizen telehealth portal, or copying Stripe's slanted rainbow WebGL canvas onto a municipal civil-engineering inspection ledger, ignoring user context, daylight legibility, and mental models.
- **Objective Detection Heuristic**: Lineage verification (`--check-lineage`) + Domain Context check. **FAIL** if interface polarity, density, and visual grammar trace back to a single famous SaaS benchmark rather than documented Brand Immersion and `>= 50%` cross-domain references.

#### 6E. Missing Operational Screen States (Happy-Path-Only Mockups)
- **Exact Mechanism**: Designing only the populated, clean "screenshot state" while omitting Empty States (first-run guidance), Loading/Skeleton States (layout-stable CLS = 0), Partial/Degraded States (stale sensor / partial API failure), Inline Validation Errors (actionable recovery), and Offline/Retry States.
- **Objective Detection Heuristic**: Screen State Completeness Audit (`../information-architecture-patterns/references/screen-states-and-core-flows.md`). **FAIL** any application component or flow handoff lacking explicit specifications for all 5 operational states (`empty`, `loading`, `error`, `partial`, `offline`).

### 7.2 Concrete Comparison & Remediation Protocol (Domain 6)

**BAD (Interaction & UX AI Slop):**
```css
.bento-card {
  position: relative;
  animation: heroFloat 3s ease-in-out infinite;
  border: 2px solid transparent;
  background: linear-gradient(#0f172a, #0f172a) padding-box,
              conic-gradient(from var(--angle), #6366f1, #ec4899, #06b6d4, #6366f1) border-box;
  animation: spinBorder 4s linear infinite;
}
```
```jsx
<button className="fixed bottom-6 right-6 rounded-full bg-purple-600 animate-bounce p-4">
  ✨ Ask AI Assistant
</button>
```

**GOOD (Reference-Grounded Original Craft — Purposeful Detent State & Complete Operational States):**
```css
.ledger-row {
  border-bottom: 1px solid var(--border-hairline);
  transition: background-color 120ms cubic-bezier(0.2, 0, 0, 1);
}
.ledger-row:hover {
  background-color: var(--surface-hover);
}
.ledger-row:focus-visible {
  outline: 2px solid var(--brand-primary);
  outline-offset: -2px;
}
@media (prefers-reduced-motion: reduce) {
  .ledger-row {
    transition: none;
  }
}
```
```tsx
function SensorLedger({ state, rows, onRetry }: SensorLedgerProps) {
  if (state === "loading") return <LedgerSkeleton rows={6} />;
  if (state === "error") {
    return (
      <div role="alert" className="state-banner state-banner--error">
        <p>Gateway telemetry unavailable (HTTP 503). Last verified snapshot: 14:22 UTC.</p>
        <button type="button" onClick={onRetry}>Retry sensor poll</button>
      </div>
    );
  }
  if (rows.length === 0) {
    return (
      <div className="state-empty">
        <h2>No strain nodes registered for Span 04-N</h2>
        <p>Import a CSV sensor manifest or connect an active MQTT field gateway.</p>
        <a href="/nodes/import" className="btn-primary">Import sensor manifest</a>
      </div>
    );
  }
  return <LedgerTable rows={rows} />;
}
```

**Remediation Protocol**:
1. Delete all infinite floating/bouncing animations, animated conic-gradient borders, and unrequested floating AI chat bubbles.
2. Restrict motion exclusively to purposeful state transitions (`100ms–240ms`), feedback confirmations, and spatial continuity, paired with `@media (prefers-reduced-motion: reduce)`.
3. Ship all five operational states (`empty`, `loading`, `error`, `partial`, `offline`) for every data-bearing view.

---

## 8. Master Anti-Slop Kill-List & Deterministic Audit Gate

All deliverables passing through `desforge` MUST execute `python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py <targets> --check-lineage <docs-dir>` and clear **Score >= 80 / 100** with **Lineage = PASS**.

| Slop Domain | Deterministic Rule Code | Primary Automated Signal | Max Penalty | Remediation Action |
| :--- | :--- | :--- | :---: | :--- |
| **1. Chromatic** | `CHROMATIC_CLICHE_PALETTE` | Tailwind Indigo/Violet/Pink + Generic Slate Dark co-occurrence | `-18` | Derive OKLCH surface & signal palette from Brand Immersion + References. |
| **1. Chromatic** | `CHROMATIC_GRADIENT_TEXT` | `background-clip: text` / `bg-clip-text` paired with `linear-gradient` | `-10` | Replace with solid high-contrast ink verified via `check_color_contrast.py`. |
| **1. Chromatic** | `CHROMATIC_HERO_GLOW_ORB` | Radial purple/cyan glow orbs or `blur-3xl` rounded neon blobs | `-8` | Remove radial bloom; create hierarchy via typography, grid, and tonal surfaces. |
| **2. Typographic** | `TYPO_REFLEXIVE_SINGLE_STACK` | `Inter`/`Space Grotesk`/`Plus Jakarta Sans`/`Poppins`/`Roboto` without pairing | `-10` | Introduce deliberate display/serif/mono pairing tied to Creative Thesis. |
| **2. Typographic** | `TYPO_CENTERED_WALL` | Centered `<p>` body paragraphs exceeding 160 characters | `-6` | Left-align prose (`<= 65ch`) for clean saccadic reading rhythm. |
| **3. Layout** | `SURFACE_BLUR_OVERUSE` | `>= 3` `backdrop-blur` hits in one file or bundle density `>= 1.5`/file (`>= 3` total) | `-10` | Replace static glassmorphism with opaque tonal layering and `1px` rules. |
| **3. Layout** | `LAYOUT_ROUNDED_BENTO_SLOP` | `>= 4` uniform `rounded-2xl`/`3xl`/`16px–24px` hits in one file or density `>= 2.5`/file (`>= 4` total) | `-8` | Establish concentric brand-derived radius scale (`R_inner = max(0, R_outer - p)`). |
| **3. Layout** | `LAYOUT_SAAS_CLONE_SEQUENCE` | Co-occurring pill eyebrow + gradient hero + `"Most Popular"` + 3-col cards | `-10` | Rebuild section cadence from buyer JTBD and asymmetric editorial hierarchy. |
| **4. Ornamental** | `ORNAMENTAL_EMOJI` | Raw `✨`, `🚀`, `⚡`, `🔥`, `💡`, `🎯` in UI code or headings | `-16` | Replace with unified-stroke SVGs, typographic indices, or product proof. |
| **5. Verbal** | `VERBAL_CLICHE` | Banned LLM buzzwords (`Supercharge`, `Elevate`, `Revolutionize`, `Seamless`, `Delve`, `Tapestry`, `Holistic`) | `-24` | Rewrite using concrete Mechanism -> Metric -> Outcome engineering prose. |
| **5. Verbal** | `VERBAL_FAKE_TESTIMONIAL` | Fabricated personas (`Sarah J.`, `VP of Innovation`, `TechCorp`) | `-12` | Delete fake proof; display verifiable benchmarks or real audited quotes. |
| **6. Interaction** | `INTERACTION_DECORATIVE_MOTION` | `animate-bounce`, decorative `animate-pulse`, infinite floating transforms | `-8` | Restrict motion to functional transitions (`<= 240ms`) + `prefers-reduced-motion`. |
| **6. Interaction** | `INTERACTION_CONIC_BEAM_BORDER` | Animated rotating `conic-gradient` card borders | `-8` | Replace with static crisp borders and accessible `:focus-visible` states. |
| **6. Interaction** | `INTERACTION_FLOATING_AI_CHAT` | Unrequested fixed bottom-right AI assistant sparkle orb | `-8` | Remove intrusive floating bubble; integrate help cleanly into IA navigation. |
| **Lineage Gate** | `LINEAGE_PILLARS` | Missing any of the 5 research-first creative direction pillars | `Hard FAIL` | Complete Immersion, Saturation Audit, Cross-Domain Deconstruction, 3 Territories, Lineage Table. |

---

## 9. Four-Step Anti-Slop Refactoring Loop & Over-Correction Guards

When auditing an existing UI or landing page that scores `< 80/100`:

1. **Triage by Structural Leverage**: Fix **Lineage** and **Layout/Chromatic polarity** first, then **Typography**, then **Verbal Copy**, and finally **Ornamental/Interaction** details. Patching buzzwords on top of a purple-slate glassmorphic clone still yields derivative output.
2. **Trace Every Replacement**: Every removed slop element must be replaced by a traceable choice documented in the Concept-to-Token Lineage Table — never swapped for a second ungrounded cliché (such as replacing purple neon with cyan matrix green).
3. **Run Dual Verification Gates**:
   - Originality gate: `python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py <targets> --check-lineage <docs-dir>`
   - Perceptual accessibility gate: `python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py --fg "#161920" --bg "#f7f5f0"`
4. **Guard Against Over-Correction Failure Modes**:
   - *Anti-Slop Brutalism Trap*: Stripping all warmth, spacing, and hierarchy into raw unstyled Times New Roman HTML merely to look "non-AI" violates craft rigor and user trust.
   - *Legibility Sacrifice Trap*: Choosing ultra-thin decorative serifs or eccentric low-contrast color combinations sacrifices WCAG 2.2 AA compliance. Originality MUST coexist with effortless comprehension and `>= 4.5:1` readability.

---

## 10. Calibrating Large-Codebase Heuristics & `.desforgerc.json` Justified Exceptions

Static slop heuristics that trigger cleanly on a single landing-page prototype can produce false positives when run across a 40-file production application. `audit_design_slop.py` eliminates multi-file noise without weakening slop enforcement through two mechanisms: **per-file plus bundle-density calibration** and **rationale-gated `.desforgerc.json` project configuration**.

### 10.1 Per-File Concentration vs. Bundle-Density Thresholds

In a multi-file UI repository, using one `rounded-2xl` dialog container across four separate modal components or one `backdrop-blur-md` utility across three separate sticky toolbars is legitimate structural usage, not bento glassmorphism slop. Raw bundle-wide hit sums conflate dispersed utility usage with concentrated template slop.

To separate true slop hotspots from normal component libraries, `audit_design_slop.py` counts audited markup and style files as `markup_style_files = max(1, count of .css, .scss, .html, .tsx, and .jsx files audited)` and evaluates both **peak per-file concentration** and **normalized bundle density**:

| Rule ID | Per-File Trigger (`OR`) | Bundle-Density Trigger | Default Thresholds |
| :--- | :--- | :--- | :--- |
| `LAYOUT_ROUNDED_BENTO_SLOP` | `max(hits_per_file) >= roundedBentoPerFile` | `total_hits >= 4` AND `total_hits / markup_style_files >= roundedBentoBundleDensity` | `roundedBentoPerFile = 4`, `roundedBentoBundleDensity = 2.5` |
| `SURFACE_BLUR_OVERUSE` | `max(hits_per_file) >= backdropBlurPerFile` | `total_hits >= 3` AND `total_hits / markup_style_files >= backdropBlurBundleDensity` | `backdropBlurPerFile = 3`, `backdropBlurBundleDensity = 1.5` |
| `CHROMATIC_CLICHE_PALETTE` (accent cluster) | `accent_hits >= accentClusterMinHits` (when dark slate is absent) | Co-occurrence with dark slate remains immediate high-severity trigger (`-18`) | `accentClusterMinHits = 2` |

- **Small prototype (2 files, 5 `rounded-2xl` hits)**: Peak is `4` (`>= 4`) and bundle density is `2.50` (`>= 2.5`) -> **FAILS immediately**.
- **Large component library (10 files, 4 separate files with 1 `rounded-2xl` each and 3 separate files with 1 `backdrop-blur-md` each)**: Peak is `1` (`< 4` and `< 3`), rounded density is `0.40` (`< 2.5`), blur density is `0.30` (`< 1.5`) -> **PASSES at 100/100 with zero false positives**.
- **Concentrated hotspot inside a large repo (20 files, 1 page stacking 5 `rounded-2xl` cards)**: Peak is `5` (`>= 4`) -> **FAILS immediately** and surfaces the hotspot file's lines first in evidence.

### 10.2 `.desforgerc.json` Discovery, CLI Precedence & Strict Schema

Start from `assets/desforgerc.template.json` and place `.desforgerc.json` at the repository root or package boundary:

- **Auto-Discovery**: When neither `--config` nor `--no-config` is supplied, `audit_design_slop.py` computes the common parent directory of target paths (or the current working directory when no file paths are passed) and walks upward to the filesystem root looking for `.desforgerc.json`.
- **Explicit Override / Bypass**: Pass `--config <path>` to target a specific configuration file, or `--no-config` to ignore any `.desforgerc.json` in ancestor directories.
- **CLI Precedence**: An explicit `--min-score <N>` flag always overrides `minScore` from `.desforgerc.json`; omitting `--min-score` falls back to `minScore` (or `80` when unset).
- **Strict Validation (Zero Silent Typos)**: Only the eight canonical top-level keys are accepted (`minScore`, `mode`, `ignorePaths`, `thresholds`, `allowFonts`, `allowColors`, `allowPhrases`, `ruleOverrides`). Unknown keys, unknown `ruleOverrides` IDs, non-positive thresholds, or malformed JSON immediately terminate with a clear config error and exit code `1`.
- **Path Exclusions (`ignorePaths`)**: Glob patterns match normalized POSIX relative paths using `fnmatch` (for example `"src/legacy/**"`, `"**/*.test.tsx"`, `"stories/**"`). Excluded files appear transparently in `files_skipped` rather than disappearing silently.

### 10.3 Mandatory Brand & Domain Rationale Enforcement

Unconditional linter disables invite gradual aesthetic decay: hurried contributors silence warnings to clear CI without fixing mode-collapse. `desforge` treats every exception as a formal extension of **Law 4 (Concept-to-Token Decision Lineage)**:

- Every entry in `allowFonts`, `allowColors`, `allowPhrases`, and every `ruleOverrides` entry with `"action": "off"` or `"action": "warn"` MUST include a `"rationale"` string containing at least **12 non-whitespace characters**.
- Missing, whitespace-only, or terse rationales (`"ok"`, `"too short"`, `"ignore"`) fail config validation with exit code `1`.
- Valid rationales name concrete domain facts, legal/trademark obligations, or time-bounded migration plans (for example, exempting `"seamless"` because ASTM A106 Grade B seamless steel pipe is a literal metallurgical specification, or exempting `#4f46e5` because a partner co-branding contract requires that exact trademark border).

### 10.4 `ruleOverrides`: `error` vs. `warn` vs. `off` & Audit Transparency

| Override Action | Score Penalty | Gate Impact | Report Placement (`text` and `--json`) | Intended Governance Use |
| :--- | :---: | :--- | :--- | :--- |
| `"error"` (default) | Full rule penalty | Can fail CI gate (`score < minScore`) | `findings` | Standard release enforcement for active rules. |
| `"warn"` | `0` (`severity="warning"`) | Never fails CI gate | `warnings` (includes documented rationale) | Phased migrations where engineering tracks debt visibly without blocking unrelated merges. |
| `"off"` | `0` | Never fails CI gate | `suppressed` (`{rule_id, reason, detail}`) | Deliberate permanent architectural exceptions backed by a verified brand/domain thesis. |

Every exempted match triggered via `allowFonts`, `allowColors`, `allowPhrases`, or `"action": "off"` is recorded in `suppressed` alongside `config_used`, `mode`, `warnings`, and `ignored_lines`. Reviewers auditing `--json` output or CI logs always see the exact count and justification for every rule currently bypassed.

### 10.5 Surgical Line-Level & File-Level Pragmas

Use `.desforgerc.json` for repository-wide brand, domain, or migration rules. Reserve inline pragmas for isolated, single-line edge cases:

- **Line-level pragma (`slop-audit:ignore-line`)**: Appending `/* slop-audit:ignore-line */` (CSS/JS/TSX) or `<!-- slop-audit:ignore-line -->` (HTML/Markdown) skips pattern evaluation on that single line while preserving exact line numbers for all surrounding lines and incrementing `ignored_lines` in the audit report.
- **File-level pragma (`slop-audit:ignore-file`)**: Placing `slop-audit:ignore-file` within the first 1,024 bytes of a reference specimen or test fixture skips the entire file and records it in `files_skipped`.
- **Strict compliance sweeps (`--strict-all`)**: Passing `--strict-all` bypasses all `slop-audit:ignore-line`, `slop-audit:ignore-file`, and meta-documentation skips so teams can periodically inspect raw unexempted findings.
