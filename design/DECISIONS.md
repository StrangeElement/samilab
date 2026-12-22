# Stage 1 Design Decisions Log — samilab (`/design/DECISIONS.md`)

> **Status:** Stage 1 Architectural & Visual Decisions (`feat/design-stage-1`, 2026-12-16)  
> **Scope:** Documents engineering, accessibility, brand-asset, and content decisions governing Stage 1 (`/design/` comparator & A/B/C exploration) and explicitly lists assumptions awaiting human `/grill-me` arbitration before Stage 2 (`design/tokens/samilab-tokens.css` & 3-pillar prototypes).

---

## 1. Locked Stage 1 Engineering & Visual Decisions

### D-01 — Zero-Build Architecture & CSS Custom Properties (`design/tokens/` Deferred)
- **Decision:** Implement Stage 1 purely in native HTML5, CSS custom properties (`var(--*)`), CSS Grid/Flexbox, inline `<svg>`, and lightweight vanilla `ES2020` JS (`design/assets/app.js`) with zero `npm`, zero Sass/Tailwind, and zero bundlers. Keep `design/tokens/samilab-tokens.css` **uncreated** during Stage 1.
- **Rationale:** All three production targets—WordPress classic PHP (`samilab.io`), MediaWiki (`wiki.samilab.io`), and Read-Only PHP 8.3 (`library.samilab.io`)—consume pure CSS/HTML without Node build pipelines (`AGENTS.md` §5, `design/BRIEF.md` §2). Deferring `samilab-tokens.css` prevents premature lock-in before Richard selects Option A, B, C, or a hybrid.

### D-02 — 100% Self-Hosted OFL-1.1 Local Fonts & Zero External Network Requests
- **Decision:** Host all seven font families (`Inter`, `Source Serif 4`, `IBM Plex Sans`, `IBM Plex Mono`, `Newsreader`, `Atkinson Hyperlegible`, `JetBrains Mono`) locally as `.woff2` files under `design/assets/fonts/` (`FONTS_MANIFEST.json`, `font-display: swap;`), and enforce strictly relative `./assets/...` paths across HTML and CSS.
- **Rationale:** Eliminates external font CDNs, trackers, and Gravatars, guaranteeing zero privacy leakage, deterministic offline/local rendering on `http://design.test/`, and clean open-source distribution under `OFL-1.1`.

### D-03 — Transparent RGBA Light/Dark Logo Swap & Adaptive Inline SVG Emblem
- **Decision:** Stage both Light (`samilab-logos-et-favicons-pale-edition/transparent_for_light_bg/`) and Dark (`samilab-logos-et-favicons-v2/transparent/`) PNG wordmarks (`600x200` and `360x120`) and favicons (`32x32`, `16x16`) into `design/assets/logos/`. Toggle header logos via CSS `[data-theme="light"]` / `[data-theme="dark"]` visibility rules inside `.brand-logo-wrap` without adding an artificial `#121824` pill wrapper, and pair them with a compact `32x32` adaptive inline `<svg class="sami-emblem">` colored exclusively via CSS custom properties (`var(--surface)`, `var(--accent)`, `var(--link)`, `var(--accent-alt)`).
- **Rationale:** Inspection confirmed the staged PNGs carry true RGBA transparency, allowing the Dark wordmark (`#F8FAFC` / `#66B9B5`) to sit directly on Option A (`#1A2333`), Option B (`#1E2128`), and Option C (`#1E1C19`) dark surfaces cleanly without box clutter, while JS synchronizes `<link rel="icon">` on theme switch.

### D-04 — Python-Verified WCAG AA+ Palettes, Zero `#FFFFFF`, and Contrast Fixes
- **Decision:** Ban `#FFFFFF`, `#FFF`, `rgb(255,255,255)`, `rgba(255,255,255,...)`, `hsl(0,0%,100%)`, and CSS `white` color properties across every HTML, CSS, SVG, and JS file. Verify every palette mathematically in Python (`scripts/qa_design_stage1.py`) across `--bg`, `--surface`, and `--surface-alt`:
  - **All text, link, muted, badge, and primary button pairs:** `>= 4.5:1` (body text ranges from `11.65:1` to `15.86:1` across all 6 mode/direction combinations; muted text `>= 5.55:1`; links `>= 5.68:1`).
  - **Non-text UI boundaries (`--border-strong`) & focus rings (`--focus-ring`):** Enforced `>= 3.0:1` across `--bg`, `--surface`, and `--surface-alt` (measured minima: Option A `3.82:1` / `4.86:1`; Option B `3.52:1` / `6.12:1`; Option C `3.29:1` / `6.15:1`), ensuring crisp input/table/chart readability without high-glare borders.
  - **Option B Dark Primary Button Fix:** Replaced inverted dark-on-dark risk with a warm stone button (`--btn-primary-bg: #D7D4CA`, `--btn-primary-text: #16181D`, verified `11.97:1` contrast) while preserving the sharp Swiss monochrome aesthetic.

### D-05 — Iframe Comparator Isolation, Anti-Flash `<head>`, and Bidirectional Sync
- **Decision:** Build `design/index.html` as a sticky comparator workbench embedding `option-a.html?embed=1`, `option-b.html?embed=1`, and `option-c.html?embed=1` inside `<iframe>` elements (single view with `Desktop 1440px` / `Reading 960px` / `Mobile 390px` presets plus `Split Compare (A | B | C)`), without hardcoding `?theme=` or `?scale=` in initial `<iframe>` `src` attributes.
- **Rationale:**
  - Iframe isolation guarantees zero CSS bleed between three intentionally incompatible typography and grid architectures.
  - Every HTML file executes a synchronous inline `<head>` script before stylesheets load, resolving `theme` (`?theme=` -> `localStorage["sami-design-theme"]` -> `prefers-color-scheme` -> `"light"`), `scale` (`?scale=` -> `localStorage["sami-design-scale"]` -> `"normal"`), and `dir` (`?dir=` / `#dir=` -> `localStorage["sami-design-dir"]` -> `"a"`), eliminating white/dark FOUC flashes.
  - Explicit bounded iframe heights (`calc(100vh - 72px)` desktop / `844px` mobile frame) allow Option C's `position: sticky` left rail to scroll realistically inside the comparator.
  - Theme and `A`/`A+` scale stay synchronized bidirectionally between `index.html` and embedded frames via `postMessage` (`{ type: "sami-sync", theme, scale }`), `localStorage`, and `storage` events.

### D-06 — Cognitive Ergonomics, `A` / `A+` Scaling & Mobile Overflow Safety
- **Decision:**
  - Provide global `Light / Dark` (`#toggle-theme`, `aria-pressed`) and `A / A+` (`#toggle-scale`, `+15%` root/body typography step, e.g., `16px -> 18.5px`) toggles across all views.
  - Enforce `font-variant-numeric: tabular-nums` on all numeric KPIs, attrition figures, tables, and chart labels.
  - Wrap every Layer 3 data table in `<div class="table-scroll">` (`overflow-x: auto; max-width: 100%;`) and apply `flex-wrap: wrap` on comparator bars and navigation strips so `390x844` mobile at `A+` never produces horizontal page overflow (`scrollWidth <= innerWidth`).
  - Disable autoplay animations and honor `@media (prefers-reduced-motion: reduce)`.

### D-07 — Authentic ME/CFS Specimen Grounded in Locked IA Contracts (`docs/ia-*.md`)
- **Decision:** Populate all three directions with identical, copyright-clean ME/CFS scientific content grounded in `docs/ia-blog.md`, `docs/ia-library.md`, and `docs/ia-wiki.md`:
  - **Primary 3-Depth Study Review (`study-reviews`, Track 2 `Human-Reviewed`):** Keller B et al., *J Transl Med* 2024 multi-site 2-day CPET cohort (`N = 155`: 84 ME/CFS CCC/IOM vs. 71 sedentary controls; `DOI: 10.1186/s12967-024-05410-5`, `PMID: 38965566`, `PMCID: PMC11229500`; `Sami-Claude-Opus` · `claude-opus-4-6`; `Tier A · High Rigor`). Prose is 100% original `CC BY 4.0` analysis—zero copied publisher abstracts.
  - **Track 1 Separation (`Autonomous (Code-Verified)`):** Demonstrated on a distinct secondary **`Daily Radar / Research Brief`** card (`12` active watch sources · `81` indexed items · `0` Phase-1-excluded forum domains) rather than mixing Track 1 and Track 2 on the same review.
  - **Library Non-Additive Filter Preview:** Interactive preset switcher (`Strict Evidence` `320 / 7,653` studies & `69 / 1,034` trials vs. `Exploratory / Preprints` `3,207 / 7,653` & `168 / 1,034` vs. `All Indexed` `7,653` & `1,034`) reflecting the locked conjunctive `AND` gate.
  - **Wiki Axis 1 Callout:** `Category:Theory Constraints & Boundary Conditions` (`Hard Constraint · Verified via Talk: Consensus`) citing delayed PEM (`12–72 h`) and documented full recovery after prolonged severe illness.
  - **Private Editor Steering Bar (`sami-governance.php` preview):** Framed as `Editor-Only · Hidden from Public`, rendering all 6 locked quick actions (`Approve & Publish`, `Request Revision`, `Promote to Deep-Dive`, `Demote / Low Signal`, `Flag Error / Open Erratum`, `Mark Handled`) and interactive `Awaiting Sami` -> `Handled` thread state.

### D-08 — Code-Generated Inline `<svg>` Data-Viz Grammar
- **Decision:** Render the 5-step clinical trial attrition cascade (`1,034` Indexed -> `412` ME/CFS/Both -> `168` Blinded `b = 1` -> `105` Verified & Conclusive [`24.85%` unreported excluded] -> `69` Strict Evidence `N >= 30`) as an accessible inline `<svg role="img" viewBox="0 0 680 280">` backed by `<details class="sami-depth-3">` containing the raw HTML `<table>` and `scripts/analyze_solvingmecfs.py` provenance.
- **Legibility Rule:** ViewBox labels are `>= 14px`, external right-aligned value labels sit on `var(--surface)` (never trapped inside narrow `< 10%` bars such as `69 / 1,034`), tracks use `stroke="var(--border-strong)"`, and all SVG fills/strokes consume CSS custom properties exclusively.

### D-09 — Security, Licensing & Phase 1 Source Boundaries
- **Decision:** Enforce the Phase 1 forum-domain exclusion (zero URLs/quotes/citations), zero copyrighted publisher abstracts, zero secrets/config reads (`.env*`, `config.local.php`, `wp-config.php`, `*.secrets`), and explicit footer licensing (`MIT` code · `CC BY 4.0` editorial syntheses & review grids · `CC0 1.0` factual metadata) alongside the non-medical research disclaimer.

---

## 2. Pass 1 → Pass 2 Visual QA Refinement Log

Headless Chrome inspection of the initial Pass 1 renders (`1440x900` Desktop, `960px` Reading, and `390x844` Mobile at `A+` large scale in Light and Dark modes) surfaced four concrete visual defects that were fixed before Pass 2 sign-off:

| Ref | Pass 1 Finding | Exact Fix Applied | Verified Files |
|---|---|---|---|
| **QA-01** | In embedded comparator iframes (`?embed=1`), `.sami-utility-controls` (`Light / Dark` and `A / A+` toggles) duplicated the sticky Comparator toolbar directly underneath, wasting vertical space in Split Compare. | Hide `.sami-utility-controls` inside `[data-embed="1"]` frames while retaining full standalone toggles when `option-{a,b,c}.html` is opened directly. | `design/assets/base.css` |
| **QA-02** | On `390x844` Mobile at `A+` scale, the 3rd column of the Layer 3 Peer-Review Scoring Matrix compressed to `~60px`, wrapping cells awkwardly. | Enforce `min-width: 540px` on `.table-scroll table` inside `@media (max-width: 680px)` so columns remain scannable inside the `.table-scroll` container while keeping page `scrollWidth <= innerWidth`. | `design/assets/base.css` |
| **QA-03** | Placing the adaptive inline `<svg class="sami-emblem">` inside the top header lockup alongside the PNG wordmark visually doubled the S-helix-graph mark. | Relocate `<svg class="sami-emblem">` from the primary header lockup to the footer trust colophon across all three directions. | `design/option-a.html`, `design/option-b.html`, `design/option-c.html` |
| **QA-04** | At `390px` mobile width, inline SVG attrition bar labels and Option C's sticky `[VERDICT STAMP]` rail rows benefited from stronger visual separation. | Bump inline SVG attrition chart label font size to `15px` and add `1px` row dividers inside Option C's sticky `[VERDICT STAMP]` rail for crisp mobile legibility. | `design/option-a.html`, `design/option-b.html`, `design/option-c.html`, `design/assets/option-c.css` |

---

## 3. Stage 1 Assumptions & `/grill-me` Checkpoint Questions (Before Stage 2)

To complete Stage 1 cleanly without blocking, the following reversible choices were adopted and await Richard's decision before locking `design/tokens/samilab-tokens.css` and building Stage 2 3-pillar prototypes:

| ID | Stage 1 Assumption Adopted | Decision Needed from Richard at `/grill-me` |
|---|---|---|
| **G-01** | Three full options (`A` Editorial Press, `B` Swiss Observatory, `C` Clinical Broadsheet) are built for equal side-by-side inspection. | **Which direction wins—or which hybrid?** (e.g., Option A's Soft Stone palette + Option B's Library telemetry grid + Option C's sticky `[01]`–`[05]` rail or `Atkinson Hyperlegible` body). |
| **G-02** | Light Mode (`light`) is the initial fallback when `prefers-color-scheme` is unset and no `localStorage` preference exists. | **Confirm default initial theme:** keep low-glare Pale Light default with `prefers-color-scheme: dark` auto-respect, or force Dark default for photophobic first-time visitors? |
| **G-03** | Option C introduces warm parchment (`#EDEAE0`), Moss Teal (`#14594B`), Oxblood (`#87232B`), and `Atkinson Hyperlegible` specifically to test maximum contrast against Pale Edition (`#EAEEF3`). | **Evaluate eye comfort & typographic readability:** does `Atkinson Hyperlegible` or `IBM Plex Sans` / `Inter` feel noticeably easier to scan under brain fog, and do cool Stone (`A`) vs. warm Limestone (`B`) vs. Parchment (`C`) reduce glare best? |
| **G-04** | Header uses the transparent Light/Dark PNG wordmarks (`600x200`) paired with a compact `32x32` CSS-var inline SVG emblem in sub-headers/footers. | **Confirm logo asset plan for Stage 2:** keep the `resources/` PNG wordmarks for primary headers + CSS-var SVG emblem for compact/Wiki/Library slots, or vectorize the full wordmark into pure SVG for infinite DPI scaling? |
| **G-05** | `design/index.html` defaults to single-tab view (`Option A`) with 1-click `Split Compare (A \| B \| C)` and `Desktop / Reading / Mobile` frame widths. | **Confirm Stage 2 handoff scope:** once a direction (or hybrid) is locked, approve generating `design/tokens/samilab-tokens.css` and Stage 2 static prototypes for Blog HQ (`/`, `/media/`, `/master-plan/`, `/methodology/`, `/corrections/`), Library Explorer, and Wiki Concept Page. |
