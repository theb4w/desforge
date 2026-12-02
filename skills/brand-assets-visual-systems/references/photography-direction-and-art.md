# Photography Direction and Art

An engineering and art-direction specification for brand photography systems: lighting and optical parameters, chromatic normalization, guaranteed WCAG AA text-over-photo scrim contrast, authentic inclusive representation, responsive `<picture>` art direction, and Core Web Vitals (LCP and CLS) media performance.

---

## 1. Art Direction Specification Matrix

Brand photography must operate as a repeatable visual system rather than a collection of disconnected stock acquisitions. Every commissioned shoot and curated asset must conform to explicit optical, lighting, and compositional constraints.

### 1.1 Lighting, Color Temperature, and Optical Standards

| Parameter | Editorial / Documentary Standard | Product / Studio Standard | Failure Threshold (Reject Asset) |
| :--- | :--- | :--- | :--- |
| **Key Light Quality** | Natural diffused window light or large softbox (`>= 120cm` modifier) | Soft directional key + calibrated bounce fill | Harsh on-camera direct flash with specular skin hotspots and hard wall shadows |
| **Lighting Contrast Ratio** | `2:1` to `4:1` key-to-fill (preserves shadow texture while maintaining dimensionality) | `2:1` to `3:1` (clean surface legibility for hardware/packaging) | `> 8:1` crushed shadows obscuring subject context or `< 1.2:1` flat fluorescent wash |
| **Color Temperature (Kelvin)** | `5000K–5600K` daylight neutral; warm indoor scenes balanced consistently to `3400K–4000K` | Strict `5200K–5500K` calibrated neutral (CRI `>= 95`) | Mixed-Kelvin contamination (greenish office overhead tubes + orange tungsten desk lamp) |
| **Portrait Lens Focal Length** | `50mm` to `85mm` full-frame equivalent at `f/1.8–f/2.8` (natural facial compression, smooth subject separation) | `85mm` to `105mm` macro at `f/5.6–f/8` (zero geometric distortion) | `< 28mm` close-up portraits causing wide-angle facial distortion |
| **Environmental Lens Focal Length** | `24mm` to `35mm` full-frame equivalent at `f/4–f/5.6` (retains architectural and workspace storytelling) | `35mm` to `50mm` at `f/8` (sharp edge-to-edge architectural planes) | Uncorrected vertical keystoning or extreme fisheye barrel distortion |

### 1.2 Composition and UI Negative Space Rules

Unlike print magazine photography, UI photography must coexist with responsive typography, navigation bars, and interactive controls:

1. **Rule of Thirds and Leading Lines:** Place primary focal subjects (eyes, hands interacting with tools, focal hardware) on left or right vertical third intersections (`33%` or `67%` horizontal axis) so the opposing `35%–45%` of the frame forms a calm, low-frequency negative space zone.
2. **Typography Safe Zones:** Every hero image slated for overlaid headlines must reserve a clean negative-space quadrant free of high-contrast edges, faces, or competing signage. High-frequency detail (tree leaves, busy bookshelves, striped fabrics) behind body text degrades reading speed even when contrast ratios pass mathematically.
3. **Eye-Line Directionality (Gaze Cueing):** Human gaze acts as an involuntary pre-attentive vector. Frame human subjects looking toward the adjacent UI headline or call-to-action rather than looking away off the viewport edge.

---

## 2. Color Treatment and Chromatic Harmony

Consistent post-processing unifies photographs captured across different locations, seasons, and cameras into a cohesive brand world.

### 2.1 LUT, Tone Curve, and White-Balance Governance

- **Color Space Pipeline:** Capture in RAW, grade in wide-gamut working space (ProPhoto RGB / Display-P3), and export web deliverables in **sRGB** with embedded ICC profiles (or explicit Display-P3 AVIF/JPEG assets gated behind `@media (color-gamut: p3)` when wide-gamut fidelity is required).
- **White-Balance Normalization:** Anchor neutral grays (concrete, paper, matte aluminum) within `±2%` RGB channel balance so skin tones remain lifelike and brand UI chrome does not clash with accidental yellow or magenta casts.
- **Tone Curve Discipline:** Preserve detail across highlights (`<= 96%` luminance, avoiding clipped blown-out windows) and shadows (`>= 4%` luminance, avoiding crushed pure-black voids). Limit global saturation shifts to `±8%` so natural materials do not appear synthetic.
- **Subtle Brand Tint Integration:** If the brand aesthetic calls for chromatic harmony, apply a restrained split-tone shift (`<= 5%` chroma saturation in shadows or midtones) rather than heavy duotone overlays that destroy photographic realism.

### 2.2 Dark-Mode Brightness Dampening

Full-luminance daytime photographs displayed inside a Dark Mode interface (`#0B1120` canvas) create painful halation and pupil fatigue. Dampen photographic luminance gently in dark themes while excluding color-critical assets (e-commerce swatches, medical imaging, brand color samples):

```css
/* Dampen editorial photography in Dark Mode to prevent glare */
[data-theme="dark"] img:not([data-color-critical="true"]) {
  filter: brightness(0.88) contrast(1.05);
  transition: filter 150ms ease-out;
}

/* Restore full luminance on explicit user focus or lightbox inspection */
[data-theme="dark"] img[data-interactive="true"]:is(:hover, :focus-visible) {
  filter: brightness(0.96) contrast(1.02);
}
```

---

## 3. Text-Over-Photo Contrast Engineering

Placing text directly over photography without a controlled contrast layer is one of the most frequent WCAG 2.2 AA failures (`SC 1.4.3 Contrast Minimum`: `>= 4.5:1` for normal text, `>= 3:1` for large text `>= 24px` regular or `>= 18.66px` bold). Even if a photograph looks dark on desktop, responsive cropping (`object-fit: cover`) can shift a bright sky or white shirt directly behind white text on mobile.

### 3.1 Multi-Stop Ease-Out Scrim Architecture

A naive two-stop CSS gradient (`linear-gradient(to top, rgba(0,0,0,0.7), transparent)`) creates a visible hard horizontal band where the gradient terminates. Following Andreas Larsen's eased-gradient methodology, use a smooth sine/cubic ease-out multi-stop scrim that reaches `>= 0.72` opacity across the text band, guaranteeing `>= 4.5:1` contrast for `#FFFFFF` text even over a pure `#FFFFFF` photographic hotspot (`0.72` black over white yields `#474747`, which achieves `9.4:1` contrast against `#FFFFFF` text; `0.55` black over white yields `#737373`, which achieves `4.74:1`):

```css
.photo-hero {
  position: relative;
  overflow: hidden;
  border-radius: var(--radius-lg, 16px);
  background-color: #0f172a; /* Fallback before image decode */
}

.photo-hero__media {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: var(--focal-x, 50%) var(--focal-y, 35%);
}

/* Eased multi-stop bottom scrim guaranteeing >= 4.5:1 AA over white hotspots */
.photo-hero::after {
  content: "";
  position: absolute;
  inset: 0;
  pointer-events: none;
  background: linear-gradient(
    to top,
    rgb(15 23 42 / 0.82) 0%,
    rgb(15 23 42 / 0.72) 22%,
    rgb(15 23 42 / 0.48) 44%,
    rgb(15 23 42 / 0.18) 68%,
    rgb(15 23 42 / 0.04) 86%,
    rgb(15 23 42 / 0) 100%
  );
}

.photo-hero__content {
  position: relative;
  z-index: 1;
  color: #ffffff;
  text-shadow: 0 1px 2px rgb(0 0 0 / 0.35);
}
```

### 3.2 Scrim Selection by Layout Pattern

| Overlay Position | Recommended Scrim Recipe | Minimum Opacity at Text Anchor (Black `#000` over `#FFF`) |
| :--- | :--- | :--- |
| **Bottom-aligned headline & metadata** | Bottom-up eased linear gradient (`0%` to `65%` height) | `0.62` (`>= 5.8:1` worst-case AA safety margin) |
| **Left-aligned hero copy (desktop split)** | Left-to-right eased linear gradient (`0%` to `60%` width) | `0.68` (`>= 7.5:1` AAA margin on `#FFFFFF` text) |
| **Centered card badge / pill** | Local frosted badge (`background: rgb(15 23 42 / 0.78); backdrop-filter: blur(8px);`) | `0.78` (solid fallback when `backdrop-filter` is unsupported) |
| **Full-bleed background with top nav + center CTA** | Dual-ended scrim (top `0.55` for nav + radial center vignette `0.60`) | `0.55` to `0.65` across all text bounding boxes |

---

## 4. Authentic Diversity and Inclusive Representation Guidelines

Photography defines who a user believes a product was built for. Staged corporate stock clichés (artificially grinning groups pointing at blank laptops in sterile glass conference rooms) erode credibility and trigger immediate banner blindness.

### 4.1 Documentary Authenticity Principles

1. **Real Context-of-Use:** Photograph real workflows, imperfect desks, natural posture, and genuine task concentration rather than camera-facing posed smiles.
2. **Intersectional Representation:** Audit the entire media library quarterly across:
   - **Age:** Include older adults, mid-career professionals, and younger users in both leadership and technical roles.
   - **Ethnicity and Cultural Context:** Reflect the geographic and cultural diversity of real user populations without stereotyping occupations or environments.
   - **Gender and Body Type:** Avoid narrow commercial-modeling beauty norms; represent diverse body shapes, heights, and gender expressions naturally.
   - **Ability and Assistive Technology:** Integrate disabled people organically across general product scenarios—not solely on the accessibility statement page—including visible assistive technologies (wheelchairs, hearing aids, screen magnifiers, Braille displays, voice-control setups).
3. **Avoid Tokenism:** Never treat inclusion as a single "diverse team" hero photo surrounded by homogeneous imagery elsewhere. Representation must be distributed across empty states, avatars, case studies, and marketing pages.

### 4.2 Ethical Consent and Provenance Governance

- **Informed Model Releases:** Every identifiable human subject must have a signed, versioned model release specifying scope of use (web, print, paid media, AI training exclusion) and revocation terms.
- **Metadata and Provenance (IPTC / C2PA):** Preserve creator attribution, release ID, and Content Credentials (C2PA) in the master DAM repository while stripping sensitive GPS EXIF coordinates before public web publishing.

---

## 5. Responsive Framing, Focal Points, and Web Performance Engineering

Unoptimized images are the single largest driver of poor Largest Contentful Paint (LCP) and Cumulative Layout Shift (CLS). Every photographic slot in a design system must enforce deterministic aspect ratios, CMS-driven focal points, modern codec negotiation, and explicit loading priority.

### 5.1 Standardized Aspect Ratio Grid

Restrict the product to five canonical aspect ratios so CMS crops, responsive containers, and art-direction templates stay predictable:

| Ratio Token | CSS `aspect-ratio` | Primary UI Use Cases |
| :--- | :--- | :--- |
| `--ratio-wide` | `16 / 9` | Desktop hero banners, video thumbnails, editorial feature headers |
| `--ratio-landscape` | `3 / 2` | Blog cards, case study grids, documentary photography embeds |
| `--ratio-classic` | `4 / 3` | Product detail galleries, secondary feature splits, tablet cards |
| `--ratio-square` | `1 / 1` | User avatars, compact list thumbnails, integration logos |
| `--ratio-portrait` | `4 / 5` | Mobile hero crops, editorial portraits, vertical social cards |

### 5.2 Focal-Point Coordinate Engineering (`object-position`)

Center-cropping (`object-position: 50% 50%`) routinely slices off the top of a person's head in wide banners. Store explicit focal-point coordinates (`focalX`, `focalY` as percentages `0%–100%`) alongside every image record in the CMS and bind them directly to CSS custom properties:

```css
.responsive-frame {
  aspect-ratio: var(--frame-ratio, 16 / 9);
  overflow: hidden;
  width: 100%;
}

.responsive-frame > img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: var(--focal-x, 50%) var(--focal-y, 25%);
}
```

### 5.3 Production `<picture>` Art Direction, Codec Pipeline, and Core Web Vitals

Use `<picture>` when viewport breakpoints require different crops (for example, `4:5` portrait crop on mobile vs. `16:9` wide crop on desktop), paired with **AVIF → WebP → progressive JPEG** format negotiation, explicit `width`/`height` attributes to guarantee `CLS = 0.0`, and `fetchpriority="high"` on the single above-the-fold LCP hero image:

```html
<!-- Above-the-fold LCP Hero Image: NEVER apply loading="lazy" -->
<picture>
  <!-- Mobile Portrait Art Direction (AVIF then WebP) -->
  <source
    media="(max-width: 767px)"
    type="image/avif"
    srcset="
      /media/hero-mobile-480.avif 480w,
      /media/hero-mobile-768.avif 768w
    "
    sizes="100vw"
  />
  <source
    media="(max-width: 767px)"
    type="image/webp"
    srcset="
      /media/hero-mobile-480.webp 480w,
      /media/hero-mobile-768.webp 768w
    "
    sizes="100vw"
  />

  <!-- Desktop Landscape Art Direction (AVIF then WebP) -->
  <source
    type="image/avif"
    srcset="
      /media/hero-desktop-1024.avif 1024w,
      /media/hero-desktop-1440.avif 1440w,
      /media/hero-desktop-1920.avif 1920w
    "
    sizes="(min-width: 1280px) 1200px, 100vw"
  />
  <source
    type="image/webp"
    srcset="
      /media/hero-desktop-1024.webp 1024w,
      /media/hero-desktop-1440.webp 1440w,
      /media/hero-desktop-1920.webp 1920w
    "
    sizes="(min-width: 1280px) 1200px, 100vw"
  />

  <!-- Progressive JPEG Fallback with explicit intrinsic dimensions (CLS = 0.0) -->
  <img
    src="/media/hero-desktop-1440.jpg"
    alt="Product designer reviewing component contrast ratios on a dual-monitor workstation beside a tactile Braille display"
    width="1440"
    height="810"
    fetchpriority="high"
    decoding="async"
    class="photo-hero__media"
    style="--focal-x: 68%; --focal-y: 30%;"
  />
</picture>

<!-- Below-the-fold Secondary Card Image: ALWAYS apply loading="lazy" -->
<img
  src="/media/workspace-800.jpg"
  srcset="/media/workspace-400.webp 400w, /media/workspace-800.webp 800w"
  sizes="(min-width: 1024px) 380px, 100vw"
  alt=""
  width="800"
  height="533"
  loading="lazy"
  decoding="async"
/>
```

### 5.4 Alternative Text Authoring Rules (WCAG 1.1.1 Non-Text Content)

Following the W3C WAI Alt Decision Tree:

1. **Informative Photography:** Describe the purposeful content and context concisely (typically 8–20 words). Omit redundant prefixes such as `"Image of..."` or `"Photo of..."` because screen readers already announce the `graphic` role.
2. **Decorative Photography:** When a photograph adds atmosphere without conveying unique information not already present in adjacent text, set an explicit empty attribute `alt=""` (never omit the `alt` attribute, which causes screen readers to read the raw filename).
3. **Editorial / Complex Photography:** Pair concise `alt` text with a visible `<figcaption>` inside `<figure>` to provide context, attribution, or narrative detail for all users.

---

## 6. Good vs. Bad Engineering Patterns

| Dimension | Good Implementation | Bad Implementation |
| :--- | :--- | :--- |
| **Text-Over-Photo** | Multi-stop ease-out CSS scrim (`0.72+` at text baseline) guaranteeing `>= 4.5:1` contrast across every crop. | White text dropped directly over an un-scrimmed sunlit photo with `text-shadow: 0 1px 2px black`. |
| **LCP Priority** | Hero `<picture>` uses `fetchpriority="high"`, AVIF/WebP `srcset`, and explicit `width`/`height` attributes. | Hero image uses `loading="lazy"`, serves a `4.2 MB` uncompressed PNG, and omits `height` (causing `0.28` CLS jump). |
| **Responsive Cropping** | `<picture>` serves a `4:5` portrait crop on mobile and `16:9` landscape on desktop with CMS `--focal-x`/`--focal-y`. | Single `16:9` landscape photo squeezed into a tall mobile card, cropping the subject's face in half. |
| **Alt Text** | `alt="Engineer inspecting circuit board under magnifying lamp"` or `alt=""` for purely atmospheric background. | `alt="IMG_4920_final_v2.jpg"` or `alt="Image of happy diverse business people smiling at camera"`. |

---

## 7. Anti-Patterns and Failure Modes

1. **Lazy-Loading the LCP Hero:** Adding `loading="lazy"` globally via a CMS component template to every `<img>` tag, including the above-the-fold hero. *Failure Mode:* Browser delays image fetch until layout finishes, inflating LCP by `600ms–1,800ms` and failing Core Web Vitals.
2. **Hard-Edge Gradient Banding:** Using a 2-stop linear gradient (`rgba(0,0,0,0.8) 0%, transparent 45%`). *Failure Mode:* Creates a visible dark stripe across the middle of the photograph, making the UI look amateurish.
3. **CSS `background-image` for Meaningful Content:** Rendering primary product or editorial photography as CSS `background-image` divs. *Failure Mode:* Loses native `srcset`/`sizes` responsiveness, breaks `fetchpriority="high"`, prevents `alt` text exposure to screen readers, and disappears in Windows Forced Colors Mode.
4. **Uncompressed Retina Bloat:** Serving `3840px` `4K` JPEGs into `320px` mobile cards without responsive `srcset` widths. *Failure Mode:* Wastes `10x–20x` cellular bandwidth, stalls main-thread image decoding, and degrades mobile conversion rates.
5. **White-Balance Chaos Across Card Grids:** Placing cool `6500K` studio portraits next to warm `3200K` tungsten office snapshots in the same 3-column grid. *Failure Mode:* Visual cohesion fractures immediately and cards compete unevenly for attention.
