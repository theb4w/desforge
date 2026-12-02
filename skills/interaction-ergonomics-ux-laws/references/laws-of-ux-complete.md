# Complete Compendium of the 28 Laws of UX

> **Scope**: Exhaustive engineering and human-factors reference for all 28 empirical Laws of UX. Every law is individually documented with its academic origin, formal definition and mathematical/quantitative threshold where applicable, UI/UX design implication, concrete CSS/React engineering pattern, and failure mode.

---

## 1. Motor Control & Decision Speed Laws

### 1.1 Fitts's Law
- **Origin & Citation**: Paul M. Fitts (1954), *"The information capacity of the human motor system in controlling the amplitude of movement,"* *Journal of Experimental Psychology*, 47(6), 381–391. Shannon formulation refined by I. Scott MacKenzie (1992).
- **Formal Definition & Formula**: The movement time ($MT$) required to rapidly acquire a target is a logarithmic function of the ratio between the distance to the target center ($D$) and the width of the target along the axis of motion ($W$):
  $$MT = a + b \log_2\left(\frac{D}{W} + 1\right)$$
  Where $a$ is the start/stop reaction intercept (ms), $b$ is the movement speed slope (ms/bit), and $ID = \log_2(D/W + 1)$ is the Index of Difficulty (bits).
- **UI/UX Design Implication**:
  - **Desktop (Pointer with Screen Edges)**: Screen corners and edges have effectively infinite width ($W \to \infty$) along the perpendicular axis because the cursor stops at the display boundary (Prime Pixels: macOS top menu bar, Windows Start corner, docked scrollbars).
  - **Touch / Mobile (Bounded Targets)**: Touchscreens lack cursor-stopping edges and introduce finger occlusion; therefore, physical target size ($W \ge 44\text{pt}$ HIG / $48\text{dp}$ Material, absolute floor $24\text{px}$ WCAG 2.2 SC 2.5.8) and proximity to the thumb resting arc dominate acquisition time.
  - **Inverse Fitts's Law**: Destructive actions (delete account, wipe database) should have smaller relative prominence and greater distance ($D$) from high-frequency primary actions to reduce accidental acquisition.
- **Concrete Engineering / CSS / React Pattern**:
  ```css
  /* Expand interactive hit area without distorting visual icon proportions */
  .icon-button {
    position: relative;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    min-width: 24px;
    min-height: 24px;
  }

  @media (pointer: coarse) {
    .icon-button {
      min-width: 48px;
      min-height: 48px;
    }
  }

  .icon-button::after {
    content: "";
    position: absolute;
    inset: -8px;
  }
  ```
- **Anti-Pattern & Failure Mode**: Placing a `16×16px` close (`×`) button `2px` adjacent to a primary submit button on mobile, causing high mis-tap rates, elevated error recovery latency, and WCAG 2.2 SC 2.5.8 failure.

### 1.2 Hick-Hyman Law
- **Origin & Citation**: William Edmund Hick (1952), *"On the rate of gain of information,"* *Quarterly Journal of Experimental Psychology*; Ray Hyman (1953), *"Stimulus information as a determinant of reaction time,"* *Journal of Experimental Psychology*.
- **Formal Definition & Formula**: Decision reaction time ($RT$) increases logarithmically with the number of equally probable alternatives ($n$):
  $$RT = a + b \log_2(n + 1)$$
  For unequally probable choices with probabilities $p_i$ (Hyman's information-theoretic extension), $RT$ scales linearly with Shannon entropy $H = -\sum_{i=1}^{n} p_i \log_2(p_i)$.
- **UI/UX Design Implication**: Reducing visible choices at each decision node, highlighting the statistically most frequent default path (lowering entropy $H$), and progressively disclosing secondary options compress decision latency dramatically. Do not oversimplify into deep, opaque hierarchies where navigation cost exceeds scanning cost.
- **Concrete Engineering / CSS / React Pattern**:
  ```tsx
  interface ActionMenuProps {
    primaryAction: { id: string; label: string; onSelect: () => void };
    secondaryActions: Array<{ id: string; label: string; onSelect: () => void }>;
  }

  export function ProgressiveActionBar({ primaryAction, secondaryActions }: ActionMenuProps) {
    // Expose 1 primary action + top 2 frequent actions; disclose remainder in overflow menu
    const visibleSecondary = secondaryActions.slice(0, 2);
    const overflowActions = secondaryActions.slice(2);
    return (
      <div role="toolbar" aria-label="Document actions">
        <button type="button" data-variant="primary" onClick={primaryAction.onSelect}>
          {primaryAction.label}
        </button>
        {visibleSecondary.map((action) => (
          <button key={action.id} type="button" onClick={action.onSelect}>
            {action.label}
          </button>
        ))}
        {overflowActions.length > 0 && (
          <details>
            <summary aria-label="More actions">More ({overflowActions.length})</summary>
            <ul role="menu">
              {overflowActions.map((action) => (
                <li key={action.id} role="none">
                  <button type="button" role="menuitem" onClick={action.onSelect}>
                    {action.label}
                  </button>
                </li>
              ))}
            </ul>
          </details>
        )}
      </div>
    );
  }
  ```
- **Anti-Pattern & Failure Mode**: Rendering 18 uncategorized top-level navigation items or a 12-plan pricing matrix with no recommended tier, inducing scanning paralysis and checkout abandonment.

### 1.3 Doherty Threshold
- **Origin & Citation**: Walter J. Doherty & Ahrvind J. Thadani (1982), *"The Economic Value of Rapid Response Time,"* *IBM Systems Journal*, 21(1), 1–13.
- **Formal Definition & Formula**: Productivity and user engagement soar when computer and human interact at a pace where neither has to wait on the other—empirically established at a system response threshold of **$\le 400\text{ms}$**. Complemented by Jakob Nielsen's response-time limits: **$\le 100\text{ms}$** (feels instantaneous), **$\le 1,000\text{ms}$** (flow of thought uninterrupted), **$> 10,000\text{ms}$** (attention lost).
- **UI/UX Design Implication**: Every interactive event must visually acknowledge within `<= 100ms` and settle or transition into structured progress feedback within `<= 400ms`. When backend latency exceeds `400ms`, use optimistic UI updates, skeleton screens that match final layout geometry (zero CLS), or determinate progress bars.
- **Concrete Engineering / CSS / React Pattern**:
  ```tsx
  import { useState, useTransition } from "react";

  export function OptimisticFavoriteButton({ initialSaved, onToggle }: {
    initialSaved: boolean;
    onToggle: (next: boolean) => Promise<void>;
  }) {
    const [saved, setSaved] = useState(initialSaved);
    const [isPending, startTransition] = useTransition();

    const handleClick = () => {
      const next = !saved;
      setSaved(next); // Immediate (< 16ms) optimistic state feedback
      startTransition(async () => {
        try {
          await onToggle(next);
        } catch {
          setSaved(!next); // Deterministic rollback on failure
        }
      });
    };

    return (
      <button type="button" aria-pressed={saved} aria-busy={isPending} onClick={handleClick}>
        {saved ? "Saved" : "Save"}
      </button>
    );
  }
  ```
- **Anti-Pattern & Failure Mode**: Blocking the UI thread with no visual acknowledgment during a `1.8s` API call, prompting users to double-click submit buttons and trigger duplicate transactions.

---

## 2. Mental Models, Conventions & System Architecture Laws

### 2.1 Jakob's Law
- **Origin & Citation**: Jakob Nielsen (2000), *"End of Web Design,"* Nielsen Norman Group (NN/g).
- **Formal Definition & Threshold**: Users spend most of their time on other digital products; consequently, they prefer your interface to work the same way as all the other products they already know.
- **UI/UX Design Implication**: Leverage established mental models and platform conventions (top-left logo links to home, shopping cart top-right, `Cmd/Ctrl+K` command palette, `Escape` closes modals, standard form controls) so users transfer existing competence immediately. Reserve novelty strictly for differentiated core value, and provide migration bridges when introducing paradigm shifts.
- **Concrete Engineering / CSS / React Pattern**:
  ```tsx
  // Enforce standard Escape-to-dismiss and focus restoration on modal dialogs
  export function StandardDialog({ open, onClose, title, children }: {
    open: boolean;
    onClose: () => void;
    title: string;
    children: React.ReactNode;
  }) {
    if (!open) return null;
    return (
      <div
        role="dialog"
        aria-modal="true"
        aria-labelledby="dialog-title"
        onKeyDown={(e) => {
          if (e.key === "Escape") onClose();
        }}
      >
        <h2 id="dialog-title">{title}</h2>
        {children}
      </div>
    );
  }
  ```
- **Anti-Pattern & Failure Mode**: Replacing native vertical scrolling with horizontal scroll-jacking, inventing non-standard hamburger icons for primary actions, or inverting OK/Cancel button conventions without platform justification.

### 2.2 Tesler's Law (Law of Conservation of Complexity)
- **Origin & Citation**: Larry Tesler (1984), Xerox PARC / Apple Computer, formalized in Dan Saffer's *Designing for Interaction* (2006).
- **Formal Definition & Threshold**: Every application has an inherent, irreducible amount of complexity that cannot be removed; it can only be shifted between the system (engineering) and the user (interface).
- **UI/UX Design Implication**: Absorb irreducible complexity in engineering through intelligent defaults, automatic formatting, inferred timezone/currency detection, and contextual automation rather than exposing raw configuration flags to users. Never simplify an interface past the point of abstraction where necessary domain controls become unreachable.
- **Concrete Engineering / CSS / React Pattern**:
  ```ts
  // Absorb billing-address and card-network complexity in code instead of extra form fields
  export function detectCardNetwork(rawPan: string): "visa" | "mastercard" | "amex" | "unknown" {
    const digits = rawPan.replace(/\D/g, "");
    if (/^4/.test(digits)) return "visa";
    if (/^(5[1-5]|2[2-7])/.test(digits)) return "mastercard";
    if (/^3[47]/.test(digits)) return "amex";
    return "unknown";
  }
  ```
- **Anti-Pattern & Failure Mode**: Asking users to manually select "Card Type (Visa / Mastercard / Amex)" from a dropdown, enter both City and State after entering a postal code, or write raw cron expressions when a preset scheduler covers 95% of cases.

### 2.3 Postel's Law (Robustness Principle)
- **Origin & Citation**: Jon Postel (1980), *RFC 761: DoD Standard Transmission Control Protocol*, Section 2.10.
- **Formal Definition & Threshold**: *"Be liberal in what you accept, and conservative in what you send."*
- **UI/UX Design Implication**: Accept flexible human input formats (phone numbers with spaces, parentheses, or hyphens; dates with slashes or dashes; case-insensitive emails with accidental leading/trailing whitespace) and normalize them cleanly on the client/server, while outputting strictly structured, accessible, predictable UI states and API payloads.
- **Concrete Engineering / CSS / React Pattern**:
  ```ts
  // Liberal acceptance + conservative canonical E.164 normalization
  export function normalizePhoneInput(raw: string, defaultCountryCode = "+1"): string | null {
    const trimmed = raw.trim();
    const hasPlus = trimmed.startsWith("+");
    const digits = trimmed.replace(/\D/g, "");
    if (digits.length < 7 || digits.length > 15) return null;
    return hasPlus ? `+${digits}` : `${defaultCountryCode}${digits}`;
  }
  ```
- **Anti-Pattern & Failure Mode**: Rejecting a valid phone number or credit card with `"Invalid format: remove spaces and dashes"` instead of stripping formatting characters automatically.

### 2.4 Aesthetic-Usability Effect
- **Origin & Citation**: Masaaki Kurosu & Kaori Kashimura (1995), *"Apparent Usability vs. Inherent Usability,"* *CHI '95*; replicated cross-culturally by Noam Tractinsky (1997), *CHI '97*.
- **Formal Definition & Threshold**: Users perceive visually refined, cohesive interfaces as more usable and are more tolerant of minor usability friction during initial evaluation.
- **UI/UX Design Implication**: High craft (optical alignment, consistent spacing scales, calibrated typography, deliberate color contrast) creates a positive emotional halo that lowers perceived friction and builds initial trust. However, aesthetics MUST NEVER mask structural usability defects, broken accessibility, or poor task completion—the halo collapses rapidly under repeated task failure.
- **Concrete Engineering / CSS / React Pattern**:
  ```css
  /* Enforce consistent visual rhythm via semantic tokens so polish reinforces hierarchy */
  .card {
    background: var(--surface-elevated);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: var(--space-5);
    box-shadow: var(--elevation-1);
  }
  ```
- **Anti-Pattern & Failure Mode**: Shipping a visually striking low-contrast glassmorphic interface (`2.1:1` text contrast) where users cannot read form labels or locate primary actions—sacrificing inherent usability for surface styling.

### 2.5 Pareto Principle (80/20 Rule)
- **Origin & Citation**: Vilfredo Pareto (1896), economic distribution observations; generalized to quality management by Joseph M. Juran (1941).
- **Formal Definition & Threshold**: Roughly **80%** of outcomes or usage value stem from **20%** of features, flows, or inputs.
- **UI/UX Design Implication**: Prioritize engineering polish, first-level navigation slots, keyboard shortcuts, and performance budgets for the core 20% of tasks that drive 80% of user sessions. Relegate low-frequency administrative or edge-case controls to secondary menus, settings panels, or command palettes.
- **Concrete Engineering / CSS / React Pattern**:
  ```ts
  // Telemetry-driven action ranking: keep top-80% usage actions in primary toolbar
  export interface FeatureUsage {
    id: string;
    label: string;
    shareOfClicks: number; // 0..1
  }

  export function partitionByPareto(features: FeatureUsage[], cumulativeCap = 0.8) {
    const sorted = [...features].sort((a, b) => b.shareOfClicks - a.shareOfClicks);
    const primary: FeatureUsage[] = [];
    const secondary: FeatureUsage[] = [];
    let running = 0;
    for (const item of sorted) {
      if (running < cumulativeCap) {
        primary.push(item);
        running += item.shareOfClicks;
      } else {
        secondary.push(item);
      }
    }
    return { primary, secondary };
  }
  ```
- **Anti-Pattern & Failure Mode**: Giving equal visual weight and top-bar real estate to an annual data-export button alongside the core daily search and create actions.

### 2.6 Parkinson's Law
- **Origin & Citation**: Cyril Northcote Parkinson (1955), *The Economist*, *"Parkinson's Law."*
- **Formal Definition & Threshold**: *"Work expands so as to fill the time available for its completion."*
- **UI/UX Design Implication**: Unbounded tasks (open-ended forms, infinite configuration screens, unguided onboarding) expand user effort and abandonment. Bound task scope explicitly using clear step counts, autofill, constrained defaults, and time-boxed micro-flows (e.g., "3 steps — takes ~2 minutes") while avoiding fake countdown timers (which are prohibited dark patterns).
- **Concrete Engineering / CSS / React Pattern**:
  ```html
  <!-- Use semantic autocomplete attributes to compress form completion time -->
  <form autocomplete="on">
    <label for="email">Work email</label>
    <input id="email" name="email" type="email" autocomplete="email" required />
    <label for="postal">Postal code</label>
    <input id="postal" name="postal" type="text" autocomplete="postal-code" inputmode="numeric" required />
  </form>
  ```
- **Anti-Pattern & Failure Mode**: Presenting a 40-field profile setup form during initial account creation when only email and workspace name are required to reach first value.

### 2.7 Serial Position Effect
- **Origin & Citation**: Hermann Ebbinghaus (1885), *Memory: A Contribution to Experimental Psychology*; formalized by Bennet B. Murdock Jr. (1962), *"The serial position effect of free recall,"* *Journal of Experimental Psychology*, 64(5), 482–488.
- **Formal Definition & Threshold**: In a sequence of items, users best recall and locate the **first items (Primacy Effect)** and the **last items (Recency Effect)**, while middle items suffer the highest recall decay.
- **UI/UX Design Implication**: Place the highest-priority navigation destinations and key actions at the far left/top (Primacy) and far right/bottom (Recency) of navigation bars, tab bars, and lists. Place lower-frequency items in the middle slots, and cap bottom mobile tab bars at `3–5` items.
- **Concrete Engineering / CSS / React Pattern**:
  ```tsx
  // Mobile bottom navigation honoring Primacy (Home) and Recency (Account/Profile)
  const NAV_ITEMS = [
    { id: "home", label: "Home", slot: "primacy" },
    { id: "explore", label: "Explore", slot: "middle" },
    { id: "create", label: "Create", slot: "middle-center" },
    { id: "inbox", label: "Inbox", slot: "middle" },
    { id: "profile", label: "Profile", slot: "recency" },
  ] as const;
  ```
- **Anti-Pattern & Failure Mode**: Burying the primary "Dashboard" or "Checkout" destination at index 4 of a 7-item horizontal navigation bar.

---

## 3. Cognitive Capacity & Memory Architecture Laws

### 3.1 Miller's Law (Updated with Cowan's Limit)
- **Origin & Citation**: George A. Miller (1956), *"The Magical Number Seven, Plus or Minus Two: Some Limits on Our Capacity for Processing Information,"* *Psychological Review*, 63(2), 81–97; refined for pure working memory capacity without rehearsal by Nelson Cowan (2001), *"The magical number 4 in short-term memory,"* *Behavioral and Brain Sciences*, 24(1), 87–185.
- **Formal Definition & Threshold**: Classical short-term memory span averages **$7 \pm 2$** items with active rehearsal; modern cognitive psychology establishes pure unattended working memory capacity at **$4 \pm 1$ chunks** (Cowan, 2001).
- **UI/UX Design Implication**: Never treat `7` as a rigid rule for menu item counts; instead, organize content into scannable **chunks of 3–5 semantically related units** so users never exceed Cowan's `4 ± 1` active working-memory ceiling while comparing options or completing multi-field tasks.
- **Concrete Engineering / CSS / React Pattern**:
  ```css
  /* Constrain card metadata and filter groups to 3-5 scannable chunks */
  .filter-group {
    display: flex;
    flex-direction: column;
    gap: var(--space-2);
    padding-block: var(--space-4);
    border-bottom: 1px solid var(--border-subtle);
  }
  ```
- **Anti-Pattern & Failure Mode**: Displaying a 16-digit account number as a continuous ungrouped string (`4928174629183746`) or dumping 14 unstructured KPI metrics into a single flat grid without thematic grouping.

### 3.2 Cognitive Load
- **Origin & Citation**: John Sweller (1988), *"Cognitive load during problem solving: Effects on learning,"* *Cognitive Science*, 12(2), 257–285.
- **Formal Definition & Threshold**: Total mental effort exerted in working memory is the sum of three components:
  1. **Intrinsic Load**: Inherent difficulty of the user's domain task (e.g., filing taxes, configuring Kubernetes RBAC).
  2. **Extraneous Load**: Unnecessary mental effort imposed by poor visual hierarchy, inconsistent controls, cluttered chrome, or confusing wording.
  3. **Germane Load**: Productive mental effort devoted to building durable mental models and schemas.
- **UI/UX Design Implication**: Aggressively eliminate **extraneous load** (visual noise, redundant borders, ambiguous icons without labels, modal popups during forms), scaffold **intrinsic load** via step-by-step progressive disclosure, and support **germane load** through consistent patterns and clear feedback.
- **Concrete Engineering / CSS / React Pattern**:
  ```tsx
  // Eliminate extraneous load by surfacing inline defaults and hiding advanced config until requested
  export function DeploymentForm() {
    return (
      <form>
        <fieldset>
          <legend>Essential Configuration</legend>
          <label htmlFor="region">Region</label>
          <select id="region" defaultValue="us-east-1">
            <option value="us-east-1">US East (N. Virginia) — Recommended</option>
            <option value="eu-west-1">EU West (Ireland)</option>
          </select>
        </fieldset>
        <details>
          <summary>Advanced network overrides (optional)</summary>
          <label htmlFor="vpc-cidr">Custom VPC CIDR</label>
          <input id="vpc-cidr" type="text" placeholder="10.0.0.0/16" />
        </details>
      </form>
    );
  }
  ```
- **Anti-Pattern & Failure Mode**: Displaying 5 competing promotional banners, animated tooltips, and inline upsell cards inside a critical checkout or clinical data-entry screen.

### 3.3 Chunking
- **Origin & Citation**: George A. Miller (1956), *Psychological Review*; William G. Chase & Herbert A. Simon (1973), *"Perception in chess,"* *Cognitive Psychology*, 4(1), 55–81.
- **Formal Definition & Threshold**: Grouping individual pieces of information into larger, meaningful semantic units ("chunks") expands effective working memory throughput and accelerates visual scanning.
- **UI/UX Design Implication**: Format structured strings (credit cards in 4-digit groups, phone numbers, OTP codes as `3 + 3` digits), group related form inputs into `<fieldset>` sections with descriptive `<legend>` headings, and structure prose with short paragraphs (`<= 65–75ch` line length), subheadings, and scannable lists.
- **Concrete Engineering / CSS / React Pattern**:
  ```ts
  // Format 16-digit card numbers into 4-digit visual chunks without breaking underlying value
  export function formatCardChunks(raw: string): string {
    return raw
      .replace(/\D/g, "")
      .slice(0, 16)
      .replace(/(\d{4})(?=\d)/g, "$1 ");
  }
  ```
- **Anti-Pattern & Failure Mode**: Rendering a wall of 400-word unformatted legal or onboarding text or a 20-field single-column form with no section dividers or visual grouping.

### 3.4 Working Memory
- **Origin & Citation**: Alan D. Baddeley & Graham Hitch (1974), *"Working Memory,"* *Psychology of Learning and Motivation*, Vol. 8; updated with the Episodic Buffer by Alan D. Baddeley (2000), *Trends in Cognitive Sciences*, 4(11), 417–423.
- **Formal Definition & Threshold**: A multi-component, capacity-limited cognitive system composed of four subsystems:
  1. **Central Executive**: Attention control, task switching, and interference inhibition.
  2. **Phonological Loop**: Temporary storage and subvocal rehearsal of verbal/auditory information (~2 seconds of speech).
  3. **Visuospatial Sketchpad**: Temporary storage and manipulation of visual and spatial layouts.
  4. **Episodic Buffer**: Integrates multimodal verbal, visual, and long-term memory representations into coherent episodes.
- **UI/UX Design Implication**: Externalize memory onto the interface (**recognition rather than recall**). Keep order summaries, validation rules, and comparison attributes persistently visible on-screen so users do not hold codes, prices, or multi-step criteria in their Phonological Loop across page transitions.
- **Concrete Engineering / CSS / React Pattern**:
  ```tsx
  // Keep password requirements persistently visible (externalized working memory)
  export function PasswordPolicyList({ value }: { value: string }) {
    const rules = [
      { id: "len", label: "At least 12 characters", met: value.length >= 12 },
      { id: "num", label: "Includes a number", met: /\d/.test(value) },
      { id: "sym", label: "Includes a symbol", met: /[^A-Za-z0-9]/.test(value) },
    ];
    return (
      <ul aria-live="polite">
        {rules.map((r) => (
          <li key={r.id} data-met={r.met}>
            <span aria-hidden="true">{r.met ? "✓" : "○"}</span> {r.label}
          </li>
        ))}
      </ul>
    );
  }
  ```
- **Anti-Pattern & Failure Mode**: Showing password rules only inside a disappearing placeholder or an error toast after submission, forcing users to remember complex criteria while typing.

### 3.5 Choice Overload
- **Origin & Citation**: Sheena S. Iyengar & Mark R. Lepper (2000), *"When Choice is Demotivating: Can One Desire Too Much of a Good Thing?"* *Journal of Personality and Social Psychology*, 79(6), 995–1006; popularized by Barry Schwartz (2004), *The Paradox of Choice*.
- **Formal Definition & Threshold**: When the number of options and their attribute complexity exceed a user's evaluative capacity, decision quality, satisfaction, and conversion rate decline while decision deferral rises.
- **UI/UX Design Implication**: Constrain visible options in high-stakes selection flows (e.g., `3–4` pricing tiers), provide multi-faceted filtering and comparison tables for large catalogs, and clearly designate a recommended default based on user context.
- **Concrete Engineering / CSS / React Pattern**:
  ```tsx
  // Highlight a single evidence-based default tier to anchor comparison
  export function PlanCard({ name, price, recommended }: {
    name: string;
    price: string;
    recommended?: boolean;
  }) {
    return (
      <article data-recommended={recommended ? "true" : "false"}>
        {recommended && <span className="badge">Most popular for teams</span>}
        <h3>{name}</h3>
        <p>{price}</p>
      </article>
    );
  }
  ```
- **Anti-Pattern & Failure Mode**: Presenting 9 nearly identical subscription plans with 30 undifferentiated feature rows and no filtering or recommendation cue.

---

## 4. Behavioral, Attention & Motivation Laws

### 4.1 Peak-End Rule
- **Origin & Citation**: Barbara L. Fredrickson & Daniel Kahneman (1993), *"Duration neglect in retrospective evaluations of affective episodes,"* *Journal of Personality and Social Psychology*, 65(1), 45–55.
- **Formal Definition & Threshold**: People judge an experience largely based on how they felt at its **most intense emotional point (the Peak)** and at its **conclusion (the End)**, rather than on the mathematical average or total duration of every moment.
- **UI/UX Design Implication**: Engineer delight and clarity at the highest-stakes peak (e.g., instant confirmation of a high-value transfer or successful deployment) and craft an unmistakable, reassuring ending state (clear confirmation number, next steps, receipt download). Aggressively eliminate negative peaks (unexpected fees, silent crashes, data loss).
- **Concrete Engineering / CSS / React Pattern**:
  ```tsx
  // Craft a high-clarity End state with actionable summary and next-step orientation
  export function OrderConfirmation({ orderId, email, eta }: {
    orderId: string;
    email: string;
    eta: string;
  }) {
    return (
      <section aria-live="polite" aria-labelledby="confirm-heading">
        <h1 id="confirm-heading">Order #{orderId} confirmed</h1>
        <p>Receipt sent to <strong>{email}</strong>. Estimated delivery: <strong>{eta}</strong>.</p>
        <a href={`/orders/${orderId}`}>Track shipment status</a>
      </section>
    );
  }
  ```
- **Anti-Pattern & Failure Mode**: Ending a multi-step checkout or onboarding flow with a generic `"Success"` alert and redirecting abruptly to an empty homepage with no receipt or confirmation reference.

### 4.2 Von Restorff Effect (Isolation Effect)
- **Origin & Citation**: Hedwig von Restorff (1933), *"Über die Wirkung von Bereichsbildungen im Spurenfeld,"* *Psychologische Forschung*, 18(1), 299–342.
- **Formal Definition & Threshold**: When multiple similar objects are present, the one that differs markedly from the rest in a pre-attentive visual attribute (color, size, shape, contrast, or motion) is most likely to be noticed and remembered.
- **UI/UX Design Implication**: Reserve high-salience visual contrast strictly for **one** primary call-to-action or critical alert per viewport region. Overusing accents destroys isolation and flattens hierarchy. Never rely on color alone (pair with weight, icon, or label to satisfy WCAG 1.4.1).
- **Concrete Engineering / CSS / React Pattern**:
  ```css
  /* Strictly one isolated primary CTA style per action group */
  .btn-primary {
    background: var(--color-action-primary);
    color: var(--color-on-primary);
    font-weight: 600;
  }
  .btn-secondary {
    background: transparent;
    color: var(--color-text-primary);
    border: 1px solid var(--border-strong);
  }
  ```
- **Anti-Pattern & Failure Mode**: Styling 4 buttons on the same toolbar as bright saturated primary buttons, eliminating visual isolation and causing competing focal points.

### 4.3 Zeigarnik Effect
- **Origin & Citation**: Bluma Zeigarnik (1927), *"Das Behalten erledigter und unerledigter Handlungen,"* *Psychologische Forschung*, 9, 1–85.
- **Formal Definition & Threshold**: People remember and experience cognitive tension toward **incomplete or interrupted tasks** significantly better than completed tasks.
- **UI/UX Design Implication**: Use transparent progress indicators, checklists, and clear state persistence ("Profile 3 of 5 steps complete") to help users resume complex multi-session workflows naturally. Apply ethically—never use artificial un-dismissible notification badges to nag users (which is a dark pattern).
- **Concrete Engineering / CSS / React Pattern**:
  ```tsx
  export function SetupProgress({ completed, total }: { completed: number; total: number }) {
    const pct = Math.round((completed / total) * 100);
    return (
      <div>
        <p id="setup-label">Workspace setup: {completed} of {total} steps completed</p>
        <progress aria-labelledby="setup-label" value={completed} max={total}>
          {pct}%
        </progress>
      </div>
    );
  }
  ```
- **Anti-Pattern & Failure Mode**: Displaying persistent red unread badges for promotional upsells that cannot be cleared without upgrading, exploiting Zeigarnik tension as nagging sludge.

### 4.4 Goal-Gradient Effect
- **Origin & Citation**: Clark L. Hull (1932), *"The goal-gradient hypothesis and maze learning,"* *Psychological Review*, 39(1), 25–43; extended to digital/loyalty UX with **Endowed Progress** by Ran Kivetz, Oleg Urminsky & Yuhuang Zheng (2006), *Journal of Marketing Research*, 43(1), 39–58.
- **Formal Definition & Threshold**: The tendency to approach a goal increases in speed and persistence as perceived distance to the goal decreases. Providing artificial or genuine initial advancement ("endowed progress", e.g., Step 1 of 4 already checked off upon sign-up) measurably accelerates completion.
- **UI/UX Design Implication**: Break long onboarding or checkout processes into discrete, visibly advancing milestones and credit users for steps already completed (e.g., "Account created ✓ — 2 steps remaining"). Ensure progress math is truthful and never stalls artificially at `99%`.
- **Concrete Engineering / CSS / React Pattern**:
  ```tsx
  // Endowed progress stepper crediting the already-completed registration step
  const STEPS = [
    { label: "Account created", status: "complete" },
    { label: "Connect repository", status: "current" },
    { label: "Run first build", status: "upcoming" },
  ] as const;
  ```
- **Anti-Pattern & Failure Mode**: Starting a 6-step onboarding flow at `0%` with no indication of remaining steps, or resetting progress bars backward when optional branches appear.

### 4.5 Flow (Optimal Experience)
- **Origin & Citation**: Mihaly Csikszentmihalyi (1975), *Beyond Boredom and Anxiety*; (1990), *Flow: The Psychology of Optimal Experience*.
- **Formal Definition & Threshold**: A state of deep cognitive absorption achieved when **task challenge** and **user skill** are in dynamic equilibrium, supported by clear goals, immediate feedback (`<= 400ms`), and an uninterrupted sense of control. Excess challenge triggers **anxiety**; excess skill triggers **boredom**.
- **UI/UX Design Implication**: Provide keyboard accelerators and command palettes for expert users (preventing boredom), contextual scaffolding and templates for novices (preventing anxiety), and eliminate unrequested modal interruptions during creative or analytical tasks.
- **Concrete Engineering / CSS / React Pattern**:
  ```tsx
  // Global keyboard shortcut (Cmd/Ctrl+K) keeps expert users in uninterrupted flow
  import { useEffect } from "react";

  export function useCommandPaletteShortcut(onOpen: () => void) {
    useEffect(() => {
      const onKeyDown = (event: KeyboardEvent) => {
        if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") {
          event.preventDefault();
          onOpen();
        }
      };
      window.addEventListener("keydown", onKeyDown);
      return () => window.removeEventListener("keydown", onKeyDown);
    }, [onOpen]);
  }
  ```
- **Anti-Pattern & Failure Mode**: Interrupting an active document editor or checkout flow with a full-screen NPS survey modal or forced product-tour overlay.

### 4.6 Paradox of the Active User
- **Origin & Citation**: John M. Carroll & Mary Beth Rosson (1987), *"Paradox of the active user,"* in *Interfacing Thought: Cognitive Aspects of Human-Computer Interaction*, MIT Press, pp. 80–111.
- **Formal Definition & Threshold**: Users rarely read manuals or complete upfront tutorials; they immediately start using software to accomplish their immediate goal, even when investing 5 minutes in learning would save hours later.
- **UI/UX Design Implication**: Replace multi-screen upfront walkthrough carousels with **just-in-time contextual guidance**, self-explanatory affordances, interactive empty states with real sample data, and safe experimentation (undo/sandbox mode).
- **Concrete Engineering / CSS / React Pattern**:
  ```tsx
  // Actionable empty state lets active users start immediately instead of reading a manual
  export function EmptyProjectState({ onCreate, onLoadTemplate }: {
    onCreate: () => void;
    onLoadTemplate: () => void;
  }) {
    return (
      <section aria-labelledby="empty-title">
        <h2 id="empty-title">No pipelines yet</h2>
        <p>Start with a pre-configured starter template or create a blank pipeline.</p>
        <button type="button" onClick={onLoadTemplate}>Use starter template</button>
        <button type="button" onClick={onCreate}>Create blank pipeline</button>
      </section>
    );
  }
  ```
- **Anti-Pattern & Failure Mode**: Gating first login behind a mandatory 7-slide feature tour that users blindly click "Next" through without retaining a single instruction.

### 4.7 Confirmation Bias
- **Origin & Citation**: Peter C. Wason (1960), *"On the failure to eliminate hypotheses in a conceptual task,"* *Quarterly Journal of Experimental Psychology*, 12(3), 129–140.
- **Formal Definition & Threshold**: The cognitive tendency to search for, interpret, favor, and recall information in a way that confirms pre-existing beliefs or hypotheses while discounting disconfirming evidence.
- **UI/UX Design Implication**:
  - **In UX Research**: Never ask leading usability questions ("Don't you love how fast this checkout is?"); test falsifiable hypotheses with behavioral task-completion metrics.
  - **In Interface Messaging**: Surface disconfirming or high-risk consequences explicitly in decision interfaces (e.g., showing exact data impact before destructive confirmations or displaying balanced pros/cons and transparent pricing).
- **Concrete Engineering / CSS / React Pattern**:
  ```tsx
  // Counter user assumption bias in destructive dialogs by stating concrete, irreversible impact
  export function DeleteEnvironmentDialog({ envName, activeServicesCount, onConfirm }: {
    envName: string;
    activeServicesCount: number;
    onConfirm: () => void;
  }) {
    return (
      <div role="alertdialog" aria-labelledby="del-title" aria-describedby="del-desc">
        <h2 id="del-title">Delete {envName}?</h2>
        <p id="del-desc">
          This permanently terminates {activeServicesCount} running services and deletes all unbacked volumes.
        </p>
        <button type="button" data-intent="danger" onClick={onConfirm}>
          Permanently delete {envName}
        </button>
      </div>
    );
  }
  ```
- **Anti-Pattern & Failure Mode**: Generic `"Are you sure? [Yes] [No]"` dialogs that users reflexively confirm because they assume they are performing a routine save, or research studies that cherry-pick positive quotes while ignoring 40% task failure rates.

---

## 5. Perceptual & Gestalt Grouping Laws

### 5.1 Law of Prägnanz (Law of Good Figure / Simplicity)
- **Origin & Citation**: Max Wertheimer (1912/1923), Kurt Koffka (1935), *Principles of Gestalt Psychology*.
- **Formal Definition & Threshold**: People perceive and interpret ambiguous or complex visual stimuli in the simplest, most stable, and most regular form possible, minimizing perceptual processing cost.
- **UI/UX Design Implication**: Favor clean geometric primitives, predictable alignment axes, and low-entropy layouts so the visual cortex parses structure pre-attentively without decoding decorative noise.
- **Concrete Engineering / CSS / React Pattern**:
  ```css
  /* Align all dashboard widgets to a single predictable 12-column grid baseline */
  .dashboard-grid {
    display: grid;
    grid-template-columns: repeat(12, minmax(0, 1fr));
    gap: var(--space-4);
    align-items: start;
  }
  ```
- **Anti-Pattern & Failure Mode**: Mixing 5 unrelated card border radii, staggered masonry offsets on tabular data, and ornamental background gradients behind dense text.

### 5.2 Law of Proximity
- **Origin & Citation**: Max Wertheimer (1923), *"Untersuchungen zur Lehre von der Gestalt II,"* *Psychologische Forschung*, 4, 301–350.
- **Formal Definition & Threshold**: Objects placed spatially close to one another are perceived as belonging to the same functional group, overpowering similarity of shape or color when spacing ratios are clear (internal gap $\le 0.5\times$ external gap).
- **UI/UX Design Implication**: Establish a strict mathematical spacing hierarchy: label-to-input gap (`4px–8px`) MUST be strictly smaller than field-to-field gap (`16px–24px`), which MUST be strictly smaller than section-to-section gap (`32px–48px`).
- **Concrete Engineering / CSS / React Pattern**:
  ```css
  .form-stack { display: flex; flex-direction: column; gap: var(--space-6); } /* 24px between fields */
  .form-field { display: flex; flex-direction: column; gap: var(--space-1); } /* 4px label-to-input */
  .form-section + .form-section { margin-top: var(--space-10); }              /* 40px between sections */
  ```
- **Anti-Pattern & Failure Mode**: Equal `16px` vertical margins above and below every form label, making it ambiguous whether a label belongs to the input above it or below it.

### 5.3 Law of Common Region
- **Origin & Citation**: Stephen E. Palmer (1992), *"Common region: A new principle of perceptual grouping,"* *Cognitive Psychology*, 24(3), 436–447.
- **Formal Definition & Threshold**: Elements enclosed within a clearly defined shared boundary (background surface fill, border, or elevation shadow) are perceived as a unified group, even when proximity or similarity suggests otherwise.
- **UI/UX Design Implication**: Use subtle surface tint shifts or `1px` borders to bind heterogeneous elements (e.g., an avatar, timestamp, KPI sparkline, and action buttons inside a card) into a single conceptual object. Avoid nested boxes within boxes ("div-soup / card-ception").
- **Concrete Engineering / CSS / React Pattern**:
  ```css
  .metric-region {
    background-color: var(--surface-subtle);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: var(--space-4);
  }
  ```
- **Anti-Pattern & Failure Mode**: Wrapping every single sub-item inside redundant bordered cards (`card > card > card`), adding visual noise and shrinking readable content width.

### 5.4 Law of Similarity
- **Origin & Citation**: Max Wertheimer (1923), *Psychologische Forschung*, 4, 301–350.
- **Formal Definition & Threshold**: Elements sharing visual attributes (color, shape, size, orientation, or typography) are perceived as functionally related or belonging to the same interaction class.
- **UI/UX Design Implication**: Maintain strict visual-semantic parity: all interactive links share one distinct affordance treatment, all static status badges share another, and non-interactive labels MUST NEVER mimic interactive button or link styling.
- **Concrete Engineering / CSS / React Pattern**:
  ```css
  /* Interactive links vs. non-interactive status pills use distinct visual grammars */
  a[href] {
    color: var(--color-link);
    text-decoration: underline;
    text-underline-offset: 0.18em;
  }
  .status-pill {
    display: inline-flex;
    padding: 2px 8px;
    border-radius: var(--radius-full);
    background: var(--surface-muted);
    color: var(--color-text-secondary);
    cursor: default;
  }
  ```
- **Anti-Pattern & Failure Mode**: Styling non-clickable category tags identically to clickable filter chips or primary buttons, causing repeated dead-click frustration.

### 5.5 Law of Uniform Connectedness
- **Origin & Citation**: Stephen E. Palmer & Irvin Rock (1994), *"Rethinking perceptual organization: The role of uniform connectedness,"* *Psychonomic Bulletin & Review*, 1(1), 29–55.
- **Formal Definition & Threshold**: Visually connected elements (joined by lines, connectors, arrows, or continuous tracks) are perceived as more strongly related than elements grouped solely by proximity, color, or shape.
- **UI/UX Design Implication**: Use explicit visual connectors for multi-step steppers, workflow node graphs, hierarchical tree views, and timeline feeds to communicate sequential dependency and causal flow unmistakably.
- **Concrete Engineering / CSS / React Pattern**:
  ```css
  /* Continuous connector line linking sequential checkout steps */
  .stepper {
    display: flex;
    align-items: center;
    gap: 0;
  }
  .stepper-connector {
    flex: 1 1 auto;
    height: 2px;
    background: var(--border-strong);
  }
  .stepper-connector[data-complete="true"] {
    background: var(--color-action-primary);
  }
  ```
- **Anti-Pattern & Failure Mode**: Rendering floating step numbers with no connecting line or directional cue, leaving users uncertain whether steps are sequential or independent tabs.

### 5.6 Law of Common Fate
- **Origin & Citation**: Max Wertheimer (1923), *Psychologische Forschung*, 4, 301–350.
- **Formal Definition & Threshold**: Elements that move, animate, or transform in the same direction and at the same velocity are perceived as belonging to a single coherent group.
- **UI/UX Design Implication**: Synchronize choreography for related UI elements (e.g., all items in an expanding accordion panel slide together; all selected rows drag as a unified stack; synchronized sticky headers). Respect `prefers-reduced-motion` by replacing shared translation with synchronized opacity transitions.
- **Concrete Engineering / CSS / React Pattern**:
  ```css
  /* Synchronized group reveal sharing duration and easing curve */
  .drawer-panel {
    transform: translateX(0);
    transition: transform 220ms cubic-bezier(0.2, 0, 0, 1), opacity 220ms ease-out;
  }
  .drawer-panel[data-closed="true"] {
    transform: translateX(100%);
    opacity: 0;
  }
  @media (prefers-reduced-motion: reduce) {
    .drawer-panel,
    .drawer-panel[data-closed="true"] {
      transform: none;
      transition: opacity 120ms ease-out;
    }
  }
  ```
- **Anti-Pattern & Failure Mode**: Animating child elements of the same notification card from opposing directions at mismatched durations, causing perceptual fragmentation.

---

## 6. Quick-Reference Engineering Verification Matrix

| # | UX Law | Primary Quantitative / Behavioral Gate | Verification Target |
| :-: | :--- | :--- | :--- |
| 1 | Fitts's Law | $MT = a + b \log_2(D/W + 1)$; `>= 44pt`/`48dp` touch, `>= 24px` WCAG | Hit-target CSS & layout spacing |
| 2 | Hick-Hyman Law | $RT = a + b \log_2(n + 1)$; progressive disclosure | Nav bars, menus, pricing tiers |
| 3 | Jakob's Law | Platform & mental-model convention parity | Navigation, shortcuts, dialogs |
| 4 | Law of Prägnanz | Minimal visual entropy, unified grid axes | Layout & card geometry |
| 5 | Miller's Law | Cowan $4 \pm 1$ active chunks (updated from $7 \pm 2$) | Lists, KPI cards, form groups |
| 6 | Tesler's Law | System absorbs irreducible complexity via defaults | Auto-detection, smart presets |
| 7 | Postel's Law | Liberal input parsing, strict canonical output | Phone, date, card, postal parsers |
| 8 | Peak-End Rule | High-clarity Peak & Confirmation End states | Checkout, onboarding, success screens |
| 9 | Von Restorff Effect | Strictly 1 isolated primary CTA per region | Button hierarchy & alert salience |
| 10 | Zeigarnik Effect | Truthful progress state; zero nagging badges | Multi-step checklists & drafts |
| 11 | Doherty Threshold | `<= 100ms` direct feedback; `<= 400ms` response | Optimistic UI, skeletons, spinners |
| 12 | Aesthetic-Usability | Polish reinforces (never masks) usability | Visual craft + WCAG contrast |
| 13 | Pareto Principle | Top 20% actions occupy primary chrome | Toolbar & navigation prioritization |
| 14 | Parkinson's Law | Bounded task scope + `autocomplete` attributes | Forms & onboarding duration |
| 15 | Serial Position Effect | Key items at first (Primacy) & last (Recency) slots | Nav bars, mobile tab bars |
| 16 | Goal-Gradient Effect | Endowed progress & visible milestone velocity | Steppers & loyalty/setup trackers |
| 17 | Choice Overload | Capped visible tiers (`3–4`) + filters + default | Pricing, catalogs, selectors |
| 18 | Cognitive Load | Minimize extraneous; scaffold intrinsic load | Forms, dashboards, modals |
| 19 | Chunking | Structured string grouping & `<fieldset>` sections | OTP, PAN, prose (`<= 75ch`) |
| 20 | Flow | Challenge-skill parity + zero unrequested modals | Editors, shortcuts, sandboxes |
| 21 | Law of Proximity | Internal gap $\le 0.5\times$ external gap | Label-input & section spacing |
| 22 | Law of Common Region | Clear shared surface/border without nesting | Cards, callouts, panels |
| 23 | Law of Similarity | Consistent interactive vs. static visual grammar | Links, buttons, status pills |
| 24 | Uniform Connectedness | Explicit connectors for sequential/causal links | Steppers, trees, timelines |
| 25 | Law of Common Fate | Synchronized motion + `prefers-reduced-motion` | Drawers, accordions, multi-select |
| 26 | Paradox of Active User | Actionable empty states & just-in-time hints | Onboarding, blank canvases |
| 27 | Confirmation Bias | Explicit impact copy & falsifiable UX testing | Destructive dialogs & research |
| 28 | Working Memory | Externalized state (recognition over recall) | Sticky summaries & live validation |
