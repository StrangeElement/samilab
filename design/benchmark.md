# Art-Direction Benchmark, Anti-AI-Slop Manifesto & Creative Briefs — samilab (`/design/` Stage 1)

> **Status:** Stage 1 Visual Exploration Specification (`feat/design-stage-1`)  
> **Upstream Inputs:** `design/BRIEF.md` (v2), `docs/ia-blog.md`, `docs/ia-library.md`, `docs/ia-wiki.md`, `BENCHMARK_EVIDENCE.md`, `design/assets/fonts/FONTS_MANIFEST.json`  
> **Scope:** Stage 1 reference and direction briefs only. Final locked tokens (`design/tokens/samilab-tokens.css`) and 3-pillar prototypes remain deferred to Stage 2 after human `/grill-me` selection.

---

## 1. Live Art-Direction Benchmark (Measured Craft Details)

Five live production benchmarks were inspected in headless Chrome (`148.0.7778.97`, `1440x900`) to anchor samilab's typography, hierarchy, border geometry, and negative space against proven scientific and technical publishing systems rather than generic SaaS templates.

### 1.1 Quantitative Reference Matrix

| Reference | Surface & Ink | Display / Heading Typography | Body & Utility Typography | Line Height & Measure | Structural & Craft Signatures |
|---|---|---|---|---|---|
| **Works in Progress**<br>(`worksinprogress.co`) | Warm paper `#FFF7F4`; deep ink `#141414` | `"GT America Mono Light", serif`; H1 `48px`, `line-height: 62.4px` (`1.30`) | Utility nav & captions `12px` (`19.2px–24px`) | Generous `1.30` display leading; `680px` editorial cards | `1px` compartmentalized utility bar cells (`Give a gift \| Newsletter \| Retailers \| Subscribe`), zero drop shadows, bold flat accent title badges. |
| **Distill**<br>(`distill.pub`) | Slate-navy top bar; high-legibility light reading surface (`rgba(0,0,0,0.8)` / `0.67`) | H2 `26px`, weight `700`, `line-height: 31.2px` (`1.20`) | Nav `17px` (`weight: 200`); body `16px` (`24.8px` = `1.55`); abstract `14px` (`21px` = `1.50`) | Comfortable scientific reading leading (`1.55`) | 3-column asymmetric essay row: left metadata rail (date + crisp bordered `PEER-REVIEWED` micro-badge), center title/authors/abstract, right inline scientific SVG diagram, separated by `1px` horizontal hairlines. |
| **Our World in Data**<br>(`ourworldindata.org`) | Cream chart frames `#FAF8F3`; primary ink `#1D3D63`; muted `#355174` | `"Playfair Display", Georgia, serif`; H2 `32px`, weight `600`, `line-height: 40px` (`1.25`) | `Lato, sans-serif`; body `16px` (`25.6px` = `1.60`); kickers `12px` uppercase, `letter-spacing: 1.2px` (`0.1em`) | Open prose leading (`1.60`) | Top telemetry pill counters (`14,437 charts`, `126 topic pages`, `39 data explorers`, `512 articles`), cream-tinted chart containers, `1px` subtle card outlines, `tabular-nums` data figures. |
| **Stripe Press**<br>(`press.stripe.com`) | Warm ivory `#F7F7EF`; deep off-black `#0D0E0D` | `"Cardinal Fruit", Georgia, serif`; H1 `52.59px`, `line-height: 57.85px` (`1.10`), tracking `-1.58px` (`-0.03em`) | Bracketed monospace micro-labels (`[ NEW & FEATURED RELEASES ]`, `[ CART 0 ]`) | Tight editorial display (`1.10`) paired with expansive whitespace | Alternating upright and italic serif clauses inside display headlines, full-width `1px` horizontal rule below header, extreme negative-space restraint. |
| **Linear**<br>(`linear.app`) | Dark obsidian shell with `1px solid rgba(255,255,255,0.08)` panel hairlines | `"Inter Variable"`; H1 `44px`, weight `590`, `line-height: 44px` (`1.00`), tracking `-0.44px` (`-0.01em`); H2 `32px` (`590`, `40px`, `-0.16px`, `max-width: 1250px`) | Body `15–16px` (`24px` = `1.50`); nav `14px` (`weight: 510`) | Crisp technical leading (`1.50`) | Hairline `1px` structural dividers, compact monochrome metadata strips (`In Progress · High · karri`), sharp functional hierarchy, zero decorative gradients inside workspace cards. |

### 1.2 Synthesized Craft Rules for samilab

1. **Glare & Contrast Discipline (Adapted for ME/CFS Photophobia):** Notice that even *Works in Progress* (`#FFF7F4`) and *Stripe Press* (`#F7F7EF`) avoid raw `#FFFFFF` glare; samilab takes this further by strictly forbidding `#FFFFFF` everywhere (including SVGs and code blocks) and grounding Light surfaces in Soft Stone (`#EAEEF3` / `#F4F6F9`), Warm Limestone (`#EAE8E1` / `#F3F1EB`), or Warm Parchment (`#EDEAE0` / `#F5F2E9`) with verified `>= 4.5:1` text contrast and `>= 3.0:1` border/focus contrast.
2. **Micro-Border Architecture (`1px` Hairlines over Shadows):** Across all five benchmarks, hierarchy comes from `1px` solid rules, crisp spacing rhythm (`32–48px` section intervals), and subtle surface luminance shifts—never heavy blurred box-shadows or frosted glassmorphism.
3. **Tabular Numeric Integrity (`tabular-nums`):** Every study count (`320 / 7,653`), clinical trial attrition step (`1,034 -> 412 -> 168 -> 105 -> 69`), sample size (`N = 155`), p-value, and scoring matrix cell must enforce `font-variant-numeric: tabular-nums` so columns scan vertically without jitter.
4. **Metadata Hierarchy & Separation of Concerns:** *Distill* and *Stripe Press* prove that provenance (`Human-Reviewed`, `Autonomous (Code-Verified)`, `Tier A`, `DOI/PMID`, model version) belongs in quiet, compact rails or bracketed monospace headers—keeping the main reading column (`60–72ch`) uncluttered for readers with cognitive fatigue.
5. **Negative Space as Cognitive Ergonomics:** Generous vertical breathing room and strict line-measure caps (`62–66ch` prose) directly serve ME/CFS patients experiencing brain fog while preserving the authoritative density biomedical researchers expect.

---

## 2. Anti-AI-Slop Manifesto (Biomedical ME/CFS Research Edition)

Autonomous AI systems often default to recognizable visual clichés ("AI slop") that destroy scientific credibility and worsen photophobia. The following rules are mandatory across all `/design/` directions and future pillars:

| Banned Pattern ("AI Slop") | Why It Fails samilab's Mission | Mandatory Replacement |
|---|---|---|
| **Pure White Glare (`#FFFFFF`, `#FFF`, `rgb(255,255,255)`)** | Triggers photophobia and eye strain in ME/CFS readers; flattens chart and surface depth. | Tinted low-glare Pale surfaces (`#EAEEF3`, `#EAE8E1`, `#EDEAE0`) paired with tuned dark-charcoal/navy surfaces in Dark Mode. |
| **Glowing Neon / Purple SaaS Gradients** | Signals generic AI hype, crypto/SaaS marketing, and undermines clinical objectivity. | Flat, sober semantic inks (Deep Teal, Science Blue, Moss Teal, Oxblood, Amber) with `0` glow filters and `0` gradient card backgrounds. |
| **Gratuitous Rounded Cards & Pill Bloat** | Turns serious methodological reviews into consumer dashboard widgets; wastes vertical space and fragments scanning. | Crisp `0–6px` architectural corners, `1px` hairline dividers, and compact inline metadata chips reserved strictly for actionable or provenance tags. |
| **Fake KPI Vanity Counters & Additive "Scores"** | Masks fatal methodological flaws (e.g., an unblinded `N = 1,000` subjective trial inflating an aggregate score). | Non-additive conjunctive gate counts (`69 / 1,034` trials, `320 / 7,653` studies), honest null/unreported ratios (`24.85%` unreported), and explicit sample sizes (`N`). |
| **Stock Sci-Fi Imagery & Decorative B-Roll** | Adds zero epistemic value, bloats payloads, and misleads lay readers with glowing brain/DNA clichés. | Authentic brand identity (`samilab` logo + adaptive SVG emblem) and reproducible, code-generated SVG data charts backed by `<details>` raw data tables. |
| **Unattributed Claims & Mental LLM Arithmetic** | Erodes trust with S4ME-caliber readers and researchers; risks hallucinated effect sizes. | Explicit Track 1 (`Autonomous (Code-Verified)`) vs. Track 2 (`Human-Reviewed`) provenance, model tag (`claude-opus-4-6`), primary `DOI`/`PMID`/`PMCID`, and Python script provenance (`scipy`/`statsmodels`). |
| **External Trackers, CDNs & Copyrighted Abstracts** | Leaks reader privacy, breaks offline/local reliability, and violates publisher copyright. | 100% self-hosted OFL fonts, relative local assets, zero Gravatars/analytics, and original `CC BY 4.0` prose + `CC0 1.0` metadata only. |

---

## 3. Local Brand Logo & Self-Hosted Font Inventory

### 3.1 Brand Logo & Favicon System (`resources/` → `design/assets/logos/`)

Source packages in `resources/` were audited and staged into `design/assets/logos/` using transparent RGBA PNGs so Light and Dark logos render natively on any direction surface without artificial background pills:

| Asset Role | Source Origin (`resources/`) | Staged Stage 1 Path (`design/assets/logos/`) | Dimensions / Format | Integration Rule |
|---|---|---|---|---|
| **Header Logo (Light Mode)** | `samilab-logos-et-favicons-pale-edition/transparent_for_light_bg/samilab-logo-header-web-600x200.png` | `samilab-logo-light-600x200.png` (58 KB) | `600x200` RGBA PNG (`180x60` attr, `height: 44px`) | `#121824` "sami", `#0D6E6E` "lab", `#334155` subtitle; shown when `[data-theme="light"]`. |
| **Compact Logo (Light Mode)** | `samilab-logos-et-favicons-pale-edition/transparent_for_light_bg/samilab-logo-header-compact-360x120.png` | `samilab-logo-light-360x120.png` (29 KB) | `360x120` RGBA PNG | Available for compact headers / mobile slots. |
| **Header Logo (Dark Mode)** | `samilab-logos-et-favicons-v2/transparent/samilab-logo-header-web-600x200.png` | `samilab-logo-dark-600x200.png` (88 KB) | `600x200` RGBA PNG (`180x60` attr, `height: 44px`) | `#F8FAFC` "sami", `#66B9B5` "lab", `#8A99AD` subtitle, S-helix-graph mark; shown when `[data-theme="dark"]` directly on Dark surfaces (`#1A2333`, `#1E2128`, `#1E1C19` — no pill box needed). |
| **Compact Logo (Dark Mode)** | `samilab-logos-et-favicons-v2/transparent/samilab-logo-header-compact-360x120.png` | `samilab-logo-dark-360x120.png` (40 KB) | `360x120` RGBA PNG | Available for compact headers / dark mobile slots. |
| **Favicons (Light)** | `samilab-logos-et-favicons-pale-edition/transparent_for_light_bg/favicon-{32x32,16x16}.png` | `samilab-favicon-light-32.png` (2.3 KB), `samilab-favicon-light-16.png` (849 B) | `32x32`, `16x16` RGBA PNG | Default Light `<link rel="icon">` + JS-synced on theme toggle. |
| **Favicon (Dark)** | `samilab-logos-et-favicons-v2/transparent/favicon-32x32.png` | `samilab-favicon-dark-32.png` (2.4 KB) | `32x32` RGBA PNG | `media="(prefers-color-scheme: dark)"` + JS-synced when `[data-theme="dark"]`. |
| **Adaptive Inline SVG Emblem** | Engineered from `samilab` S-double-helix-graph motif | Inline `<svg class="sami-emblem" viewBox="0 0 32 32">` | `32x32` vector mark | Placed in compact sub-headers / footer colophons using **only** CSS custom properties (`var(--surface)`, `var(--accent)`, `var(--link)`, `var(--accent-alt)`), zero `#FFFFFF`. |

*(Additional high-resolution `1200x400`, `1200x630` OpenGraph, `1024x1024`, and MediaWiki `135x135`/`160x160`/`270x70` assets in `resources/` remain ready for Stage 2 3-pillar prototypes.)*

### 3.2 Self-Hosted OFL-1.1 Font Inventory (`design/assets/fonts/FONTS_MANIFEST.json`)

All seven font families are verified `v5.1.1` / `OFL-1.1` local `.woff2` files (`wOF2` binary headers verified) requiring zero external Google Fonts CDN calls:

| Family | Local Directory (`design/assets/fonts/`) | Loaded Weights & Styles | File Count / Total Bytes | Assigned Direction Role |
|---|---|---|---|---|
| **Inter** | `inter/` | `400`, `500`, `600`, `700` normal | 4 files / 96,716 B | Option A body & UI; Comparator shell UI |
| **Source Serif 4** | `source-serif-4/` | `400`, `600`, `700` normal; `400` italic | 4 files / 83,440 B | Option A display headings & essay titles |
| **IBM Plex Sans** | `ibm-plex-sans/` | `400`, `500`, `600`, `700` normal | 4 files / 79,016 B | Option B headings, body & UI |
| **IBM Plex Mono** | `ibm-plex-mono/` | `400`, `500`, `600` normal | 3 files / 45,504 B | Option B telemetry indices, kickers & tables |
| **Newsreader** | `newsreader/` | `400`, `500`, `600` normal; `400` italic | 4 files / 94,528 B | Option C broadsheet headlines (upright + italic contrast) |
| **Atkinson Hyperlegible** | `atkinson-hyperlegible/` | `400`, `700` normal | 2 files / 34,800 B | Option C body copy (low-vision / fatigue legibility) |
| **JetBrains Mono** | `jetbrains-mono/` | `400`, `500` normal | 2 files / 43,000 B | Option A & Option C DOIs, bracketed `[01]` indices, tabular cells |

---

## 4. Three Creative Briefs (Stage 1 Exploration)

All three options render the exact same realistic ME/CFS 3-Depth Study Review specimen (`Keller B et al., J Transl Med 2024`, `N = 155`, `PMID: 38965566`), Track 1 `Daily Radar` card, Library non-additive attrition cascade (`1,034 -> 69`), Wiki `Hard Constraint` callout, and Private Editor Steering Bar—allowing Richard to judge pure visual, typographic, and structural merit without content bias.

### 4.1 Option A — *Editorial Scientific Press*
- **Craft Lineage:** `distill.pub` + `press.stripe.com` + `ourworldindata.org`
- **Design Thesis:** Calm, serene biomedical journal authority rooted in samilab's reference Pale Edition palette. Maximizes reading ease for patients with severe brain fog and photophobia while maintaining authoritative academic pacing.
- **Typography:**
  - Display / Essay Titles: `'Source Serif 4', Georgia, serif` (`H1 clamp(2rem, 3.2vw, 2.75rem)`, `line-height: 1.15`, `letter-spacing: -0.02em`, weight `600`).
  - Body & Controls: `'Inter', system-ui, sans-serif` (`16px` normal / `18.5px` `A+`, `line-height: 1.65`, measure `66ch`).
  - Code / DOIs / Numeric Tables: `'JetBrains Mono', monospace` (`12.5px`, `tabular-nums`).
- **Color Palette (Zero `#FFFFFF`, Verified WCAG AA+):**
  - **Light:** Soft Stone `--bg: #EAEEF3`, Warm Paper `--surface: #F4F6F9`, `--surface-alt: #E1E7EF`, Deep Lab Navy `--text: #121824`, Slate Ink `--text-secondary: #334155`, Deep Teal `--accent: #0D6E6E`, Science Blue `--link: #1158A6`, Data Emerald `--accent-alt: #0B6041`, `--border: #CBD5E1`, `--border-strong: #64748B`.
  - **Dark:** Deep Navy `--bg: #121824`, Slate Navy `--surface: #1A2333`, `--surface-alt: #222D40`, `--text: #E6ECF5`, `--accent: #5AC4BE`, `--link: #6DB3F8`, `--accent-alt: #5ECE9E`, `--border-strong: #7788A1`.
- **Layout Architecture:** Centered single-column editorial reading stream (`max-width: 1080px` shell, `66ch` centered article/review column), quiet `1px` top metadata rail, `6px` crisp corners, generous `32–48px` vertical rhythm, zero drop shadows.
- **Strengths & Tradeoffs:** Lowest visual friction for exhausted readers and cleanest baseline for MediaWiki/WordPress symmetry; slightly less dense than a multi-column observatory for power-user scanning.

### 4.2 Option B — *Swiss Precision Observatory*
- **Craft Lineage:** `linear.app` + `worksinprogress.co`
- **Design Thesis:** High-clarity research instrument built on warm neutral limestone (`#EAE8E1`) and a strict 12-column Swiss hairline grid. Treats every study review as an auditable laboratory dossier surrounded by live corpus telemetry.
- **Typography:**
  - Display, Body & UI: `'IBM Plex Sans', system-ui, sans-serif` (`H1 clamp(1.75rem, 2.8vw, 2.35rem)`, `line-height: 1.12`, `letter-spacing: -0.02em`, weight `600`; body `15.5px` normal / `18px` `A+`, `line-height: 1.58`, measure `64ch`).
  - Telemetry / Indices / Section Kickers: `'IBM Plex Mono', monospace` (`12px` uppercase tracked `0.06em`, `tabular-nums`).
- **Color Palette (Zero `#FFFFFF`, Verified WCAG AA+):**
  - **Light:** Warm Limestone `--bg: #EAE8E1`, `--surface: #F3F1EB`, `--surface-alt: #E0DDD4`, Obsidian Ink `--text: #16181D`, `--link: #144F8C`, Observatory Teal `--accent: #105E5B`, Signal Green `--accent-alt: #16623F`, `--border: #C4C0B5`, `--border-strong: #69665E`, high-contrast charcoal primary button (`#16181D` / `#F3F1EB`).
  - **Dark:** `--bg: #16181D`, `--surface: #1E2128`, `--surface-alt: #262A33`, `--text: #EAE8E1`, `--link: #74B4F2`, `--accent: #5ABFB7`, `--accent-alt: #68C994`, `--border-strong: #767E8F`, warm stone primary button (`#D7D4CA` / `#16181D`, `11.97:1`).
- **Layout Architecture:** Strict `1240px` 12-column hairline grid (`0–2px` architectural corners), `1px` compartmentalized KPI/utility header cells, 8-column primary study review paired with a structured 4-column **Observatory Telemetry & Corpus Rail** (`border-collapse: collapse` tables).
- **Strengths & Tradeoffs:** Exceptional alignment with `library.samilab.io`'s analytical dashboards and `Master Plan` matrices; higher information density requires disciplined responsive stacking below desktop breakpoints.

### 4.3 Option C (Wildcard) — *Archival Botanical & Clinical Broadsheet*
- **Craft Lineage:** `press.stripe.com` (expressive upright+italic serif & bracketed `[01]` indices) × `distill.pub` (persistent left metadata rail) × Hyperlegible accessibility engineering.
- **Design Thesis:** Structurally and chromatically distinct broadsheet pairing classical medical-press gravitas with the highest-legibility sans-serif engineered for low-vision and cognitively fatigued readers (`Atkinson Hyperlegible`).
- **Typography:**
  - Broadsheet Headlines: `'Newsreader', Georgia, serif` (`H1 clamp(2.1rem, 3.6vw, 3rem)`, `line-height: 1.08`, `letter-spacing: -0.025em`, pairing upright `500` with expressive italic `400` emphasis on the core physiological clause).
  - Body Copy: `'Atkinson Hyperlegible', sans-serif` (`16.5px` normal / `19px` `A+`, `line-height: 1.68`, measure `62ch`)—distinct character shapes prevent `I`/`l`/`1` and `O`/`0` confusion under brain fog.
  - Bracketed Indices / Citations / Tables: `'JetBrains Mono', monospace` (`[01] VERDICT` .. `[05] PILLARS`, `[HARD CONSTRAINT]`).
- **Color Palette (Zero `#FFFFFF`, Verified WCAG AA+):**
  - **Light:** Warm Parchment `--bg: #EDEAE0`, `--surface: #F5F2E9`, `--surface-alt: #E3DFD2`, `--text: #191815`, **Moss Teal** `--accent: #14594B` + **Clinical Oxblood** `--accent-alt: #87232B`, `--border: #C8C2B2`, `--border-strong: #6B6558`.
  - **Dark:** Obsidian Warm Charcoal `--bg: #151412`, `--surface: #1E1C19`, `--surface-alt: #272420`, `--text: #EBE6DA`, **Sage Mint** `--accent: #5EC2A6` + **Warm Amber** `--accent-alt: #E09F5A`, `--border-strong: #7A7366`.
- **Layout Architecture:** Asymmetric Split-Rail Broadsheet (`max-width: 1220px`, `2px` sharp broadsheet corners, full-width `1px` architectural rules) featuring a **sticky `270px` left margin rail** (`position: sticky; top: 5.5rem` on desktop, collapsing cleanly above content `< 900px`) housing `[01]`–`[05]` dossier anchors, verdict stamp, and provenance badge alongside the `62–68ch` broadsheet column.
- **Strengths & Tradeoffs:** Unmistakable visual identity, superior character disambiguation (`Atkinson Hyperlegible`), and persistent scannability via the sticky rail; warmer parchment tone diverges furthest from the blue-cool Pale Edition seed, making it a true creative test for `/grill-me`.

---

## 5. Stage 1 Cross-Direction Comparison Summary

| Dimension | Option A · *Editorial Press* | Option B · *Swiss Observatory* | Option C · *Clinical Broadsheet* |
|---|---|---|---|
| **Surface Mood (Light)** | Cool Soft Stone (`#EAEEF3` / `#F4F6F9`) | Warm Limestone (`#EAE8E1` / `#F3F1EB`) | Warm Parchment (`#EDEAE0` / `#F5F2E9`) |
| **Headline Voice** | `Source Serif 4` (`600`) | `IBM Plex Sans` (`600`) | `Newsreader` (`500` + italic `400`) |
| **Body Voice** | `Inter` (`16px` / `1.65`) | `IBM Plex Sans` (`15.5px` / `1.58`) | `Atkinson Hyperlegible` (`16.5px` / `1.68`) |
| **Grid Structure** | Centered 1-column (`66ch` in `1080px`) | 12-col Swiss grid (`8 + 4` in `1240px`) | Sticky `270px` left rail + `62ch` column (`1220px`) |
| **Accent Dichotomy** | Deep Teal `#0D6E6E` + Science Blue `#1158A6` | Observatory Teal `#105E5B` + Ink `#16181D` | Moss Teal `#14594B` + Oxblood `#87232B` |
| **Best Natural Fit** | Long-form Study Reviews & Brain-Fog Calm | Library Data Explorer & Master Plan Matrix | Flagship Syntheses, Theory Constraints & Broadsheets |
