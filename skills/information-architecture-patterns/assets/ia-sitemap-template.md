# Information Architecture Sitemap & Content Inventory Blueprint

Use this production template to specify canonical URL hierarchies, HTML5 landmark structures, page templates, controlled taxonomy terms, and empirical Tree-Test verification tasks for any web application or digital product.

---

## 1. Architecture Metadata & Hierarchy Constraints

| Field | Specification |
| :--- | :--- |
| **Product / Surface** | `Acme Billing Cloud — Web Application` |
| **Primary Organization Scheme** | `Task-Oriented + Topical Hybrid (isolated utility zone)` |
| **Wurman LATCH Secondary Sorts** | `Time (Transactions, Audit Logs), Category (Documents), Hierarchy (Plan Tiers)` |
| **Maximum Hierarchy Depth** | `3 levels (hard ceiling: 4 levels)` |
| **Primary Desktop Navigation** | `Collapsible Left Sidebar (256px expanded / 68px rail)` |
| **Primary Mobile Navigation** | `Bottom Tab Bar (4 core destinations) + More Drawer` |
| **Collection Traversal Standard** | `Classic Pagination (B2B Data Tables) / Load More + Count (Catalogs)` |

---

## 2. Canonical Sitemap & Route Inventory

| Node ID | Depth | Navigation Label (`<= 18` chars) | Canonical URL Pattern | Page Layout Template | Primary `<nav>` Zone | Auth / RBAC Gate |
| :--- | :-: | :--- | :--- | :--- | :--- | :--- |
| `IA-01` | 1 | `Overview` | `/overview` | Dashboard | Sidebar Primary | Authenticated (`member+`) |
| `IA-02` | 1 | `Transactions` | `/transactions` | List-Detail | Sidebar Primary | Authenticated (`member+`) |
| `IA-02.1` | 2 | `Transaction Detail` | `/transactions/:txId` | List-Detail | Breadcrumb | Authenticated (`member+`) |
| `IA-03` | 1 | `Invoices` | `/invoices` | List-Detail | Sidebar Primary | Authenticated (`billing_viewer+`) |
| `IA-03.1` | 2 | `Create Invoice` | `/invoices/new` | Settings / Linear Form | Contextual CTA | Authenticated (`billing_editor+`) |
| `IA-03.2` | 2 | `Invoice Detail` | `/invoices/:invoiceId` | List-Detail | Breadcrumb | Authenticated (`billing_viewer+`) |
| `IA-04` | 1 | `Customers` | `/customers` | Master-Detail | Sidebar Primary | Authenticated (`member+`) |
| `IA-04.1` | 2 | `Customer Profile` | `/customers/:customerId` | Master-Detail | Split List Pane | Authenticated (`member+`) |
| `IA-05` | 1 | `Reports` | `/reports` | Dashboard | Sidebar Primary | Authenticated (`analyst+`) |
| `IA-05.1` | 2 | `Tax Exports` | `/reports/tax-exports` | List-Detail | Local Tabs | Authenticated (`billing_admin`) |
| `IA-06` | 1 | `Settings` | `/settings/profile` | Settings | Sidebar Utility | Authenticated (`member+`) |
| `IA-06.1` | 2 | `Team & Roles` | `/settings/team` | Settings | Settings Left Rail | Authenticated (`workspace_admin`) |
| `IA-06.2` | 2 | `Plan & Billing` | `/settings/billing` | Settings | Settings Left Rail | Authenticated (`billing_admin`) |
| `IA-06.3` | 2 | `Security & SSO` | `/settings/security` | Settings | Settings Left Rail | Authenticated (`workspace_admin`) |
| `IA-07` | 1 | `Sign In` | `/login` | Authentication | Enclosed (No Nav) | Public |
| `IA-08` | 1 | `Upgrade Checkout` | `/checkout/:planId` | Checkout | Enclosed Stepper | Authenticated (`billing_admin`) |

---

## 3. HTML5 Landmark & ARIA Mapping Contract

| Landmark Element | Required `aria-label` | Scope & Persistence | Keyboard & Skip-Link Behavior |
| :--- | :--- | :--- | :--- |
| `<a href="#main-content">` | Visually hidden until `:focus-visible` | Global (first DOM focusable node) | Jumps directly to `<main id="main-content" tabindex="-1">` |
| `<header role="banner">` | Implicit banner | Global utility bar (`64px` height) | Houses `Cmd+K` Command Palette trigger, notifications, account menu |
| `<aside><nav>` | `aria-label="Workspace"` | Global desktop sidebar / mobile drawer | Collapsible with `aria-expanded`; active link carries `aria-current="page"` |
| `<nav>` (Mobile) | `aria-label="Primary"` | Mobile `< 768px` fixed bottom tab bar | 4 top destinations (`Overview`, `Transactions`, `Invoices`, `Customers`) + `env(safe-area-inset-bottom)` |
| `<main id="main-content">` | Implicit main | Route-specific layout template | Contains `<nav aria-label="Breadcrumb">` on all depth `>= 2` views |
| `<footer role="contentinfo">` | Implicit contentinfo | Supplemental links (Status, Docs, Legal) | Always reachable (never blocked by Infinite Scroll) |

---

## 4. Controlled Vocabulary & Search Synonym Rings

| Canonical Label | Prohibited Internal / Jargon Aliases | Search Synonym Ring (Indexed Equivalents) |
| :--- | :--- | :--- |
| `Transactions` | `Ledger Entries`, `Charge Objects` | `payments`, `charges`, `refunds`, `payouts`, `transfers` |
| `Invoices` | `AR Docs`, `Billing Statements` | `bills`, `receipts`, `credit notes`, `quotes`, `unpaid` |
| `Team & Roles` | `IAM Policies`, `Tenant Bindings` | `users`, `members`, `permissions`, `invite`, `admin access` |
| `Security & SSO` | `IdP Config`, `AuthN Gate` | `SAML`, `OIDC`, `Single Sign-On`, `MFA`, `2FA`, `passkeys`, `audit log` |

---

## 5. Empirical IA Validation Plan (Card Sorting & Tree Testing)

### 5.1 Card Sorting Specification
- **Method**: Open Card Sort (`n = 25` target users) followed by Closed Card Sort confirmation (`n = 25`).
- **Card Deck**: `42` concrete task/content cards free of shared prefix words.
- **Clustering Cutoff**: Dendrogram Best Merge Method (BMM) threshold `>= 60%` pairwise similarity.

### 5.2 Tree-Test Task Matrix (Non-Leading Prompts)

| Task ID | Scenario Prompt (Zero Exact Label Leakage) | Designated Target Node | Target Success | Target Directness | Target First-Click |
| :--- | :--- | :--- | :-: | :-: | :-: |
| `TT-01` | *"A client says they never received the PDF bill for last month's retainer. Where would you go to resend it?"* | `IA-03` (`/invoices`) | `>= 85%` | `>= 80%` | `>= 85%` |
| `TT-02` | *"Your accountant needs a CSV file summarizing VAT collected this quarter. Where would you download it?"* | `IA-05.1` (`/reports/tax-exports`) | `>= 80%` | `>= 75%` | `>= 80%` |
| `TT-03` | *"A new finance manager joined your company and needs permission to approve refunds. Where would you add them?"* | `IA-06.1` (`/settings/team`) | `>= 85%` | `>= 80%` | `>= 85%` |
| `TT-04` | *"IT security requires all employees to log in through Okta. Where would you configure this?"* | `IA-06.3` (`/settings/security`) | `>= 80%` | `>= 75%` | `>= 80%` |
| `TT-05` | *"You want to verify whether a customer's card payment from Tuesday succeeded or failed. Where would you check?"* | `IA-02` (`/transactions`) | `>= 85%` | `>= 80%` | `>= 85%` |
