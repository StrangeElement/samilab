---
name: sami-art-direction
description: >-
  Webby-caliber art direction, editorial data-storytelling, UI/UX craft, and
  ME/CFS photophobia/cognitive accessibility doctrine for samilab Observatory
  (samilab.io), Research Memory Wiki (wiki.samilab.io), and Scientific Library
  (library.samilab.io). Read this skill before creating or revising any design
  brief, HTML/CSS prototype, inline SVG data visualization, WordPress theme,
  MediaWiki skin, or Library frontend component.
---

# samilab Art Direction & Webby-Caliber Craft Doctrine

> **Purpose:** Eliminate generic "AI slop" and design drift across all samilab visual deliverables (`Observatory · Wiki · Library`). Every interface and data graphic must combine **editorial journalism craft** (*Our World in Data*, *The Pudding*, *NYT Graphics / Rest of World*, *Distill.pub*), **deterministic UI engineering contracts** (`DESIGN.md` / `getdesign.md`, `designprompts.dev`, `userinterface.wiki`, `dontmakeitugly.com`), and **clinical ME/CFS accessibility** (photophobia, anti-halation, and cognitive-fatigue ergonomics).

---

## 1. Design Contract First (Zero Ad-Hoc Styling)

Distilling the core engineering principles verified live across **`DESIGN.md` (`getdesign.md`)**, **`dontmakeitugly.com`**, **`designprompts.dev`**, and **`userinterface.wiki`**: **put the design contract in the repo before the agent starts — tokens in the contract, reasoning in prose — and treat ugly UI or token drift as a deterministic failed build check (`fonts`, `palette`, `contrast`, `gradients`, `glows`, `glass`, `card soup`, `reduced motion`, `spacing`, `baselines`).**

1. **Single-Source Token-to-Prose Contract (`DESIGN.md` / `dontmakeitugly.com`):** Follow the strict craft order verified on `dontmakeitugly.com` — **a theme, a typeface, and a radius, in that order** (*"hairlines, not shadows; nothing that isn't in the palette"*). Every design direction declares explicit CSS custom properties (`--bg`, `--surface`, `--surface-alt`, `--text`, `--focus-ring`, `--chart-*`) paired with prose rationale; documentation and stylesheets must never diverge.
2. **Topology First, Look Second (`designprompts.dev` Principle):** Separate **page layout topology** from **visual aesthetic skin** before writing CSS. When producing multi-direction explorations (Options A / B / C), each direction MUST have its own distinct **page architecture, persuasion model, typographic pairing, chromatic family, and SVG logo treatment** — never 3 color skins swapped onto an identical wireframe.
3. **Zero Build Step, Zero External Calls:** All production and prototype UIs compile to pure semantic HTML5, CSS custom properties (`var(--*)`), CSS Grid/Flexbox, inline `<svg>`, and lightweight progressive-enhancement vanilla JS. **100% self-hosted OFL `.woff2` fonts** (`design/assets/fonts/`), strictly relative asset paths, zero external font CDNs, zero trackers, zero Gravatars.
4. **Truth Over Decoration:** Every number, chart bar, ratio, and annotation must trace directly to a verified primary source (`DOI`, `PMID`, `PMCID`, `NCT` registry, live official API, or reproducible Python script against `data/solvingmecfs.org/`). Never invent placeholder KPIs or compute statistics mentally.

### 1.1 Companion Plugin Skills & Precedence (`google-gemini/demolab`)
When the `demolab` Antigravity plugin is installed on the NAS (`sami-dev`), combine its skills intentionally under strict precedence:
- **Use `gemini-frontend-design`** alongside this skill during Stage 2 prototypes, WordPress theme crafting, MediaWiki skinning, and Library UI work to maximize Gemini 4 layout, typographic, and visual polish.
- **Use `research-visuals`** (paired with `deep-research`) for subtractive HTML/SVG charts and editorial scientific illustrations (`impact-media`, dossiers) — keeping quantitative charts 100% data-driven SVG/HTML (never generative raster images for data plots or code-driven videos).
- **Precedence Rule:** `sami-art-direction` ALWAYS overrides generic `demolab` defaults on ME/CFS luminance bounds (`74–82%` / `<=85%` Light, `16–25%` Dark, strictly zero `#FFFFFF`), WCAG AAA prose / AA UI, zero build step (`npm`/Tailwind forbidden), and zero external font/asset CDNs.
- **Do NOT use `nano-banana-parallax` on `samilab`:** heavy scroll-driven 2.5D parallax and Node.js/sharp pipelines violate ME/CFS vestibular/photophobia ergonomics and our zero-build stack.

---

## 2. Narrative Composition & Fractal Information Architecture

Distilling ***Our World in Data***'s topic funnels and scale honesty, ***The Pudding***'s visual-essay co-authorship and mobile-safe scrollytelling post-mortems, ***NYT Graphics / Rest of World***'s guided narrative hierarchy and international context, and ***Distill.pub***'s left-rail provenance + inline scientific diagrams, every Observatory page operates as a **fractal zoom instrument (*"Would you like to know more? — and some more"*)**:

1. **Layer 0 (30-Second Opening Argument):** The first viewport (`1440×900` desktop) must immediately communicate the macro reality through **one unmistakable assertion headline**, **2–4 hard-verified numbers**, and **at least one genuine data visualization or interactive evidence primitive** above or crossing the fold — never a generic marketing hero with decorative buttons and empty whitespace.
2. **Visual Pacing, Guided Transitions & Mobile-Safe Interaction (*The Pudding* × *NYT* × *Rest of World*):**
   - Alternate cognitive rhythm intentionally: **Assertion + Visual Proof → Compact Structural Synthesis → Expandable Depth Portal**.
   - Avoid monotonous stacks of identical 3-column icon cards. Use purposeful asymmetry (`7/5` editorial splits, `8/4` grapher-plus-simulator splits, `240px` persistent observatory rails, or full-bleed data spotlights framed by `1px` hairlines).
   - **Scroll vs. Stack & Anti-Fatigue Mobile Pacing (Live-Verified *The Pudding* Responsive Rules, `pudding.cool/process/responsive-scrollytelling/`):** Only preserve sticky scrollytelling on mobile when transitions show genuinely meaningful temporal or spatial change; otherwise **stack standalone charts linearly** for lower cognitive and vestibular load. Explicitly **ban click-heavy steppers** (which hide content) and **swipe/tap scroll-hijacking** (which breaks native scrolling). Never lock mobile sections to brittle CSS `100vh` (browser bar jitter — use natural document flow or `dvh`/`svh`), and keep mobile visual arcs short and crisp to prevent scroll fatigue.
   - **Zero Hover-Only Evidence (*The Pudding* Touch Rule):** Remove hover-dependent chart interactions that misfire while scrolling on touch devices and replace them with **fixed direct annotations**, explicit click/tap tabs, or `<details>` drawers so mobile and fatigued readers receive 100% of the data.
   - **Global Context, Low-Bandwidth Resilience & Methodological Caveats (*Rest of World* × *OWID*):** Inspired by *Rest of World*'s live Classic WordPress (`orbis`) editorial craft — a compact single-row `54–63px` masthead anchored by a crisp `2px` accent rule inside a `1320px` max-width container, tri-font hierarchy (high-contrast editorial serif + humanist sans + tabular monospace), disciplined neutral tonal grayscale tokens (`charcoal`/`basalt`/`ash`/`pumice`) paired with one focused accent, and clear regional/beat scoping — keep payloads lightweight and framework-free for resilient global rendering. Never present single-country or non-comparable figures without scope tags (e.g., clearly distinguish US NHIS vs. Canada CCHS vs. UK Biobank, and footnote NIH RCDC non-standard categories like HIV/AIDS Footnote 8 or RECOVER Footnote 11).
   - Isolate operational/internal views (`Daily Logs`, `AI & Methods`, `Watch Radar`) and private editor steering bars so public persuasion pages remain 100% signal.
3. **Cross-Pillar Continuity & Cognitive UX Laws (*userinterface.wiki*):** Ground navigation and controls in **Fitts's Law, Hick's Law, and Miller's Law** — keep the **`Observatory · Wiki · Library`** triplet and comfort controls (`Light / Dark`, `A / A+`) quiet, consistent, and reachable within one click without wasting vertical space in double-stacked chrome or overwhelming menus with undifferentiated links.

### 2.1 Rhetorical Craft: Clinical Demolition & Opportunity-Cost (Loss-Aversion) Framing
- **Demolish Objections Without Pathos:** Observatory copy and graphics are engineered to convince skeptical researchers, funders, journalists, and policymakers in `30–60` seconds. Never plead or use advocacy clichés; let cold comparative precision (`ME/CFS` vs. Stroke, MS, Lupus, Depression) and primary `DOI`/`PMID`/API citations make institutional inaction indefensible.
- **Opportunity-Cost / Recoverable-Dividend Framing (Loss Aversion):** Present the economic dimension not merely as an abstract tragedy, but as **billions in recoverable GDP, productivity, and tax revenue already within governments' grasp that evaporate every year because of reversible policy neglect** (`$36–$51B/yr` pre-COVID / `$149–$362B/yr` post-COVID US toll vs. `$12M/yr` NIH RCDC spend = `>3,000:1` leverage; `89% → 35%` employment collapse). Make the status quo visibly the most expensive, least efficient option — and the alternative immediately actionable.
- **Complementary Multi-Topology Design:** Narrative visual essays (*Option A*), interactive telemetry instruments (*Option B*), and investigative broadsheets with dossier plates (*Option C*) serve complementary persuasion roles across the ecosystem (`/` persuasion vs. `/trials/` & Library exploration vs. Layer 1 briefings).

---

## 3. Tightened Photophobia & Anti-Halation Luminance Envelope (Hard Law)

ME/CFS frequently causes **photophobia** (glare intolerance on bright white screens) and **astigmatic halation** (bright text blooming/bleeding on near-black `#000–#151515` backgrounds). Standard web palettes fail both ends. Every samilab palette MUST sit strictly inside this tightened luminance envelope and be **verified mathematically by Python script** before shipping:

### 3.1 Hard Chromatic & Luminance Bounds

| Mode & Surface Role | Mandatory HSL Lightness (`L%`) | Approximate CIELAB `L*` | Purpose & Forbidden Extremes |
|---|---:|---:|---|
| **Global Ban (All Modes)** | `100%` forbidden | `100` forbidden | **ZERO `#FFFFFF`, `#FFF`, `rgb(255,255,255)`, `hsl(0,0%,100%)`, or CSS/SVG `white` anywhere.** |
| **Light Mode — Canvas (`--bg`)** | **`74.0% – 82.0%`** | `~77 – 83` | Soft stone, warm limestone, or muted sage-slate. Eliminates screen glare immediately. |
| **Light Mode — Elevated (`--surface`)** | **`<= 85.0%`** (typically `80% – 85%`) | `~83 – 86` | Subtle lift for charts and reading plates. **FORBIDDEN: near-white `#F0–#F8` cards (no `#F4F6F9`, no `#F5F2E9`).** |
| **Light Mode — Recessed (`--surface-alt`)** | **`70.0% – 77.5%`** | `~73 – 79` | Quiet contrast for tables, rails, and secondary strips without heavy borders. |
| **Dark Mode — Canvas (`--bg`)** | **`16.0% – 22.0%`** | `~17 – 23` | Lifted slate, warm graphite, or deep spruce. **FORBIDDEN: pure black `#000000` or near-black `< 16%` backgrounds.** |
| **Dark Mode — Recessed (`--surface-alt`)** | **`16.0% – 20.0%`** | `~16 – 20` | Recessed rails and briefing strips MUST also stay **`>= 16.0%`** HSL `L` — never drop sidebars or callout plates into near-black halation territory. |
| **Dark Mode — Elevated (`--surface`)** | **`20.5% – 25.0%`** | `~22 – 28` | Gentle architectural separation for chart frames and dossiers. |
| **Dark Mode — Primary Ink (`--text`)** | **`82.0% – 88.0%`** | `~85 – 89` | Soft chalk/stone ink (verified: `#D4DEE9` `87.3%`, `#DFDCD3` `85.1%`, `#D6E0DC` `85.9%`) — prevents halation bloom while preserving AAA legibility. |

### 3.2 Mandatory Python-Verified WCAG Contrast Thresholds (Across ALL 3 Surfaces)
Every foreground token must be tested against `--bg`, `--surface`, AND `--surface-alt`:
- **Primary Body Prose (`--text`):** **`>= 7.0:1` (WCAG AAA)** in BOTH Light and Dark modes.
- **Secondary Prose, Muted Labels, Links, Accents, Warnings, Dangers (`--text-secondary`, `--muted`, `--link`, `--accent`, `--accent-alt`, `--warn`, `--danger`):** **`>= 4.5:1` (WCAG AA)** in BOTH modes.
- **Badge Pairs & Primary Buttons:** **`>= 4.5:1`** (target `>= 6.0:1`).
- **Non-Text UI (`--border-strong`, `--focus-ring`) & Primary SVG Data Series (`--chart-1..3`, `--chart-muted`):** **`>= 3.0:1`** against chart/card surfaces.
- **Anti-Flash Persistence:** Every page runs a synchronous inline `<head>` script resolving `theme` and `scale` (`A` / `A+`) before stylesheets render — zero white flash on load or reload.

### 3.3 Dark Reader & Browser-Extension Resilience (Never Force Users to Disable Dark Reader)
Many photophobic / ME/CFS visitors keep browser extensions such as **Dark Reader** permanently enabled. Sites like `distill.pub` break under Dark Reader mainly because of opaque white-background raster diagrams, `mix-blend-mode: multiply` hacks, hardcoded SVG hex colors, or dark-ink transparent PNGs that vanish when the extension darkens the canvas. All production `samilab` surfaces (`Observatory`, `Wiki`, `Library`) MUST follow 3 deterministic rules:
1. **Graceful Handshake (`data-darkreader-scheme` -> Native Dark + `<meta name="darkreader-lock">`):** Observe `html[data-darkreader-scheme="dark"]` (unless the user explicitly chose Light mode on `samilab`); when detected — or whenever the page renders its native Dark theme (`data-theme="dark"`) — activate our calibrated anti-halation Dark palette (`#273136` / `#D4E0DE` + Dark logo) and dynamically inject `<meta name="darkreader-lock">` so Dark Reader stands down instead of double-inverting colors or turning photos/diagrams into negatives. Never emit `<meta name="darkreader-lock">` unconditionally while forcing a Dark-Reader user onto Light mode.
2. **Token-Driven Inline Graphics Only:** Keep all production charts, diagrams, and UI icons as inline `<svg>` / `<canvas>` driven strictly by CSS custom properties (`var(--text)`, `var(--surface)`, `var(--chart-*)`) or `currentColor` — zero opaque white-background raster charts and zero `mix-blend-mode: multiply`.
3. **Dual-Asset Swap for Raster Marks & Photos:** Pair any dark-ink transparent PNG (e.g., Light logo emblem) with its luminous Dark counterpart swapped via `[data-theme="dark"]`, and never rely on CSS `filter: invert()` to fake dark-mode photography or scientific plates.

---

## 4. Data Visualization & Editorial SVG Craft (*OWID × NYT × The Pudding*)

Charts on `samilab.io` are not decorative dashboard widgets — they are **standalone journalistic and scientific arguments**. Every inline `<svg>` must satisfy all 8 craft rules:

1. **Assertion Headlines, Never Variable Labels:**
   - *Forbidden:* `"EQ-5D-3L Scores by Condition (2015)"`
   - *Required:* `"ME/CFS cuts quality of life more than twice as deeply as stroke"` (with concise subtitle specifying units, sample size `n`, and source `PMID`/`DOI`).
2. **Direct Labeling Over Legend Hunting (*NYT Graphics* Rule):** Place category names, numeric values, and contextual units (`$`, `%`, `M`, `×`) directly beside bars, dots, or lines (*"conversational first, precise later"* — eliminating eye ping-pong between shapes and distant legends or axis titles). Only use a minimal compact inline key when encoding 3+ stacked series (e.g., 5-grade Atlas maturity).
3. **4-Level Visual Weight Hierarchy (*NYT Graphics*):**
   - *Level 1 (Focal Highlight):* ME/CFS or the primary anomaly rendered in the direction's high-contrast focal ink (`--chart-1` / `--danger` / `--accent`) with bold tabular value label.
   - *Level 2 (Direct Annotations):* Concise 1-line callouts explaining turning points or disparities (`"Only 8 Phase 2 & 2 Phase 3 recruiting"`, `"-24.85% unreported"`), anchored cleanly with hairline `1px` leader lines — zero overlapping text.
   - *Level 3 (Comparators):* Peer diseases or baseline steps rendered in calm muted structural tone (`--chart-muted`) so ME/CFS pops instantly without rainbow clutter.
   - *Level 4 (Scaffolding):* Axes and gridlines recede to `1px` dashed/subtle `--border` rules; strip redundant tick marks and box frames when direct value labels carry the precision.
4. **Legible SVG Typography & External Value Safety:** Minimum `13–14px` effective font size inside the SVG `viewBox` (scales cleanly to `390px` mobile without micro-text). Never trap value labels inside narrow `<12%` bars (such as `69 / 1,034` or `1.06%`) — always anchor right-aligned labels outside the bar on `var(--surface)` with `tabular-nums`.
5. **Dual-Mode Token Purity:** Every SVG `fill` and `stroke` consumes CSS custom properties (`var(--surface)`, `var(--text)`, `var(--chart-1)`, etc.) so switching `Light ↔ Dark` transforms every graphic seamlessly with zero contrast collapse and zero `#FFFFFF`.
6. **Colorblind-Safe Encoding:** Never rely on red-vs-green alone; pair hue differences with luminance contrast, direct text labels, markers, or pattern/stroke variation.
7. **OWID Transparency Contract (`Chart | Raw Data Table | Sources`):** Every major visualization provides either interactive tabs (`Chart | Table | Citations`) or an immediately adjacent `<details class="sami-depth-3">` containing a semantic `.table-scroll` HTML `<table>` of the exact underlying values, explicit caveats, and primary `DOI`/`PMID`/script provenance.
8. **Standalone Shareability & Accessibility:** Include semantic `role="img"`, `<title>`, `<desc>`, `aria-labelledby`, and crisp source credit in the chart footer so any screenshot stands alone as a verifiable briefing plate.
9. **Client-Side Rendering Escalation & Performance Discipline (Marginal-Return Curve):**
   - **Standard UI (menus, forms, filters, dossiers):** strictly native HTML5/CSS + lightweight vanilla JS (`TypedArray`/bitmasks + paginated/virtualized DOM for large Library tables) — never use WASM/Canvas UI frameworks that hurt accessibility, typography, SEO, or initial load time.
   - **Charts & Visualizations by Element Count:** use **inline `<svg>`** for editorial charts (`< 500` marks); escalate to **HTML5 `<canvas>` 2D** (optionally paired with SVG axes) for dense scatter/timeline explorers (`500–15,000` points); reserve **WebGL2/WebGPU** (+ an optional tiny headless compute **WASM** kernel with progressive JS/HTML fallback) strictly for massive interactive Library graphs (`10,000+` nodes/edges).

---

## 5. Editorial Typography, Spatial Rhythm & Micro-Craft (*userinterface.wiki × Stripe Press × Distill*)

### 5.1 Typographic Discipline (Using Verified Local OFL Fonts Only)
Available verified local `.woff2` families and exact bundled weights (`design/assets/fonts/FONTS_MANIFEST.json`):
- **`Source Serif 4`** (`400`, `400 italic`, `600`, `700` — no `500`) · **`Newsreader`** (`400`, `400 italic`, `500`, `600` — no `700`)
- **`Inter`** (`400`, `500`, `600`, `700` normal — no italic) · **`IBM Plex Sans`** (`400`, `500`, `600`, `700` normal — no italic) · **`Atkinson Hyperlegible`** (`400`, `700` normal **only** — no `500`/`600`, no italic)
- **`IBM Plex Mono`** (`400`, `500`, `600` normal — no `700`, no italic) · **`JetBrains Mono`** (`400`, `500` normal — no `600`/`700`, no italic)
- **Zero Faux-Weights / Typographic Polish (`userinterface.wiki` live rules):** Set `font-synthesis: none;` globally and `font-display: swap;` on `@font-face` rules so missing weights/italics never render as blurry browser-synthesized faux bold/oblique; apply `text-wrap: balance;` on display headings, `text-wrap: pretty;` on body prose, and `text-underline-offset: 0.18em;` so link underlines sit cleanly below descenders.

- **Strict Modular Scale:** Restrict each direction to a clean 6-step scale (`xs 12px` · `sm 14px` · `base 16px` · `lg 20px` · `xl 28–32px` · `display clamp(2.1rem, 3.8vw, 3.35rem)`). Eliminate arbitrary intermediate sizes (`13.5px`, `17px`, `23px`).
- **Leading & Tracking Polarity:**
  - Display headlines: tight leading (`1.06–1.16`) and subtle negative tracking (`-0.02em` to `-0.03em`) for editorial authority.
  - Body prose: generous leading (`1.58–1.68`) and capped measure (**`60–72ch`** max) to protect fatigued eyes from line-skipping.
  - Uppercase micro-kickers & monospace tags: `11.5–12.5px`, explicit positive tracking (`0.06em–0.10em`).
- **Numeric Precision:** Enforce `font-variant-numeric: tabular-nums` on every KPI, table cell, attrition funnel, percentage, and chart axis.
- **Comfort Scaling (`A / A+`):** Toggling `data-scale="large"` increases base typography by ~`+15%` cleanly without breaking grid columns or causing horizontal overflow at `390px`.

### 5.2 Spacing, Hairline Architecture & Optical Micro-Details
- **4px / 8px Spacing Grid:** Every padding, margin, and gap snaps strictly to multiples of `4px` (`4, 8, 12, 16, 24, 32, 48, 64, 80px`). Random values like `13px`, `19px`, or `27px` are craft smells.
- **`1px` Hairlines & Unified Concentric Radius Discipline:** Derive structural depth from `1px solid var(--border)` rules, crisp surface-luminance steps (`--bg` vs. `--surface` vs. `--surface-alt`), and **one unified architectural radius token per direction** (`0–2px` Swiss, `4px` Atlas, `2–4px` Broadsheet — respecting concentric nesting `inner-radius = max(0, outer-radius - padding)` per `userinterface.wiki`, never mixing sharp rectangles with oversized pill bloat), with **zero heavy blurred drop-shadows (`box-shadow`) and zero frosted glassmorphism**.
- **Optical Alignment, Invisible Micro-Motion & Complete State Coverage (*userinterface.wiki* × *dontmakeitugly.com*):**
  - Align display text left edges optically with body grids; ensure icons and inline badges sit optically centered on the text cap-height baseline.
  - Follow `userinterface.wiki` timing discipline strictly: animate **GPU-composited properties only (`transform`, `opacity`)** — never layout-triggering properties (`width`, `height`, `top`, `left`, `margin`, `box-shadow`) — with **`120–180ms`** (`ease-out`) for hover/press feedback, **`180–260ms`** for small state changes (always **`< 300ms`**), **`0ms` (no animation)** for keyboard navigation, high-frequency toggles, and context-menu/popover entrances — and collapse all transitions cleanly to `0ms` under `@media (prefers-reduced-motion: reduce)` (strictly banning autoplay motion or parallax gimmicks that trigger vestibular/ME/CFS symptoms).
  - Every interactive control (`button`, `a`, `summary`, tab, filter pill) must have an unambiguous `:hover` surface shift, a visible `2px` `outline: 2px solid var(--focus-ring); outline-offset: 2px` keyboard focus state, and `min-height: 36–40px` comfortable touch targets on mobile.
  - Design non-happy paths explicitly (empty states, `<noscript>` fallbacks, collapsed `<details>` tables, and missing-data notes) so interfaces never look abandoned when JS or optional JSON handoffs are unavailable.

---

## 6. Liberated Adaptive SVG Brand Mark Rules

The samilab brand identity fuses three enduring conceptual elements: the letter **`S`**, a **DNA double helix**, and an **AI data graph (nodes + edges)**.

- **Concept Fixed, Form Liberated:** Never force a rigid raster PNG logo whose fixed colors or aspect ratio fight the page architecture. Render the brand mark as an inline `<svg>` tailored to the visual language of its design system (e.g., monoline editorial crest, orthogonal Swiss lattice mark, or tapered botanical-clinical seal).
- **Token-Driven Coloring Only:** Every `<path>`, `<line>`, and `<circle>` in the SVG logo MUST use CSS custom properties (`var(--text)`, `var(--accent)`, `var(--link)`, `var(--surface)`) — zero hardcoded hex codes, zero `#FFFFFF`.
- **Dual-Scale Fidelity:** Provide clean legibility both as a full header lockup (`36–44px` emblem + direction-native wordmark) and as a simplified `24–32px` footer/favicon emblem without visual muddiness.

---

## 7. Anti-AI-Slop Prohibition Checklist (Automatic Rejection Triggers)

Reject and rebuild any prototype or component that exhibits even ONE of these failures:

| Forbidden Anti-Pattern | Detection Signal | Required Fix |
|---|---|---|
| **Pure White or Near-White Glare** | Any `#FFFFFF` / `#FFF` / `white` OR Light `--surface` above `85%` HSL L (`#F0–#FE`) | Pull surfaces into `74–82%` (`--bg`) and `<= 85%` (`--surface`) HSL L; re-verify WCAG via Python. |
| **Pure Black Halation Void** | Any Dark surface (`--bg` OR `--surface-alt`) below `16.0%` HSL L OR glaring Dark `--text` above `88.0%` HSL L (`#DAE2EC`, `#F8FAFC`) | Keep Dark `--surface-alt >= 16.0%`, `--bg` in `16–22%`, `--surface` in `20.5–25%`, and `--text` strictly in `82–88%` HSL L. |
| **3 Skins on 1 Wireframe** | Options A, B, C share identical DOM section sequence, header layout, and hero layout | Give each option a genuinely different layout topology, nav geometry, hero argument, and chart staging. |
| **SaaS / AI Hype Clichés** | Purple/indigo gradients, neon glows, floating 3D blobs, glassmorphism, emoji icon badges, generic "3-column feature cards" | Use flat editorial ink, `1px` architectural hairlines, genuine data SVGs, and restrained monospace provenance. |
| **Vanity KPI Soup** | Big uncontextualized numbers with fake trend arrows or additive "composite quality scores" | Anchor every KPI to a verified comparator, non-additive gate ratio (`69 / 1,034`), and clickable primary `DOI`/`PMID`. |
| **Chart Crime** | Variable-name titles, rainbow 8-color legends, overlapping SVG text, numbers trapped inside `<10%` bars, missing raw data table | Assertion title, direct labels, muted comparators + 1 focal highlight, external labels, `<details>` raw table + provenance. |
| **Cognitive Overload / Wall of Text** | Prose lines `> 75ch`, dense unchunked paragraphs, internal cron logs leaking onto `/` | Enforce `60–72ch` prose, 3-depth progressive disclosure, isolate `Daily Logs` / `AI & Methods` to 1-click views. |
| **Mobile Breakage** | Any `scrollWidth > innerWidth` at `390px` (especially at `A+`), squished tables, clipped SVG text | Wrap all tables in `.table-scroll` (`min-width: 520px` inside scroll container), wrap flex navs, test `390×844` + `A+` in Chrome. |

---

## 8. Mandatory Pre-Ship Verification Loop (Python + Chrome Visual QA)

No visual milestone is complete until it survives **three independent verification gates**:

1. **Deterministic Python Gate (`scripts/qa_design_stage1.py` or successor):**
   - `0` pure white tokens across all `.html`, `.css`, `.svg`, `.js`.
   - `100%` of Light & Dark surfaces and ink inside the tightened luminance envelope (`74.0–82.0%` Light `--bg`, `<= 85.0%` Light `--surface`, `70.0–77.5%` Light `--surface-alt`, `16.0–22.0%` Dark `--bg`, `20.5–25.0%` Dark `--surface`, `16.0–20.0%` Dark `--surface-alt`, `82.0–88.0%` Dark `--text`).
   - `100%` WCAG pass: `--text >= 7.0:1` (AAA), all AA tokens & pairs `>= 4.5:1`, UI borders/focus/charts `>= 3.0:1`.
   - `0` external URLs, `100%` valid local `wOF2` fonts, `0` Phase-1-excluded forum-domain strings, `0` copyrighted abstracts.
   - Structural divergence assertion across Options A, B, and C (distinct layout primitives, distinct font pairings, distinct inline SVG logos).
2. **Ruthless Chrome Multi-Pass Visual QA (`/browser` or Headless CLI/CDP Fallback):**
   - Render and inspect real screenshots at **`1440×900` (Desktop)** and **`390×844` (Mobile)** across **Light**, **Dark**, and **`A+` Large Scale** for every direction + comparator shell.
   - Prefer Antigravity `/browser` (Chrome remote debugging) when available; if `DevToolsActivePort` is unavailable on a headless NAS, fall back to local headless Chrome CLI/CDP (`google-chrome --headless` / `chromium --headless` / local Playwright Chromium if installed) to capture and inspect the actual PNG screenshots. If Chrome/Chromium is absent on the host, local headless Firefox (`/usr/bin/firefox --headless --window-size=... --screenshot=...`, verified present as `Firefox 161.0` on this NAS, using an ephemeral cleaned-up workspace profile) can render static layout screenshots while explicitly noting any unverified Chromium/console checks unless automated via WebDriver/BiDi. If no real screenshots can be rendered and inspected, explicitly flag visual QA as **blocked pending browser availability** — never claim visual QA passed without inspecting real rendered images.
   - Verify **zero** console errors, **zero** failed network requests, **zero** `scrollWidth > innerWidth` overflows, crisp inline SVG label alignment (zero collisions/clipping), working interactive controls (theme/scale iframe sync, OWID tabs, evidence-gate simulator, `<details>` drawers, 6 editor actions), and genuine Webby-caliber visual polish. Fix every flaw and re-shoot Pass 2 before declaring victory.
3. **"Hostile Skeptic" 30-Second Rhetorical Audit:**
   - Review every rendered Observatory page as a skeptical NIH director, Treasury analyst, or science editor scanning only the first viewport and chart assertion headlines for 30 seconds. Confirm zero passive chart labels, unmistakable opportunity-cost / recoverable-dividend framing alongside clinical severity, and zero surviving skeptical objections before sign-off.
