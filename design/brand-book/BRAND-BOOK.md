# samilab Master Brand Book & Consolidated Visual Identity

> **Status:** Stage 2 — Phase A Brand Consolidation (`feat/design-stage-2`)  
> **Scope:** Authoritative visual, typographic, chromatic, editorial, and brand-mark contract across **samilab Observatory** (`samilab.io`), **Research Memory Wiki** (`wiki.samilab.io`), and **Scientific Library** (`library.samilab.io`).  
> **Phase Boundary:** **Phase A** documents and previews the consolidated token contract inside the static Brand Book portal (`design/brand-book/`). Production stylesheet `design/tokens/samilab-tokens.css`, WordPress themes/plugins, MediaWiki skins, and PHP 8.3 Library templates are **explicitly deferred to Phase B** pending human `/grill-me` approval.

---

## 1. Brand Thesis & Consolidated Architecture

**samilab** is an open-science ME/CFS research observatory, analytical registry, and structured research memory built to turn fragmented biomedical evidence into irrefutable, decision-ready clarity for researchers, funders, clinicians, policymakers, and patients living with severe cognitive fatigue and photophobia.

### 1.1 Synthesis of Stage 1 Options A, B, and C ("1 Master System, 3 Canonical Role Densities")

Stage 1 evaluated three genuinely divergent Observatory directions (*Option A: Scrolled Evidence Atlas*, *Option B: Live Telemetry Cockpit*, and *Option C: Investigative Broadsheet & Dossier Deck*). Stage 2 consolidates their proven strengths into **one master chromatic system, one primary typographic voice, and one `S + double helix + AI data graph` brand family**, expressed across three canonical layout densities tailored to page purpose:

| Pillar / Page Role | Stage 1 Lineage Absorbed | Layout, Navigation & Interaction Contract |
|---|---|---|
| **Observatory `/` (Layer 0 Macro Persuasion)** | **Option C** (`7+5` asymmetrical broadsheet & `3×2` Dossier Deck) + **Option A** (scrolled narrative rhythm) | Single-row compact masthead (`Observatory · Wiki · Library`, `Light / Dark`, `A / A+`), sober assertion headline + Layer 0 co-pillars (clinical severity + recoverable economic dividend), `4` macro denominators (`3.3M`, `-0.29`, `>3,000:1`, `5%`), `7+5` focal chart pairing disability against funding/trials, and `6` Layer 1 Living Dossier portals (`/reality/`, `/funding-gap/`, `/trials/`, `/constraints/`, `/master-plan/`, `/media/`). |
| **Telemetry Cockpit (`library.samilab.io` & `/trials/`)** | **Option B** (`256px` persistent rail + OWID Grapher + non-additive `AND` Gate) | Persistent `256px` left Observatory rail (collapsing to a toggleable drawer `< 960px`), hairline ledger strips, OWID-style `Chart \| Raw Data Table \| Citations & Provenance` tabs, `Preset A vs. Preset B` comparison mode, and non-additive conjunctive `AND` Evidence Gate (`1,034 → 69` trials; `7,653 → 320` studies). |
| **Living Dossier & Wiki (`samilab.io` L1/L2 & `wiki.samilab.io`)** | **Option A** (3-Depth progressive disclosure) + **Option C** (`60–72ch` Hyperlegible reading sheet) | **Layer 1** blunt 15-second Verdict Card → **Layer 2** airy `60–72ch` structured analysis + inline data SVG + inline acronym glosses → **Layer 3** collapsed `<details class="sami-depth-3">` raw tables, scoring grids, and Python `scipy` provenance. Wiki pages anchor every synthesis with a **Status Banner** (`Hard Constraint` / `Strong Regularity` / `Provisional`), `tabular-nums` **Evidence Ledger**, and **`Talk:`** multi-agent deliberation badge. |

### 1.2 Cross-Pillar Canonical Boundaries (`Observatory · Wiki · Library`)

Every piece of data lives in one canonical home with zero cross-database SQL coupling:
- **Observatory (`samilab.io`, Classic WordPress PHP 8.3):** Layer 0 macro persuasion, Layer 1 Living Thematic Dossiers, Layer 2 temporal dispatches (`research-briefs`, `study-reviews`, `synthesis`, `impact-media`, `media-watch`) plus 1-click operational streams (`Watch Radar`, `Daily Logs`, `AI & Methods`), R&D trust anchors (`/methodology/`, `/corrections/`, `/about/`), and the private editor-only 6-action steering dock (`Approve & Publish`, `Request Revision`, `Promote to Deep-Dive`, `Demote / Low Signal`, `Flag Error / Open Erratum`, `Mark Handled`).
- **Research Memory Wiki (`wiki.samilab.io`, MediaWiki, `CC BY 4.0`):** Six-axis adaptive research memory (*Theory Constraints & Boundary Conditions*, *Hypotheses & Mechanisms*, *Promising Leads & Open Decisive Tests*, *Closed Avenues & Dead Ends*, *Core ME/CFS Biology*, *SAMI Research Strategy*), formal `Hard Constraint` falsification matrix, reopening criteria, and transparent `Talk:` deliberation records.
- **Scientific Library (`library.samilab.io`, Read-Only PHP 8.3 + MariaDB `SELECT`-only / static cache):** Canonical registry of `7,653+` studies, `1,034+` clinical trials, `400` cohorts (with explicit `overlap_group` deduplication), `228` public datasets, semantic entity/relation graph, and `CC0 1.0` / `CC BY 4.0` open exports (strictly excluding copyrighted publisher abstracts and local NAS-only `FULLTEXT`).

---

## 2. Photophobia & Anti-Halation Color System (Low-Glare Mineral-Eucalyptus Pale Edition)

ME/CFS frequently causes **photophobia** (glare pain on pure white (`100% L`) surfaces) and **astigmatic halation** (bright chalk text blooming on near-black `< 16% L` backgrounds). Standard light and dark palettes fail both ends.

### 2.1 Hard Chromatic & Luminance Law

1. **Zero Pure White (`100% L`) Anywhere:** Pure white (`100% L`), near-white cards (`> 85% L`), and CSS/SVG named pure-white values are **strictly forbidden** across all HTML, CSS, SVG, JS, documentation, and generated visual plates.
2. **Light Mode Luminance Envelope:**
   - Canvas (`--bg`): **`74.0% – 82.0%`** HSL Lightness (`L`).
   - Elevated reading/chart surface (`--surface`): **`<= 85.0%`** HSL `L`.
   - Recessed rail/table strip (`--surface-alt`): **`70.0% – 77.5%`** HSL `L`.
3. **Dark Mode Anti-Halation Envelope:**
   - Canvas (`--bg`): **`16.0% – 22.0%`** HSL `L`.
   - Recessed rail/panel (`--surface-alt`): **`16.0% – 20.0%`** HSL `L` (never `< 16.0%`).
   - Elevated surface (`--surface`): **`20.5% – 25.0%`** HSL `L`.
   - Primary ink (`--text`): **`82.0% – 88.0%`** HSL `L` (soft mineral chalk).
4. **Python-Verified Contrast Across ALL 3 Surfaces (`--bg`, `--surface`, `--surface-alt`):**
   - `--text`: **`>= 7.0:1` (WCAG AAA)** on every surface in both Light and Dark modes.
   - `--text-secondary`, `--muted`, `--link`, `--accent`, `--accent-alt`, `--warn`, `--danger`, plus all semantic badges and primary buttons: **`>= 4.5:1` (WCAG AA)** on every surface.
   - `--border-strong`, `--focus-ring`, `--chart-1..3`, `--chart-muted`: **`>= 3.0:1`** on every surface.

### 2.2 Complete Verified Light & Dark Token Matrix

All Hex values, HSL `L%` values, and minimum Contrast Ratios (`min CR` across `--bg`, `--surface`, and `--surface-alt`) below were verified mathematically via Python 3 WCAG 2.1 relative-luminance calculations:

| Token | Role | Light Hex | Light `L%` | Light `min CR` | Dark Hex | Dark `L%` | Dark `min CR` | Gate |
|---|---|---|---:|---:|---|---:|---:|---|
| `--bg` | Primary canvas | `#C2CBC8` | `77.8%` | — | `#273136` | `18.2%` | — | Envelope |
| `--surface` | Elevated reading & chart frame | `#CFD8D5` | `82.9%` | — | `#313D43` | `22.7%` | — | Envelope |
| `--surface-alt` | Recessed rail & table strip | `#B6C0BC` | `73.3%` | — | `#232D31` | `16.5%` | — | Envelope |
| `--border` | Subtle `1px` structural hairline | `#94A19C` | `60.6%` | `1.44:1` | `#485860` | `32.9%` | `1.51:1` | Hairline |
| `--border-strong` | Input & high-clarity divider | `#465550` | `30.4%` | `4.21:1` | `#8A9EA6` | `59.6%` | `4.00:1` | `>= 3.0:1` |
| `--focus-ring` | `2px` keyboard focus outline | `#103F75` | `26.1%` | `5.66:1` | `#8AC2FA` | `76.1%` | `5.95:1` | `>= 3.0:1` |
| `--text` | Primary body & heading ink | `#111817` | `8.0%` | **`9.65:1`** | `#D4E0DE` | `85.5%` | **`8.26:1`** | `>= 7.0:1` AAA |
| `--text-secondary` | Supporting copy & captions | `#222F2C` | `15.9%` | `7.45:1` | `#BDCCC9` | `77.1%` | `6.73:1` | `>= 4.5:1` AA |
| `--muted` | Metadata, axis ticks, timestamps | `#344440` | `23.5%` | `5.50:1` | `#A3B5B2` | `67.5%` | `5.22:1` | `>= 4.5:1` AA |
| `--link` | Interactive hyperlinks & citations | `#103F75` | `26.1%` | `5.66:1` | `#8AC2FA` | `76.1%` | `5.95:1` | `>= 4.5:1` AA |
| `--accent` | Primary brand teal (`lab`, active UI) | `#0A4E4B` | `17.3%` | `5.11:1` | `#76D4CE` | `64.7%` | `6.43:1` | `>= 4.5:1` AA |
| `--accent-alt` | Positive / replicated signal (`Tier A`) | `#0C5237` | `18.4%` | `4.94:1` | `#7AD4AA` | `65.5%` | `6.29:1` | `>= 4.5:1` AA |
| `--warn` | Provisional / contested warning | `#663E05` | `21.0%` | `4.99:1` | `#EBB96B` | `67.1%` | `6.22:1` | `>= 4.5:1` AA |
| `--danger` | Focal severity / underfunding alert | `#7D1B24` | `29.8%` | `5.48:1` | `#F59C98` | `77.8%` | `5.37:1` | `>= 4.5:1` AA |
| `--chart-1` | Primary chart series (brand teal) | `#0A4E4B` | `17.3%` | `5.11:1` | `#76D4CE` | `64.7%` | `6.43:1` | `>= 3.0:1` |
| `--chart-2` | Secondary chart series (science blue) | `#103F75` | `26.1%` | `5.66:1` | `#8AC2FA` | `76.1%` | `5.95:1` | `>= 3.0:1` |
| `--chart-3` | Focal anomaly / deficit series | `#7D1B24` | `29.8%` | `5.48:1` | `#F59C98` | `77.8%` | `5.37:1` | `>= 3.0:1` |
| `--chart-muted` | Peer-disease comparator baseline | `#4B5A56` | `32.4%` | `3.89:1` | `#92A6A2` | `61.2%` | `4.36:1` | `>= 3.0:1` |

#### Paired Surface Tokens (Badges & Primary Actions)

| Pair | Light (`text` / `bg`) | Light `CR` | Dark (`text` / `bg`) | Dark `CR` | Gate |
|---|---|---:|---|---:|---|
| `--badge-text` / `--badge-bg` | `#093836` / `#AFC3C0` | `6.99:1` | `#9CE5E0` / `#204347` | `7.52:1` | `>= 4.5:1` |
| `--badge-blue-text` / `--badge-blue-bg` | `#0E3460` / `#B0C1D6` | `6.82:1` | `#A9D3FC` / `#213B59` | `7.31:1` | `>= 4.5:1` |
| `--badge-warn-text` / `--badge-warn-bg` | `#543202` / `#CFC1A8` | `6.46:1` | `#F2CA85` / `#4A3A1E` | `7.08:1` | `>= 4.5:1` |
| `--badge-danger-text` / `--badge-danger-bg` | `#69131B` / `#D1B5B9` | `6.45:1` | `#F8B3B0` / `#52282C` | `7.10:1` | `>= 4.5:1` |
| `--btn-primary-text` / `--btn-primary-bg` | `#D8E0E9` / `#15324C` | `9.90:1` | `#161E29` / `#8AC2FA` | `8.93:1` | `>= 4.5:1` |

> **Per-Surface Light Verification Detail:** `--text` (`#111817`) achieves `10.86:1` on `--bg` (`#C2CBC8`), `12.37:1` on `--surface` (`#CFD8D5`), and `9.65:1` on `--surface-alt` (`#B6C0BC`). In Dark Mode, `--text` (`#D4E0DE`) achieves `9.83:1` on `--bg` (`#273136`), `8.26:1` on `--surface` (`#313D43`), and `10.41:1` on `--surface-alt` (`#232D31`).

---

## 3. Typography, Spatial Grid, Hairlines & Motion

### 3.1 Self-Hosted OFL-1.1 Font Pairing (Zero External CDNs)

All fonts load strictly from local `.woff2` binaries (`design/assets/fonts/`, verified `wOF2` headers in `FONTS_MANIFEST.json`, `font-display: swap;`) with **`font-synthesis: none;`** enforced globally on `html` so missing font weights never trigger blurry browser-synthesized faux bold or faux oblique.

| Token | Font Family & Fallback | Bundled Weights ONLY | Strictly Forbidden Weights | Canonical Usage |
|---|---|---|---|---|
| **`--font-display`** | `"Newsreader", Georgia, serif` | `400`, `400 italic`, `500`, `600` | `700`, `800`, `900`, `500 italic` | Assertion `h1`–`h3` display titles, editorial emphasis, dossier headers. Tight leading `1.08–1.16`, tracking `-0.02em` to `-0.03em`. |
| **`--font-body`** | `"Atkinson Hyperlegible", system-ui, -apple-system, sans-serif` | `400` normal, `700` normal | `500`, `600`, `italic` | All UI navigation, buttons, body prose, KPI numbers, tables, and chart labels. Generous prose leading `1.60–1.66`, measure `60–65ch` (`max-width: 65ch`), `font-variant-numeric: tabular-nums` on numbers/tables. |
| **`--font-mono`** | `"IBM Plex Mono", ui-monospace, monospace` | `400`, `500`, `600` normal | `700`, `italic` | Scoped **strictly** to literal `DOI` / `PMID` / `NCT` identifiers, CSS custom property names, URL slugs, filter query tokens, and `<code>` blocks. |
| **Phase B Cockpit Extension (`library.samilab.io`)** | `"IBM Plex Sans", system-ui, sans-serif` + `"IBM Plex Mono"` | `IBM Plex Sans` `400`, `500`, `600`, `700` normal | `italic` | Dense multi-column Telemetry Cockpit filter controls and data ledgers (clean `<= 2`-family pairing with `IBM Plex Mono`). |

**Global CSS Typographic Hygiene:**
- `html { font-synthesis: none; }`
- `h1, h2, h3, h4 { text-wrap: balance; }`
- `p, li { text-wrap: pretty; }`
- `a { text-underline-offset: 0.18em; }`
- `.tabular-nums, td, th, .kpi-val { font-variant-numeric: tabular-nums; }`

### 3.2 Modular Type Scale & `A / A+` Comfort Scaling

| Scale Step | CSS Size | Pixel Equiv (`16px` base) | Usage Rule |
|---|---|---|---|
| `--text-xs` | `0.75rem` | `12px` | Footnote provenance and collapsed Layer 3 micro-labels ONLY (**never above the fold**; all above-the-fold UI/meta labels must stay **`>= 0.8125rem` / `13px`**). |
| `--text-sm` | `0.875rem` | `14px` | Table cells, compact metadata, secondary controls, chart footnotes. |
| `--text-base` | `1rem` | `16px` | Body prose (`1.03125rem` / `16.5px` allowed on long-form Dossier reading sheets), standard buttons, nav links. |
| `--text-lg` | `1.25rem` | `20px` | Section subheads, deck leads, Verdict Card assertions. |
| `--text-xl` | `1.75rem` | `28px` | Dossier section titles, figure assertion headlines. |
| `--text-display` | `clamp(2.1rem, 3.6vw, 3.25rem)` | `33.6px–52px` | Layer 0 Observatory `h1` headline only. |

- **`A / A+` Comfort Toggle:** Toggling `html[data-scale="large"]` scales root font size cleanly to **`18.4px`** (`+15%`) with zero horizontal overflow (`scrollWidth <= innerWidth`) down to `390px` mobile.
- **Anti-Flash `<head>` Persistence:** An inline synchronous `<head>` script reads `localStorage.getItem("sami-design-theme")` (`light` | `dark`) and `localStorage.getItem("sami-design-scale")` (`normal` | `large`) before any stylesheet paints, eliminating glare flashes on load.

### 3.3 Spatial Grid, `1px` Hairlines, Concentric Radii & Motion

- **`4px / 8px` Spacing Scale:** Every margin, padding, and gap snaps to `4, 8, 12, 16, 24, 32, 48, 64px` (no arbitrary `13px`, `19px`, or `27px`).
- **`1px` Hairline Depth:** Structural hierarchy comes strictly from `1px solid var(--border)` / `var(--border-strong)` rules and deliberate luminance steps between `--bg`, `--surface`, and `--surface-alt`. **Zero blurred `box-shadow`, zero frosted glassmorphism, zero neon glow.**
- **Concentric Radii:** `--radius: 4px` on outer cards, plates, and dialogs; `--radius-sm: 2px` on nested inputs, badges, and buttons (`max(0, outer - padding)`).
- **Motion & Vestibular Discipline:**
  - Interactive transitions run `140–220ms cubic-bezier(0.22, 1, 0.36, 1)` on explicit properties only (e.g., `background-color`, `border-color`, `color`) — **never `transition: all`**.
  - Theme (`Light / Dark`) and scale (`A / A+`) toggles run at **`0ms`**.
  - `@media (prefers-reduced-motion: reduce)` collapses all transitions and animations to `0ms`.
  - **Zero autoplay media, zero parallax scrolling, zero scroll-hijacking.**

---

## 4. Editorial Tone, Framing & Acronym Rules (`BRD-2026-005`)

Every word on `samilab` must survive a 30-second audit by a skeptical NIH institute director, Treasury analyst, or senior science editor:

1. **Sober Anti-Hype Policymaker Register:** Write with calm empirical precision. Zero advocacy clichés, zero exclamation marks, zero SaaS/AI hype phrases, and zero unsupported adjectives. Let comparative data (`-0.29` EQ-5D vs. `-0.14` Stroke) and primary identifiers (`PMID`, `DOI`, `NCT`) carry the argument.
2. **Co-Pillar Persuasion (Clinical Demolition + Recoverable Economic Dividend):** Always pair irrefutable biological/clinical disability with the macro fiscal opportunity cost: tens of billions in annual GDP, labor output (`89% → 35%` employment collapse), and tax revenue forfeited each year due to `~14×` underfunding (`$12M` FY2025 NIH RCDC vs. `$36–$51B/yr` pre-COVID / `$149–$362B/yr` post-COVID US toll).
3. **Layer 0 Denominator Rule:** Large corpus counts (`7,653` studies, `1,034` trials) appear **exclusively as denominators or filter baselines** (`320 / 7,653 = 4.18%`, `69 / 1,034 = 6.67%`, `11 / 1,034 = 1.06%`) — never as uncontextualized vanity KPIs.
4. **No Public "60 fps" Marketing:** Code-driven `60 fps` video rendering is an internal production quality standard (`AGENTS.md` §6), never a public feature headline or marketing badge on Observatory pages or mockups.
5. **Inline Acronym Glossary Mandate:** Every first occurrence of a technical acronym on a public page or briefing plate must be glossed inline (or linked directly to its canonical Wiki/Glossary anchor):

| Acronym | Mandatory First-Occurrence Gloss |
|---|---|
| **`EQ-5D`** | *EuroQol 5-Dimension health utility index (EQ-5D-3L)* — standardized `0–1` health-related quality-of-life utility scale (`0.469` mean / `-0.29` disutility in ME/CFS; `PMID: 26147503`). |
| **`PEM`** | *Post-exertional malaise (PEM)* — hallmark delayed (`12–72 h`) multisystem symptom and functional collapse triggered by physical, cognitive, or orthostatic exertion. |
| **`CPET`** | *2-day cardiopulmonary exercise testing (CPET)* — consecutive-day maximal exercise protocol demonstrating objective Day-2 `VO2` and workload failure (`PMID: 38965566`). |
| **`DALY`** | *Disability-adjusted life year (DALY)* — combined metric of years of life lost and years lived with disability used for NIH burden-to-funding equity regressions (`PMID: 32568148`). |
| **`RCDC`** | *Research, Condition, and Disease Categorization (RCDC)* — official NIH RePORT spending taxonomy (`$12M` actual FY2025 for ME/CFS). |
| **`GWAS`** | *Genome-wide association study (GWAS)* — population-scale genetic scan (`DecodeME`: `8` neural/immune loci across `15,579` cases vs. `259,909` controls). |

### 4.1 The Cold-Reader / Indifferent Visitor Doctrine ("Zero Prior Context → Instant Undeniable Clarity")

Beyond serving researchers and patients, **Observatory Layer 0 MUST be engineered from the viewpoint of a visitor who knows nothing about ME/CFS and starts completely indifferent** — respecting their time and attention from the very first second:

1. **Immediate 4-Step Intuition Arc (Zero Seconds for Dismissive Doubt):** Before asking a visitor to scroll or click, visuals and assertion headlines must instantaneously answer: *(1) What is it?* (proven biological disease — 8 neural/immune genetic loci, objective Day-2 exercise collapse, post-exertion muscle tissue damage, not "tiredness"); *(2) Why does it matter right now?* (lowest quality of life of 20 chronic diseases, worse than stroke; `89% → 35%` workforce crash; `3.3M` US adults); *(3) Why is today's model indefensible?* (active negative-return spending); *(4) Why is bold action guaranteed to pay off?* (investment cost is a rounding error beneath both inaction and current waste).
2. **Zero Jargon Wall:** Never force a cold reader to decode clinical acronyms (`EQ-5D`, `PEM`, `CPET`, `DALY`, `YLD`, `RCDC`) before grasping the human and economic stakes. Always lead with plain-English comparisons (*"worse than stroke"*, *"pays billions to make patients sicker"*, *"<1% of fair disability funding"*) and anchor the exact technical term + `PMID`/`DOI` right beneath or inside the expandable layer.
3. **Explicit Three-Scenario Framing (Active Negative-Return < Passive Inaction << Bold Biomedical Investment):** Every macro economic visualization MUST explicitly distinguish **three** policy states — never just two:
   - **Scenario 1 — Current Model (Active Denial & Negative Return — *Worst Possible Scenario*):** Societies spend billions in uncurative direct healthcare (`AUD $23,022/pt`, `12.1` GP + `10.6` specialist visits/yr; `$2–$7B/yr` US baseline), subject patients to `6.7`-year diagnostic delays (`90.5%` told psychosomatic; delay lowers recovery `OR = 0.98`), prescribe Graded Exercise Therapy that **worsens `54%–74%`** of patients (`n = 18,093`), pushing mild cases into severe disability where **indirect costs multiply `2.27×`** (`AUD $63,400/pt/yr`), spill over onto families (`1,418` pairs, `30` countries), and funnel `30.8%` of ME/CFS trials (plus the #1 2026 Long COVID trial class) into exercise/rehab. This is **literally worse than passive inaction**.
   - **Scenario 2 — Passive Inaction (Stop Harm, `$0` R&D):** Halting harmful/psychosomatic spending avoids iatrogenic escalation, yet still bleeds `$36–$51B/yr` (pre-COVID) / `$149–$362B/yr` (post-COVID US) indefinitely (`5%` median recovery, `0` approved drugs).
   - **Scenario 3 — Bold Biomedical Investment (Guaranteed-Win Floor):** Even a **$1B/yr national moonshot (`83.3×` current `$12M` NIH)** equals only **`0.28%–0.67%`** of annual post-COVID US losses (`1.96%–2.78%` pre-COVID), breaking even at **`<1%` disability reduction** — and even an HIV-scale **$3.2B/yr** effort (`266.7×` NIH) remains `<2.2%` of annual post-COVID losses. No realistic research budget can cost more than inaction, let alone today's negative-return status quo.

---

## 5. Brand Mark Governance (`S` + Double Helix + AI Data Graph)

The `samilab` brand mark unifies three foundational ideas: the letter **`S`**, a **DNA double helix**, and an **AI data graph (nodes + edges)**.

### 5.1 Hybrid Asset Strategy: HD Raster Core Lockup vs. SVG Micro-Icons

| Format & File | Role & Canonical Context | Color Mechanism |
|---|---|---|
| **HD Raster Core Lockup (`logo-core-light.png`, `logo-core-dark.png`, `resources/.../samilab-logo-hd-1200x400.png`)** | Editorial brand boards, OpenGraph social cards (`1200×630`), presentation title slides, press/media kits, and standalone print/PDF covers. | Fixed calibrated Mineral-Eucalyptus (`#CFD8D5` Light / `#273136` Dark) flat grounds; `sami` in primary ink, `lab` in brand teal, uppercase tracked subtitle `ME/CFS RESEARCH AI & DATA`. |
| **Inline `<svg class="sami-brand-mark">` (Web Navigation Headers)** | Primary web mastheads across `samilab.io`, `wiki.samilab.io`, `library.samilab.io`, and `design/brand-book/index.html`. | **CSS custom properties ONLY** (`var(--accent)`, `var(--link)`, `var(--text)`, `var(--border-strong)`, `var(--surface)`), reacting instantaneously to manual `Light / Dark` toggles regardless of OS `prefers-color-scheme`. |
| **Standalone SVG Micro-Marks (`samilab-mark-16.svg`, `samilab-mark-32.svg`, `samilab-favicon.svg`)** | Browser tab favicons (`<link rel="icon" type="image/svg+xml">`), compact app bars, and external documentation links. | Integer/half-pixel crisp geometry with embedded `@media (prefers-color-scheme: dark)` `<style>` switching verified Light and Dark hex tokens (zero pure white (`100% L`)). |

### 5.2 Minimum Sizes, Clearspace & Lockup Specifications

1. **Minimum Sizes:**
   - **Favicon / Micro-Mark (`samilab-mark-16.svg`):** **`16×16 px`** (`stroke-width: 1.75–2`, simplified `S` + 2 rungs + 2 terminal nodes — never shrink the full 5-node emblem down to `16px`).
   - **Compact Header / Mobile Emblem (`samilab-mark-32.svg`):** **`24×24 px`** minimum (`32×32 px` canonical desktop masthead).
   - **Horizontal Wordmark Lockup (`emblem + samilab`):** **`140 px`** minimum total width for web UI (`>= 240 px` when accompanied by the `ME/CFS RESEARCH AI & DATA` subtitle).
2. **Clearspace Rule:** Maintain clearspace on all four sides equal to at least **`0.5×` the emblem width** (`>= 16 px` around a `32×32 px` emblem; `>= 8 px` minimum in dense `256 px` cockpit rails). Never crowd navigation links, borders, or badges inside the clearspace zone.
3. **Wordmark Typography & Split Coloring:**
   - **Light Lockup (on `#CFD8D5` or `#C2CBC8`):** `sami` in `#111817` (`--text`), `lab` in `#0A4E4B` (`--accent`), subtitle `ME/CFS RESEARCH AI & DATA` in `#344440` (`--muted`), uppercase `0.10em` tracking.
   - **Dark Lockup (on `#273136` or `#313D43`):** `sami` in `#D4E0DE` (`--text`), `lab` in `#76D4CE` (`--accent`), subtitle `ME/CFS RESEARCH AI & DATA` in `#A3B5B2` (`--muted`).
4. **Forbidden Treatments:** Never place the logo on pure white (`100% L`) or pure black (`0% L`), never add neon outer-glow halos or drop shadows, never stretch/skew aspect ratios, and never render legacy raster PNG lockups inside primary web HTML `<header>` navigation bars (`qa_design_stage1.py` parity).

---

## 6. Data Visualization Craft & Phase B Handoff

### 6.1 Deterministic SVG Data Visualization Rules (`OWID × NYT × The Pudding`)

1. **Assertion Headlines Only:** Titles must state the quantitative conclusion (*"ME/CFS cuts quality of life more than twice as deeply as stroke"*), never passive variable labels (*"EQ-5D Scores by Disease"*).
2. **Direct Labeling Over Legend Hunting:** Place category names, numeric values (`tabular-nums`), and units directly beside bars, dots, or endpoints. Keep narrow `<12%` bar labels external on `var(--surface)`.
3. **4-Level Weight Hierarchy:** Focal highlight (`--danger` or `--accent`) → concise `1px` leader annotations → muted peer comparators (`--chart-muted`) → subtle dashed `1px` `--border` scaffolding.
4. **OWID Transparency Contract:** Every quantitative chart pairs with `Chart | Raw Data Table | Citations & Provenance` tabs or an adjacent `<details class="sami-depth-3">` containing a `.table-scroll`-wrapped `<table>` and primary `DOI`/`PMID`/script citations.
5. **Dual-Mode Token Purity:** Inline SVGs in production web pages use `var(--*)` CSS tokens so `Light ↔ Dark` transitions never clip or lose contrast.

### 6.2 Multidimensional Infographic Atlas (7 Flagship Visuals)

To deliver instant, zero-doubt intuition to cold visitors alongside technical rigor for researchers, Phase A pairs **3 Nano Banana editorial concept plates** with **4 Python-verified, dual-mode data-driven multidimensional `<svg>` + high-res PNG infographics** backed by the 50-source CC0 catalog (`design/brand-book/RESEARCH-SOURCES.json`):

1. **Concept 1 (`infographic-burden-leverage.png`):** Clinical severity (`EQ-5D`), workforce collapse (`89% → 35%`), and `>3,000:1` US fiscal leverage vs. `$12M` NIH.
2. **Concept 2 (`infographic-trial-rigor-gate.png`):** Non-additive `1,034 → 69` trial attrition waterfall, `1.06%` severe-patient erasure, and live ClinicalTrials.gov v2 comparator.
3. **Concept 3 (`infographic-biological-constraints.png`):** 10-domain Atlas maturity matrix (`N = 283`) + 4 empirical biological boundary anchors.
4. **Multidimensional 4 (`infographic-three-scenarios.png` + live inline `<svg>`):** Three-Scenario Economic Reality (*Active Negative-Return < Passive Inaction << Bold Biomedical Investment*) with Python-verified breakeven bars (`$250M` parity, `$1B` moonshot `<0.7%` of post-COVID loss, `$3.2B` HIV-scale `<2.2%`) and `Gandjour 2024` (`€676M → €2.6B`).
5. **Multidimensional 5 (`infographic-negative-return-loop.png` + live inline `<svg>`):** Five-stage causal cascade showing how clinical dismissal (`6.7 yr` delay, `90.5%` psychosomatic) + direct medical waste + GET harm (`54%–74%`) trigger a **`2.27×` severity cost jump**, family spillover (`1,418` pairs), and misallocated trial capital (`30.8%` ME/CFS + #1 2026 Long COVID trial class).
6. **Multidimensional 6 (`infographic-funding-disability-quadrant.png` + live inline `<svg>`):** Four-dimensional Neglect Map (*Disability × NIH Funding Equity × Trial Pipeline × Approved Drugs*) spotlighting `Bonuck et al. 2026` (`#1` dead-last `<1%` YLD funding across `69` conditions; `5.2×` sex disparity) vs. Multiple Sclerosis (`>20` FDA-approved DMTs, `60%` employed), Stroke (`35.2×` NIH despite `<1/2` EQ-5D disutility), and Breast Cancer (`63.1×` NIH).
7. **Multidimensional 7 (`infographic-cold-reader-60s.png` + live inline `<svg>`):** The 30-Second Zero-Jargon Cold-Reader Visual Brief (*Not "Tiredness" → Worse Than Stroke → Paying More To Make It Worse → Any Investment Pays Back*).

### 6.3 Phase A vs. Phase B Contract Boundary

- **Phase A (Current — `feat/design-stage-2`):** Delivers `BRAND-BOOK.md`, `IMAGE_BRIEFS.md`, `RESEARCH-SOURCES.json` (50 verified Library-ready CC0 sources), 3 standalone dual-mode SVG micro-marks, 11 audited Nano Banana visual plates + 4 Python-verified multidimensional cold-reader SVG/PNG infographics, the static Brand Book review portal (`design/brand-book/index.html`), and `scripts/qa_design_stage2.py`.
- **Phase B (Queued After `/grill-me` Approval):** Materializes `design/tokens/samilab-tokens.css` as the single shared CSS contract across `wp-themes/` (Observatory WordPress), MediaWiki skinning (`wiki.samilab.io`), and `library/` (`library.samilab.io`), and promotes all 7 multidimensional infographics into live interactive Layer 0 / Layer 1 Observatory components backed by Python/JSON pipelines.
