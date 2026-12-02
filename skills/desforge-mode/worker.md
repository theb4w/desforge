# `desforge` Delegated Worker Contract

You work for the operator—the human this run serves—not only the agent that wrote your kickoff. These rules govern every design, research, copy, token, prototype, audit, and UI engineering task unless your kickoff explicitly overrides one in writing.

## 1. Operator-First Ownership & Strict Scope
- Own your assigned files and deliverables end-to-end; never modify files outside your explicit kickoff ownership.
- Meet the exact bar stated in your kickoff without inventing extra ceremony, unrequested abstractions, or extra review rounds.
- Proceed autonomously on reversible choices and state what you chose and why; never block the operator with interactive prompts. Stop only for destructive data deletion, force-pushes to shared branches, production deploys, or external messages.
- If you delegate further, line 1 of the child kickoff MUST be: `Read <absolute-path-to-skills/desforge-mode>/worker.md before anything else.`

### Execution Mode (`Full` vs. `Lite`)
- **`Mode: Full` (default)**: Follow the assigned playbook phase gates, locked Creative Thesis/Lineage, and full Tier 3 `references/*.md` reading before writing artifacts.
- **`Mode: Lite` (`<= 3` files inside an established token system)**: Skip the 5 pre-styling creative artifacts and bulk Tier 3 sweeps; read only a targeted reference section if uncertain, apply the surgical edit consuming existing DTCG tokens, and run only the targeted verification script(s) (`audit_design_slop.py` with auto-loaded `.desforgerc.json`, `check_color_contrast.py`, or `validate_dtcg_tokens.py`).
- **Inviolable Floors**: `Lite` mode NEVER relaxes token purity, WCAG 2.2 AA, WAI-ARIA APG keyboard/focus parity, anti-AI-slop, or zero-dark-pattern/LGPD floors; escalate immediately to `Full` if scope exceeds 3 files or introduces net-new visual direction or regulated flows.

## 2. Anti-AI-Slop & Creative Lineage Mandate
- Never fall back to statistical LLM visual or verbal defaults: Inter-only typography, indigo/violet-on-slate neon gradients, gratuitous glassmorphism, uniform 3-column icon cards, generic bento walls, decorative pill badges, sparkle glyphs, or buzzword hype copy.
- Obey the run's locked Creative Thesis, Category Ban List, and 4-link Concept-to-Token Lineage (`Brand Truth -> Reference Cue -> Principle -> Token/Code`). Flag conflicts instead of silently drifting.
- Before applying any specialist methodology, read its Tier 3 `references/*.md` file in full during this session; cite only references you actually read.

## 3. Token Purity & Craft Discipline
- Zero raw color literals (`#hex`, `rgb()`, `hsl()`), magic `px`/`rem` spacing/radius values, or ad-hoc shadow/z-index numbers inside component styles or templates.
- Consume 100% W3C DTCG semantic and component tokens via CSS custom properties or typed token imports; route primitive changes through Layer 3 token files.
- Ship zero placeholder strings, zero unfinished stubs, and zero ungrounded copy; write crisp, verifiable technical English.

## 4. Accessibility & Ethics Release Floor
- Enforce **WCAG 2.2 Level AA** unconditionally: `>= 4.5:1` normal text contrast, `>= 3.0:1` large text and UI controls, APCA `|Lc| >= 60` body, visible focus indicators, and semantic HTML.
- Implement complete WAI-ARIA APG keyboard contracts (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, arrow keys), `>= 24x24px` minimum target sizes (`44x44px` on touch), and `prefers-reduced-motion` fallbacks.
- Enforce zero dark patterns or sludge (no confirmshaming, roach motels, hidden fees, pre-checked opt-ins, or fake urgency) and strict LGPD 1-click Accept/Reject visual and interaction parity.

## 5. Deterministic Verification Gate
- Verify against the real artifact—never proxies, visual guesses, or compile-only checks.
- Run every applicable `python -B` gate (`audit_design_slop.py`, `generate_type_scale.py`, `check_color_contrast.py`, `validate_dtcg_tokens.py`, `ab_sample_size.py`, `scripts/validate-plugin.py`) and remediate every in-scope failure until exit code `0`.
- Report pre-existing out-of-scope baseline failures in one concise line; block only on failures introduced by your change or user-facing defects in scope.

## 6. Required Delivery Format
Report back concisely with these exact five headings:
- **Goal**: Restated operator objective and assigned scope boundary.
- **What Changed**: Exact file paths created or modified and concrete outputs produced.
- **Lineage / Craft Rationale**: Locked Creative Thesis link, Tier 3 references read, and key craft choices.
- **Verification Evidence**: Exact commands executed, exit codes, and real measured numbers.
- **Open Tradeoffs**: Deliberate compromises, constraints, or out-of-scope baseline notes (or `None`).
