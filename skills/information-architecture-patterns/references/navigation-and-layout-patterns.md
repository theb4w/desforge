# Navigation Systems & Page Layout Templates

Navigation architecture translates an Information Architecture taxonomy into persistent spatial affordances, HTML5 semantic landmarks, keyboard-accessible controls, and responsive page templates. This manual specifies every canonical navigation pattern, collection-traversal strategy, and full-page layout template with exact quantitative bounds, WAI-ARIA contracts, and CSS Grid blueprints.

---

## 1. HTML5 Semantic Landmark Architecture

Every page template MUST establish a complete, unambiguous HTML5 landmark skeleton so screen-reader users can jump directly between regions via landmark navigation (`D` in NVDA/JAWS, VoiceOver Rotor) without tabbing through repetitive chrome.

```html
<body>
  <a href="#main-content" class="skip-link">Skip to main content</a>

  <header role="banner">
    <nav aria-label="Primary">
      <!-- Global navigation items -->
    </nav>
  </header>

  <aside aria-label="Section navigation">
    <nav aria-label="Workspace">
      <!-- Local collapsible sidebar / navigation rail -->
    </nav>
  </aside>

  <main id="main-content" tabindex="-1">
    <nav aria-label="Breadcrumb">
      <ol>
        <li><a href="/workspace">Workspace</a></li>
        <li><a href="/workspace/invoices">Invoices</a></li>
        <li><a href="/workspace/invoices/INV-419" aria-current="page">INV-419</a></li>
      </ol>
    </nav>
    <!-- Primary page content -->
  </main>

  <footer role="contentinfo">
    <!-- Supplemental navigation, legal, status -->
  </footer>
</body>
```

**Landmark Engineering Rules**:
1. **Unique `aria-label` on Multiple `<nav>` Elements**: Whenever a page contains more than one `<nav>` (e.g., Primary, Workspace, Breadcrumb, Pagination, Footer), EVERY `<nav>` MUST carry a distinct, concise `aria-label` (never include the word "navigation" inside the label—screen readers announce `"Primary navigation"` automatically).
2. **Single Visible `<main>`**: Exactly one visible `<main>` landmark per document, targeted by a keyboard-focusable Skip Link (`href="#main-content"`) as the first focusable element in DOM order.
3. **Active Page Indication**: Always mark the current destination with `aria-current="page"` (or `aria-current="step"` inside linear checkout/onboarding steppers)—never rely solely on color or font-weight changes.

---

## 2. Complete Navigation Pattern Comparison & Engineering Specs

| Pattern | Ideal Scope & Capacity | Viewport Fit | Primary Semantic / ARIA Contract | Sticky / Scroll & Responsive Behavior |
| :--- | :--- | :--- | :--- | :--- |
| **1. Top Navigation Bar** | `5–7` top-level destinations + 1 primary CTA + utility slot (search/account) | Desktop & tablet (`>= 768 px`); collapses to drawer or bottom bar on mobile | `<header><nav aria-label="Primary"><ul>`; dropdown triggers use `<button aria-expanded="false" aria-controls="...">` | Max height `56–72 px` (`<= 8%` of `900 px` viewport); hide-on-scroll-down / reveal-on-scroll-up optional for reading pages, always sticky for commerce/search |
| **2. Collapsible Sidebar / Navigation Rail** | `6–15` application destinations grouped into `2–4` labeled sections; scales to nested sub-items | Desktop app shell (`>= 1024 px`: `240–280 px` expanded, `64–72 px` rail); mobile (`< 1024 px`): off-canvas modal drawer | `<aside><nav aria-label="Workspace">`; collapse toggle `<button aria-expanded>` persists preference in `localStorage` | Expanded mode shows icon + label; collapsed rail (`64–72 px`) MUST attach accessible tooltips (`aria-describedby` or visible on hover/focus) to every icon |
| **3. Bottom Tab Bar** | `3–5` peer top-level destinations (hard max `5`; `< 3` wastes space, `> 5` shrinks targets below `44 px`) | Mobile handheld ergonomic default (`< 768 px`) inside natural thumb zone | `<nav aria-label="Primary">` fixed to bottom with `padding-bottom: env(safe-area-inset-bottom)` | Every tab MUST pair icon + short 1-word label (`10–12 px` minimum); active state combines filled icon + color + weight; height `56–64 px` + safe-area inset |
| **4. Breadcrumbs** | Deep hierarchies (`>= 3` levels) in docs, e-commerce catalogs, and nested enterprise workspaces | All viewports; on `< 480 px` collapse middle items into an ellipsis menu or show single parent back-link (`< Back to Invoices`) | `<nav aria-label="Breadcrumb"><ol>` with CSS-rendered separators (`aria-hidden="true"`) and `aria-current="page"` on final item | Supports 3 types: **Location-based** (fixed taxonomy—preferred), **Attribute-based** (applied e-commerce facets), and **Path-based** (history—avoid; duplicates browser Back button) |
| **5. Tabs** | `2–6` closely related peer views sharing the **same parent entity** (e.g., User Profile: *Overview / Activity / Permissions / Billing*) | All viewports; horizontally scrollable with visible fade cue on mobile (never wrap into 2 stacked rows of tabs) | `role="tablist"` + `role="tab"` (`aria-selected`, `aria-controls`) + `role="tabpanel"` (`aria-labelledby`); `ArrowLeft`/`ArrowRight` roving tabindex | **When NOT to use Tabs**: Never use `role="tab"` for full-page route navigation (use `<nav><a>` styled as tabs with `aria-current="page"` instead), sequential wizards (use Stepper), or comparing data side-by-side |
| **6. Command Palette (`Cmd+K` / `Ctrl+K`)** | Power-user accelerator indexing `50–10,000+` routes, entities, and actions | Desktop primary; accessible via search button tap on mobile | Modal `<dialog>` containing `role="combobox"` input (`aria-expanded="true"`, `aria-controls`, `aria-activedescendant`) + grouped `role="listbox"` / `role="option"` | Fuzzy matching with highlighted query substrings, `ArrowUp`/`ArrowDown` wrap navigation, `Enter` executes, `Escape` closes and restores prior focus, visible shortcut hint (`⌘K` / `Ctrl+K`) |

### Top Bar Mega-Menu Accessibility Rules
- **Click-First Over Hover-Only**: Trigger mega-menus via `<button aria-expanded>` click/Enter/Space. If hover-open is also supported on desktop fine pointers, enforce a `150–200 ms` hover-intent delay and a `300 ms` exit grace triangle (safe-triangle geometry) so diagonal mouse movement never prematurely collapses the panel.
- **Keyboard Escape & Focus Containment**: Pressing `Escape` MUST close the open mega-menu and return focus to its triggering `<button>`. Tabbing past the last item closes the panel cleanly without trapping keyboard users.
- **Column Budget**: Cap mega-menus at `3–4` columns and `<= 6–8` links per column with clear category headings so users scan in `< 3` seconds.

---

## 3. Collection Traversal: Pagination vs. Load More vs. Infinite Scroll

Choosing the wrong list-traversal mechanism breaks browser Back-button state, traps keyboard users away from the footer, or destroys SEO crawlability. Use this deterministic decision matrix grounded in **Baymard Institute** e-commerce benchmark testing (`n = 4,400+` usability sessions):

| Criterion | Classic Pagination (`1, 2, 3 ... 12`) | "Load More" Button + Progress Counter | Infinite Scroll |
| :--- | :--- | :--- | :--- |
| **Best-Fit Domain** | B2B data tables, search engines, admin logs, known-item comparison where users bookmark or cite specific pages | **E-commerce product listings**, documentation directories, portfolios, filtered catalogs (**Baymard #1 recommendation**) | Leisure/discovery feeds (social timelines, photo Inspiration boards) with homogeneous items and no goal-directed comparison |
| **Footer Reachability** | Immediate and deterministic | Immediate (footer sits directly below the Load More button) | **Broken** unless footer is moved to a persistent sidebar or paused after `N` auto-loads |
| **Back-Button & Scroll Restoration** | Native URL `?page=3` restores reliably | Requires URL sync (`?limit=48` or cursor state) + session scroll restoration | High failure rate without History API cursor serialization; losing scroll position causes severe abandonment |
| **Keyboard & Screen-Reader Ergonomics** | Predictable focus boundaries; wrap in `<nav aria-label="Pagination">` | High ergonomics: focus moves smoothly to the **first newly appended item** (or announces count via `aria-live="polite"`) | Severe keyboard trap unless a "Pause auto-load" control or landmark skip is provided |
| **SEO Crawlability** | Native `<a href="?page=2">` links crawl out of the box | Expose underlying `<a href="?page=2">` fallback on the Load More control (progressive enhancement) | Poor unless paired with paginated canonical `<a href>` links in SSR markup |
| **Perceived Cognitive Load** | Interrupts browsing flow with full page reloads; users often miss items on Page 2+ | **Optimal balance**: renders `24–48` items per batch with explicit progress (`"Showing 48 of 186 products"`) | Zero friction for passive scanning, but induces disorientation and "bottomless pit" fatigue during comparison tasks |

### Load More Accessible Implementation Blueprint

```tsx
<section aria-label="Product catalog">
  <ul className="product-grid">
    {items.map((item, idx) => (
      <li key={item.id} ref={idx === firstNewItemIndex ? newItemRef : null} tabIndex={-1}>
        <ProductCard product={item} />
      </li>
    ))}
  </ul>

  <div className="catalog-footer">
    <p role="status" aria-live="polite">
      Showing {items.length} of {totalCount} products
    </p>
    {items.length < totalCount && (
      <a
        href={`?page=${nextPage}`}
        role="button"
        onClick={(e) => {
          e.preventDefault();
          loadNextBatch();
        }}
        aria-busy={isLoading}
      >
        {isLoading ? "Loading more products..." : "Load 24 more products"}
      </a>
    )}
  </div>
</section>
```

---

## 4. The Seven Canonical Page Layout Templates

Every product screen MUST map to one of seven structural layout templates. Each template defines explicit CSS Grid tracks, landmark assignments, and responsive collapse rules.

### 4.1 Dashboard Template (Monitoring & Analytical Overview)
- **Structure**: Persistent App Shell (`Sidebar 240px` + `Top Utility Bar 64px`) wrapping a `12-column` fluid `<main>` canvas (`max-width: 1440px`, `gap: 24px`).
- **Hierarchy**: Row 1: `3–4` KPI summary cards (single metric + trend delta + sparkline). Row 2: Primary analytical chart (`8 cols`) + secondary activity/alerts feed (`4 cols`). Row 3: Actionable data table (`12 cols`).
- **Responsive Collapse**: `< 1280px` sidebar collapses to `64px` rail; `< 1024px` sidebar becomes drawer and `8/4` split stacks to `12/12`; `< 640px` KPI grid becomes `2x2` or `1x4` vertical stack.

### 4.2 List-Detail Template (Asynchronous Navigation Between Index & Record)
- **Structure**: Full-width searchable/filterable index table or card list (`/invoices`) navigating to a dedicated full-page detail route (`/invoices/INV-419`) with breadcrumb back-navigation and contextual action bar.
- **When to Choose**: Records are dense (many tabs, tables, audit logs, attachments) and users inspect one record deeply rather than triaging dozens rapidly.
- **Responsive Collapse**: Table columns below priority P2 hide or collapse into stacked key-value cards at `< 768px`; detail page header actions collapse into a sticky bottom bar or overflow menu.

### 4.3 Master-Detail Template (Split-Pane Rapid Triage)
- **Structure**: Persistent left scrollable list pane (`320–400px` fixed or `35%` minmax) paired side-by-side with an independent scrollable detail pane (`1fr`) inside `<main>` (classic email client, support inbox, code review diff).
- **Keyboard Contract**: `ArrowUp`/`ArrowDown` (or `J`/`K`) selects the next list item and updates the detail pane immediately while preserving scroll position in the list pane; `Enter` moves focus into the detail pane.
- **Responsive Collapse**: Below `< 1024px`, degrades automatically into **List-Detail** navigation (tapping an item pushes the detail view with an explicit `< Back` header control).

### 4.4 Settings Template (Configuration & Account Governance)
- **Structure**: Constrained readable measure (`max-width: 720–840px` content column) paired with a sticky left category rail (`220px`: *Profile, Security, Notifications, Team, Billing, Danger Zone*).
- **Engineering Rules**: Group related controls in cards with clear section headings, explicit `"Save changes"` footer per section (or instant-save toggle switches with `"Saved"` live status confirmation), and isolate destructive actions ("Delete Workspace") in a visually distinct bottom Danger Zone requiring typed confirmation.
- **Responsive Collapse**: Below `< 768px`, left category rail collapses into a horizontal scrollable tab strip or category index list.

### 4.5 Marketing / Landing Page Template (Conversion & Story Flow)
- **Structure**: Full-bleed vertical sections constrained to `1200–1280px` inner container (`max-width: 65ch` for body paragraphs), single top navigation bar (`<= 5` links + 1 high-contrast CTA), zero left sidebar.
- **Canonical Section Cadence**: Above-the-Fold Hero (UVP + primary CTA + product evidence) -> Social Proof Bar -> Core Value Pillars (`3` alternating or bento blocks) -> Interactive/Concrete Proof -> Pricing / Comparison -> Objection-Handling FAQ Accordion -> Final CTA -> Structured Footer.
- **Responsive Collapse**: Split hero (`50/50`) stacks vertically at `< 1024px` with copy + primary CTA **above** the visual so above-the-fold clarity holds on `390x844` mobile viewports.

### 4.6 Authentication Template (Focused Identity Gate)
- **Structure**: Zero global navigation chrome (only brand logo linking home + optional `"Need help?"` link). Two canonical variants:
  1. **Centered Card**: `max-width: 420–440px` elevated card on subtle neutral canvas (`min-height: 100dvh`, vertical/horizontal center).
  2. **Split Brand**: `50/50` desktop split (`440px` form container on left/right + trust/product proof panel on opposite half; collapses to centered card on `< 1024px`).

### 4.7 Checkout Template (Distraction-Free Linear Conversion)
- **Structure**: Enclosed header (brand logo + security/support link ONLY—strip global top nav and footer links to eliminate exit leaks), horizontal progress stepper (`1. Shipping -> 2. Delivery -> 3. Payment -> 4. Review`), and `2-column` body (`65%` single-column form left + `35%` sticky Order Summary right).
- **Responsive Collapse**: Below `< 1024px`, sticky Order Summary moves to the top as a collapsible accordion (`"Show order summary — $148.00"`), keeping total cost visible without pushing the first form field below the fold.

### Production CSS Grid Blueprint (App Shell + Responsive Collapse)

```css
.app-shell {
  display: grid;
  min-height: 100dvh;
  grid-template-columns: var(--sidebar-width, 256px) minmax(0, 1fr);
  grid-template-rows: var(--topbar-height, 64px) minmax(0, 1fr);
  grid-template-areas:
    "sidebar topbar"
    "sidebar main";
}

.app-shell[data-sidebar-collapsed="true"] {
  --sidebar-width: 68px;
}

.app-topbar  { grid-area: topbar; position: sticky; top: 0; z-index: var(--z-sticky, 20); }
.app-sidebar { grid-area: sidebar; position: sticky; top: 0; height: 100dvh; overflow-y: auto; }
.app-main    { grid-area: main; min-width: 0; padding: var(--space-6, 24px); }

@media (max-width: 1023px) {
  .app-shell {
    grid-template-columns: minmax(0, 1fr);
    grid-template-areas:
      "topbar"
      "main";
  }
  .app-sidebar {
    position: fixed;
    inset-block: 0;
    inset-inline-start: 0;
    width: min(85vw, 320px);
    transform: translateX(-100%);
    z-index: var(--z-drawer, 40);
  }
  .app-sidebar[data-open="true"] {
    transform: translateX(0);
  }
}
```

---

## 5. Anti-Patterns & Failure Modes

| Failure Mode | Observable Symptom | Root Cause | Concrete Engineering Fix |
| :--- | :--- | :--- | :--- |
| **Hamburger Menu on Desktop** | Primary top-level destinations hidden behind an icon button at `>= 1024px` | Lazy mobile-to-desktop scaling; cuts discoverability by `> 50%` (NN/g studies) | Expose all `5–7` primary destinations directly in a Top Bar or Expanded Sidebar on desktop |
| **Double-Row / Wrapped Tab Bars** | Tabs wrap onto 2–3 stacked horizontal lines; clicking a top-row tab jumps rows | Too many sibling tabs (`> 6`) or verbose multi-word labels | Shorten labels (`1–2` words), promote overflow to a vertical left sub-nav, or use horizontal scroll with edge shadows on mobile |
| **Infinite Scroll on E-Commerce / Tables** | Users cannot reach the footer, lose scroll position on Back click, and cannot compare items across pages | Copying social-feed mechanics into goal-directed shopping/work apps | Replace with **Load More** + progress counter (`"Showing 48 of 186"`) and URL state sync, or Classic Pagination for B2B tables |
| **Checkout Navigation Leak** | Full marketing header + mega-menu + promotional banners remain active during payment | Reusing default marketing page shell for `/checkout` | Switch to the Enclosed Checkout Template (logo + support link + linear stepper + sticky summary only) |
| **Unlabeled Duplicate `<nav>` Landmarks** | Screen readers announce `"navigation, navigation, navigation"` with zero distinction | Multiple `<nav>` elements lacking unique `aria-label` attributes | Assign concise unique labels (`Primary`, `Workspace`, `Breadcrumb`, `Pagination`, `Footer`) to every `<nav>` |
| **Master-Detail Overflow Clipping** | Horizontal scrollbars appear or detail tables break out of CSS Grid tracks | Missing `minmax(0, 1fr)` on grid column and `min-width: 0` on flex/grid children | Always declare `minmax(0, 1fr)` on fluid tracks and `min-width: 0` on `.app-main` and pane containers |
