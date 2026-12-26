# samilab Nano Banana Visual Generation Briefs (`design/brand-book/IMAGE_BRIEFS.md`)

> **Stage:** Stage 2 — Phase A (`feat/design-stage-2`)  
> **Scope:** Authoritative generation briefs for all **11 PNG visual plates** under `design/brand-book/assets/` (`Batch 1`: Logos & Master Board; `Batch 2`: 3 Editorial Infographic Concepts; `Batch 3`: 5 High-Fidelity Pillar Mockups).  
> **Governance:** Every brief enforces `sami-art-direction` photophobia and anti-halation bounds (**zero pure white (`100% L`) paper**, **zero pure black (`0% L`) voids**, **zero neon glow**, **zero glassmorphism/AI slop**) and strictly verified metrics from `design/mecfs-macro-brief.md`.

---

## Global Generation & PIL Audit Contract (Mandatory for M2)

1. **`generate_image` Constraints:**
   - Allowed `AspectRatio` enum values: **`16:9`** or **`3:2`** ONLY (`16:10` and `21:9` are invalid).
   - Output opaque RGB PNGs (`design/brand-book/assets/<filename>.png`).
   - Every prompt must explicitly name the flat hex ground (`#C2CBC8`, `#CFD8D5`, or `#273136`), secondary surface hexes (`#CFD8D5`, `#B6C0BC`, `#313D43`, `#232D31`), primary ink (`#111817` Light / `#D4E0DE` Dark), and `1px` hairline border hexes (`#94A19C` Light / `#485860` Dark).
2. **Mandatory PIL Pixel Luminance Gate (`SPEC.md` §6):**
   - Pure-glare pixels (`R >= 253 and G >= 253 and B >= 253`) strictly **`< 0.05%`** (target `0%`).
   - Pure-black halation pixels (`R <= 10 and G <= 10 and B <= 10`) strictly **`< 2.0%`** on Dark plates.
   - Median perceived luma `Y = (0.299*R + 0.587*G + 0.114*B) / 255.0`:
     - **Light plates (9 files):** **`62% – 86%`**.
     - **Dark plates (`logo-core-dark.png`, `mockup-observatory-dark.png`):** **`12% – 35%`**.
3. **Editorial & Typography Guardrails:**
   - Display serif: **Newsreader** (400/500/600, tight negative tracking); UI & body sans: **Atkinson Hyperlegible** (400/700, crisp tabular numerals); Provenance tags & codes (`PMID`, `DOI`, `NCT`): **IBM Plex Mono**.
   - Assertion titles only (never passive variable labels), direct data labels on bars/nodes (zero legend hunting), `1px` hairlines, `4px` / `2px` crisp architectural corners, and **no public "60 fps" marketing text**.

---

## Batch 1 — Brand Board & HD Core Logos (3 Plates)

### Plate B1.1 — Master Brand Board (`brand-board-master.png`)

- **`target_path`:** `/var/www/samilab/design/brand-book/assets/brand-board-master.png`
- **`aspect_ratio`:** `16:9`
- **`ground_hex`:** `#C2CBC8` (canvas), `#CFD8D5` (Light cards), `#B6C0BC` (recessed headers), `#273136` / `#313D43` (Dark swatch module)
- **`reference_images`:**
  - `/var/www/samilab/resources/samilab-logos-et-favicons-pale-edition/samilab-edition-pale-preview.png`
  - `/var/www/samilab/resources/samilab-logos-et-favicons-pale-edition/pale_background/samilab-logo-hd-1200x400.png`

**Prompt:**
> Studio-grade Swiss editorial brand system specification board for "samilab", laid out on a calm flat low-glare mineral-eucalyptus matte canvas (`#C2CBC8`) with elevated cards (`#CFD8D5`), recessed strip headers (`#B6C0BC`), crisp `1px` architectural hairline borders (`#94A19C`), and sharp `4px` corners. Zero pure white (`100% L`) glare, zero drop shadows, zero gradients, zero neon glow. Top header row reads `SAMILAB — CONSOLIDATED BRAND SYSTEM (LOW-GLARE PALE EDITION)` in dark slate monospace (`#344440`). Left column (`45%` width) showcases two stacked logo lockup specimens: top Light card (`#CFD8D5`) displaying the refined `S` + DNA double helix + AI data graph emblem beside the crisp geometric wordmark `sami` (`#111817`) + `lab` (`#0A4E4B`) and uppercase tracked subtitle `ME/CFS RESEARCH AI & DATA`; bottom Dark card (`#273136` ground, `#313D43` inner frame, `#485860` hairline) displaying the exact Dark anti-halation lockup (`#D4E0DE` + `#76D4CE` emblem and wordmark, sober mineral teal, zero bloom). Top-right panel (`55%` width) presents a structured Light & Dark Swatch Grid with exact hex labels: Light (`#C2CBC8` Canvas `77.8% L`, `#CFD8D5` Surface `82.9% L`, `#B6C0BC` Alt `73.3% L`, `#111817` Ink `AAA 9.65:1`), Dark (`#273136` Canvas `18.2% L`, `#313D43` Surface `22.7% L`, `#232D31` Alt `16.5% L`, `#D4E0DE` Chalk `AAA 8.26:1`), and Semantic Accents (`#0A4E4B` Teal, `#103F75` Science Blue, `#7D1B24` Alert Crimson, `#76D4CE` Dark Teal). Bottom-right panel displays the typographic & structural rules specimen: editorial serif headline in Newsreader (`"Worst quality of life of 20 chronic diseases"`), high-legibility body line in Atkinson Hyperlegible (`tabular-nums: 3.3M · -0.29 · $12M · 69/1,034`), monospace identifier sample in IBM Plex Mono (`PMID: 38965566 · NCT02229942`), and a miniature `1px` hairline layout diagram (`4px / 8px grid · 1px rules · 0 pure white`). Crisp vector-sharp typography, spotless alignment, ultra-clean print-proof editorial aesthetic.

---

### Plate B1.2 — HD Core Horizontal Logo, Light Pale Edition (`logo-core-light.png`)

- **`target_path`:** `/var/www/samilab/design/brand-book/assets/logo-core-light.png`
- **`aspect_ratio`:** `16:9`
- **`ground_hex`:** `#CFD8D5` (flat matte Mineral-Eucalyptus reading surface)
- **`reference_images`:**
  - `/var/www/samilab/resources/samilab-logos-et-favicons-pale-edition/pale_background/samilab-logo-hd-1200x400.png`
  - `/var/www/samilab/resources/samilab-logos-et-favicons-pale-edition/pale_background/samilab-icon-1024x1024.png`

**Prompt:**
> High-resolution horizontal master brand logo lockup centered cleanly on a completely flat, uniform, borderless matte pale mineral-eucalyptus background (`#CFD8D5`). Zero gradients, zero drop shadows, zero vignette, zero pure white (`100% L`) highlights, zero UI chrome or frame boxes. On the left of the lockup sits the crisp `samilab` emblem preserving the exact reference geometry: an intertwined letter `S` formed by a DNA double helix with clean base-pair rungs transitioning smoothly into an AI network data graph of connected circular nodes and crisp edges, colored strictly in sober deep teal (`#0A4E4B`), science blue (`#103F75`), and emerald (`#0C5237`) with flat matte vector-like precision. To the right of the emblem sits the clean geometric lowercase wordmark `samilab` (`sami` in deep charcoal ink `#111817`, `lab` in deep teal `#0A4E4B`), perfectly kerned with generous clearspace, and directly beneath the wordmark in crisp uppercase wide-tracked sans-serif (`#344440`): `ME/CFS RESEARCH AI & DATA`. Generous `#CFD8D5` margin around the entire horizontal lockup (`>= 20%` padding on all sides), razor-sharp edges, museum-grade identity specimen.

---

### Plate B1.3 — HD Core Horizontal Logo, Anti-Halation Dark (`logo-core-dark.png`)

- **`target_path`:** `/var/www/samilab/design/brand-book/assets/logo-core-dark.png`
- **`aspect_ratio`:** `16:9`
- **`ground_hex`:** `#273136` (flat matte Lifted Mineral Slate)
- **`reference_images`:**
  - `/var/www/samilab/resources/samilab-logos-et-favicons-v2/dark_background/samilab-logo-hd-1200x400.png`
  - `/var/www/samilab/resources/samilab-logos-et-favicons-v2/dark_background/samilab-icon-1024x1024.png`

**Prompt:**
> High-resolution horizontal master brand logo lockup centered cleanly on a completely flat, uniform, borderless matte lifted dark slate background (`#273136`). CRITICAL ANTI-HALATION RULE: zero outer glow, zero neon bloom, zero radial halo behind the emblem, zero pure black (`0% L`) void, and zero pure white (`100% L`) text. On the left sits the crisp `samilab` emblem preserving the exact reference silhouette: an intertwined letter `S` DNA double helix with clean base-pair rungs and connected AI data graph nodes, rendered with flat, crisp, anti-halation matte strokes in muted mineral teal (`#76D4CE`), soft science blue (`#8AC2FA`), and seafoam emerald (`#7AD4AA`) — clean sharp edges with zero blur or glow. To the right sits the crisp geometric lowercase wordmark `samilab` (`sami` in soft mineral chalk `#D4E0DE`, `lab` in muted teal `#76D4CE`), and directly beneath in crisp uppercase wide-tracked sans-serif (`#A3B5B2`): `ME/CFS RESEARCH AI & DATA`. Generous `#273136` flat margin around the entire lockup, calm clinical authority, zero glare.

---

## Batch 2 — Multi-Dimensional Editorial Infographic Concepts (3 Plates)

### Plate B2.1 — Severity & Fiscal Leverage (`infographic-burden-leverage.png`)

- **`target_path`:** `/var/www/samilab/design/brand-book/assets/infographic-burden-leverage.png`
- **`aspect_ratio`:** `3:2`
- **`ground_hex`:** `#CFD8D5` (card frame on `#C2CBC8` outer canvas)
- **`reference_images`:** `none (fresh editorial graphic composition strictly using verified BRAND-BOOK.md tokens and design/mecfs-macro-brief.md numbers)`

**Prompt:**
> Editorial data-journalism infographic plate in the sober style of *NYT Graphics* and *Our World in Data*, set on a flat low-glare pale mineral-eucalyptus surface (`#CFD8D5`) inside a `1px` hairline frame (`#94A19C`) on `#C2CBC8` background. Zero pure white (`100% L`), zero 3D bars, zero gradients, zero decorative icons. Top assertion headline in Newsreader dark ink (`#111817`): `"ME/CFS disables worse than stroke and drains $36–$51B/yr — yet receives $12M from NIH"` with concise subtitle in Atkinson Hyperlegible (`#222F2C`): `"Comorbidity-adjusted quality of life (EQ-5D), matched employment collapse, and annual economic toll vs. FY2025 NIH RCDC spending."` Divided cleanly by `1px` hairlines (`#94A19C`) into three synchronized panels with direct data labels and tabular numerals (`tabular-nums`):
> - **Left Panel — Quality-of-Life Disutility (EQ-5D-3L, PMID: 26147503):** Horizontal lollipop chart with 95% CI whiskers anchored to `0.00` baseline. Focal crimson highlight (`#7D1B24`): `ME/CFS: -0.29 (0.469 mean utility — #1 worst of 20 diseases)` extending more than twice as far as muted slate comparators (`#4B5A56`): `Stroke -0.14`, `Mental illness -0.14`, `Rheumatoid arthritis -0.05`, `Cancer -0.02`, `Diabetes -0.02`. Direct annotation callout: `">2x worse than Stroke"`.
> - **Center Panel — Workforce Collapse vs. MS (PMID: 29536371):** Crisp slopegraph comparing pre-onset to post-onset employment: `ME/CFS` plunges steeply in crimson (`#7D1B24`) from `89%` to `35%` (only `13%` full-time; `~25%` housebound/bedbound), contrasted against `Multiple Sclerosis` in muted slate (`#4B5A56`) dropping from `93%` to `60%`.
> - **Right Panel — Annual Economic Toll vs. FY2025 NIH RCDC (14x Deficit, PMID: 32568148):** Proportional comparative column/bar scale showing US Pre-COVID toll `$36–$51B/yr` and Post-COVID `$149–$362B/yr` in deep science blue (`#103F75`) towering over a hairline sliver at bottom labeled `$12M/yr FY2025 NIH RCDC ($3.64/patient)` in crimson (`#7D1B24`) with callout `">3,000:1 ratio · ~7% fair DALY funding"`, accompanied by a compact international scope strip (`#B6C0BC` recessed box, `1px` border): `EU ~€40B/yr (UK-extrapolated) · UK ≥£3.3B/yr · Australia AUD $14.5B/yr · Germany €676M optimal R&D for 1 drug (PMID: 39024303)`.
> Bottom source bar in crisp monospace (`#344440`): `Sources: Falk Hvidberg 2015 (PMID: 26147503) · Kingdon 2018 (PMID: 29536371) · Jason & Mirin 2021/2022 · NIH RePORT RCDC FY2025 · Gandjour 2024 (PMID: 39024303).` Spotless alignment, legible text, zero overlapping labels.

---

### Plate B2.2 — Clinical Trial Attrition & Bias (`infographic-trial-rigor-gate.png`)

- **`target_path`:** `/var/www/samilab/design/brand-book/assets/infographic-trial-rigor-gate.png`
- **`aspect_ratio`:** `3:2`
- **`ground_hex`:** `#CFD8D5` (card frame on `#C2CBC8` outer canvas)
- **`reference_images`:** `none (fresh editorial graphic composition strictly using verified BRAND-BOOK.md tokens and design/mecfs-macro-brief.md numbers)`

**Prompt:**
> Editorial data-journalism infographic plate in the sober precision style of *Our World in Data* and *NYT Graphics*, set on a flat pale mineral-eucalyptus surface (`#CFD8D5`) inside a `1px` hairline frame (`#94A19C`) on `#C2CBC8` background. Zero pure white (`100% L`), zero drop shadows, zero glowing effects. Top assertion headline in Newsreader (`#111817`): `"93.33% of indexed clinical trials fail basic methodological rigor — leaving 69 strict trials and 9 recruiting Phase 2/3"` with subtitle in Atkinson Hyperlegible (`#222F2C`): `"Non-additive conjunctive AND attrition gate across 1,034 curated trials (1988–2026) paired with live ClinicalTrials.gov v2 registry comparators."` Organized cleanly into three analytical zones separated by `1px` hairlines (`#94A19C`):
> - **Left Zone (55% width) — Non-Additive AND Attrition Waterfall (`1,034 → 69`):** Horizontal step-down bar cascade with external right-aligned `tabular-nums` labels (never trapped inside narrow bars): `1. All Indexed Corpus: 1,034 (100%)` in muted slate `#4B5A56` → `2. Population ME/CFS or Both: 412 (39.85%)` (`-622` Long COVID-only) → `3. Blinded Design: 168 (16.25%)` (`-244` unblinded) → `4. Verified & Reported Outcome: 105 (10.15%)` (`-63` unverified/unreported) → `5. Strict Gate (N >= 30): 69 (6.67%)` (`-36` `N < 30`) highlighted in deep teal (`#0A4E4B`). Step-drop counts remain cleanly separated from corpus-wide and subgroup bias percentages.
> - **Bottom-Left Callout Strip (`#B6C0BC` recessed plate, `1px` border `#7D1B24`):** `"Corpus-wide 24.85% (257 / 1,034) unreported after completion · 30.8% (127 / 412) behavioural/rehab skew · Severe Patient Erasure: only 1.06% (11 / 1,034 trials) explicitly include severe/housebound patients vs. ~25% of ME/CFS patients housebound or bedbound (PMID: 27127189)."`
> - **Right Zone (45% width) — Live ClinicalTrials.gov v2 Pipeline Comparator:** Paired horizontal bar chart comparing `Unique Recruiting Phase 2/3 Trials` (with total interventional count in brackets): `ME/CFS: 9 unique Ph2/3 (289 total)` highlighted in crimson (`#7D1B24`) at the top with direct label `"8 Ph2 + 2 Ph3 (1 combined)"`, dwarfed below by muted comparators (`#4B5A56` / `#103F75`): `Rheumatoid Arthritis: 63 Ph2/3 (2,611 total)`, `Multiple Sclerosis: 73 Ph2/3 (2,819 total)`, `Systemic Lupus: 82 Ph2/3 (1,136 total)`.
> Bottom monospace provenance strip (`#344440`): `Sources: ClinicalTrials.gov API v2 (2026-12-18) · Curated Trial Corpus (N = 1,034, 1988–2026) · Pendergrast 2016 (PMID: 27127189).` Crisp tabular numbers, zero text overlap, ultra-clean scientific print aesthetic.

---

### Plate B2.3 — Biological Evidence & Constraints Map (`infographic-biological-constraints.png`)

- **`target_path`:** `/var/www/samilab/design/brand-book/assets/infographic-biological-constraints.png`
- **`aspect_ratio`:** `3:2`
- **`ground_hex`:** `#CFD8D5` (card frame on `#C2CBC8` outer canvas)
- **`reference_images`:** `none (fresh editorial graphic composition strictly using verified BRAND-BOOK.md tokens and design/mecfs-macro-brief.md numbers)`

**Prompt:**
> Editorial scientific synthesis diagram and evidence matrix in the sober craft style of *Distill.pub* and *NYT Graphics*, set on a flat pale mineral-eucalyptus surface (`#CFD8D5`) inside a `1px` hairline frame (`#94A19C`) on `#C2CBC8` background. Zero pure white (`100% L`), zero neon glow, zero ornamental brain/DNA clipart. Top assertion headline in Newsreader (`#111817`): `"Replicated genetics, vascular failure, and Day-2 CPET collapse bound any viable biological theory"` with subtitle in Atkinson Hyperlegible (`#222F2C`): `"10-domain Atlas evidence maturity (283 graded findings) anchored to objective genomic, cardiopulmonary, and skeletal-muscle constraints."` Divided cleanly into two balanced columns with `1px` hairline structure:
> - **Left Column (52% width) — 10-Domain Evidence Maturity Matrix (`N = 283` Graded Findings):** Compact 10-row horizontal stacked bar chart with direct row totals and inline color key (`Replicated 29` in `#0A4E4B`, `Several 67` in `#103F75`, `Early 108` in `#94A19C`, `Contested 58` in `#663E05`, `Refuted 21` in `#7D1B24`). Top highlighted row: `Vascular / Blood Flow: 7/24 Replicated (29.2%)`, followed by `Neuro / Autonomic (5/43)`, `Infection (3/27)`, `Muscle & Exertion / PEM (2/36)`, `Immune System (2/37, 6 refuted)`, `Clinical Trials (2/34, 9 refuted)`, `Multi-Omics (2/31)`, `Genetics (2/19)`, `Endocrine (2/18)`, `Gut Microbiome (2/14)`.
> - **Right Column (48% width) — Four Hard Empirical Boundary Anchors (Stacked `1px`-bordered plates in `#B6C0BC` / `#CFD8D5`):**
>   1. `DecodeME GWAS (2025):` `8 neural & immune genetic loci (15,579 cases vs. 259,909 controls) · Zero psychiatric genetic overlap` (`DOI: 10.1101/2025.08.06.25333109`).
>   2. `2-Day CPET Cardiopulmonary Failure (Keller 2024):` `Objective Day-2 VO2 & workload collapse unmatched by sedentary controls (N = 155, PMID: 38965566)`.
>   3. `Post-PEM Muscle Pathology (Appelman 2024):` `Exertion-induced skeletal muscle tissue damage, metabolic shift & amyloid deposits (PMID: 38177128)`.
>   4. `ME/CFS – Long COVID Convergence (Eckey 2025):` `R² = 0.68 treatment-response correlation across 3,925 patients (PMID: 40627388)`.
> Bottom monospace provenance strip (`#344440`): `Sources: Atlas Knowledge Graph (N = 283) · DecodeME 2025 · Keller 2024 (PMID: 38965566) · Appelman 2024 (PMID: 38177128) · Eckey 2025 (PMID: 40627388).` Sharp legible typography, exact numbers, zero visual clutter.

---

## Batch 3 — High-Fidelity Pillar UI Mockups (5 Plates)

### Plate B3.1 — Observatory `/` Layer 0, Low-Glare Light (`mockup-observatory-light.png`)

- **`target_path`:** `/var/www/samilab/design/brand-book/assets/mockup-observatory-light.png`
- **`aspect_ratio`:** `16:9`
- **`ground_hex`:** `#C2CBC8` (canvas), `#CFD8D5` (elevated focal plates), `#B6C0BC` (recessed strips)
- **`reference_images`:**
  - `/var/www/samilab/resources/samilab-logos-et-favicons-pale-edition/pale_background/samilab-logo-hd-1200x400.png`

**Prompt:**
> High-fidelity desktop web interface mockup (`1440×900` framing) for **samilab Observatory (`/`)** in **Low-Glare Mineral-Eucalyptus Light Mode**, presented cleanly edge-to-edge with zero browser-chrome clutter and zero pure white (`100% L`) pixels anywhere. Canvas `#C2CBC8`, elevated cards `#CFD8D5`, recessed fact strips `#B6C0BC`, `1px` hairlines `#94A19C`, `4px` corners, zero drop shadows.
> - **Top Single-Row Masthead (`64px` height, `1px` bottom hairline):** Left displays the crisp `samilab` S-helix emblem (`#0A4E4B` / `#103F75`) and `samilab Observatory` wordmark; center shows quiet single-row navigation `Observatory (active) · Wiki · Library`; right shows flat bordered controls `Theme: Light` and `Text: A / A+`.
> - **7 + 5 Asymmetric Broadsheet Front Page:**
>   - **Left 7 Columns:** Sober assertion headline in Newsreader (`#111817`): `"The most expensive reversible neglect in modern medicine — measured in hard data."` Compact sub-copy in Atkinson Hyperlegible (`#222F2C`) noting `89% → 35%` employment collapse and `$3.64/patient` NIH funding. Below sits a `4`-column `1px` hairline macro denominator strip (`#B6C0BC`): `3.3M` US adults (`1.3%`) | `-0.29` EQ-5D disutility (`#1` of 20) | `>3,000:1` Toll vs. `$12M` NIH | `5%` Median recovery (`0` drugs). Below that sits the focal elevated chart plate (`#CFD8D5`, `1px` border): `"ME/CFS cuts quality of life >2x stroke and crushes physical function below depression"` plotting horizontal EQ-5D (`-0.29` crimson `#7D1B24` vs. Stroke `-0.14` slate) and SF-36v2 PCS (`26.8` ME/CFS vs. `45.4` Depression).
>   - **Right 5 Columns:** Recessed `1px`-bordered briefing panel (`#CFD8D5`) titled `IN 30 SECONDS · 5 MYTHS DEMOLISHED` listing 5 tight numbered evidence rows (`3.3M US · >580k Canada`, `-0.29 EQ-5D / PCS 26.8`, `5% Recovery / 89%→35% Work`, `1,034 → 69 Strict Trials`, `>3,000:1 Dividend`).
> - **Bottom Band — `3×2` Living Dossier Doors (`#CFD8D5` cards with `1px` `#94A19C` borders):** Six crisp rectangular doors labeled in monospace + serif: `01 /reality/`, `02 /funding-gap/`, `03 /trials/`, `04 /constraints/`, `05 /master-plan/`, `06 /media/` with tiny crisp trend sparklines (`#0A4E4B` / `#7D1B24`). Clean editorial typography, zero SaaS badges, zero gradients.

---

### Plate B3.2 — Observatory `/` Layer 0, Anti-Halation Dark (`mockup-observatory-dark.png`)

- **`target_path`:** `/var/www/samilab/design/brand-book/assets/mockup-observatory-dark.png`
- **`aspect_ratio`:** `16:9`
- **`ground_hex`:** `#273136` (canvas), `#313D43` (elevated focal plates), `#232D31` (recessed strips)
- **`reference_images`:**
  - `/var/www/samilab/resources/samilab-logos-et-favicons-v2/dark_background/samilab-logo-hd-1200x400.png`

**Prompt:**
> High-fidelity desktop web interface mockup (`1440×900` framing) for **samilab Observatory (`/`)** in **Anti-Halation Lifted Dark Mode** — an exact structural and typographic mirror of the Light Observatory layout translated cleanly into lifted slate-spruce dark tokens. CRITICAL ANTI-HALATION RULE: canvas `#273136`, elevated cards `#313D43`, recessed macro strip `#232D31` (never below `16% L`), `1px` hairlines `#485860`, soft mineral chalk ink `#D4E0DE` (never pure white `100% L`), zero outer glow, zero neon bloom, zero pure black (`0% L`).
> - **Top Single-Row Masthead (`64px`, `#273136` with `#485860` bottom rule):** Left displays the crisp anti-halation `samilab` S-helix emblem (`#76D4CE` / `#8AC2FA`) and `samilab Observatory` chalk wordmark (`#D4E0DE`); center shows `Observatory (active) · Wiki · Library`; right shows `Theme: Dark` and `Text: A / A+`.
> - **7 + 5 Asymmetric Broadsheet Front Page:**
>   - **Left 7 Columns:** Headline in Newsreader (`#D4E0DE`): `"The most expensive reversible neglect in modern medicine — measured in hard data."` Supporting prose in `#BDCCC9`. Recessed 4-column macro denominator strip (`#232D31`): `3.3M` US adults | `-0.29` EQ-5D (coral `#F59C98`) | `>3,000:1` vs. `$12M` NIH (teal `#76D4CE`) | `5%` Median recovery. Below sits the elevated focal chart (`#313D43`, `1px` border `#485860`) mirroring the exact two separate-axis horizontal panels from Light Observatory (no mixed-scale single axis): left panel `EQ-5D Disutility (lower is worse)` (`ME/CFS -0.29` in matte coral `#F59C98` vs. `Stroke -0.14` in muted sage `#92A6A2`) and right panel `SF-36v2 PCS Physical Function` (`ME/CFS 26.8` in matte coral `#F59C98` vs. `Depression 45.4` in muted sage `#92A6A2`), with crisp tabular values and zero neon glow.
>   - **Right 5 Columns:** Elevated briefing box (`#313D43`) titled `IN 30 SECONDS · 5 MYTHS DEMOLISHED` with 5 hairline rows.
> - **Bottom Band — `3×2` Living Dossier Doors (`#313D43` cards, `#485860` hairlines):** `01 /reality/`, `02 /funding-gap/`, `03 /trials/`, `04 /constraints/`, `05 /master-plan/`, `06 /media/` with crisp matte teal/coral mini-charts. Calm, ultra-legible, zero eyestrain.

---

### Plate B3.3 — 3-Depth Thematic Dossier & Study Review (`mockup-dossier-3depth.png`)

- **`target_path`:** `/var/www/samilab/design/brand-book/assets/mockup-dossier-3depth.png`
- **`aspect_ratio`:** `3:2`
- **`ground_hex`:** `#C2CBC8` (canvas), `#CFD8D5` (reading sheet), `#B6C0BC` (verdict/audit drawers)
- **`reference_images`:** `none (fresh UI composition strictly using BRAND-BOOK.md tokens and design/mecfs-macro-brief.md / docs/ia-blog.md specs)`

**Prompt:**
> High-fidelity desktop reading-sheet mockup for **samilab Observatory Layer 2 — 3-Depth Study Review**, demonstrating progressive disclosure at comfortable `62ch` reading width on a flat low-glare `#C2CBC8` canvas with a `#CFD8D5` reading sheet (`1px` border `#94A19C`, `4px` corners). Zero pure white (`100% L`), zero shadows.
> - **Header Breadcrumb & Title:** `Observatory / Study Reviews / Tier A · Human-Reviewed` in monospace (`#344440`), followed by Newsreader headline (`#111817`): `"2-Day CPET confirms objective Day-2 cardiopulmonary collapse unmatched by sedentary controls"` and compact metadata line in IBM Plex Mono: `Keller et al. 2024 · PMID: 38965566 · N = 155 (CCC) · Model: claude-opus-4-6`.
> - **Layer 1 — Blunt 15-Second Verdict Card (`#B6C0BC` recessed plate with `3px` left border `#0C5237` and `1px` frame):** Concise 2-sentence verdict in Atkinson Hyperlegible (`#111817`) + 3 crisp status chips (`Tier A · High Rigor`, `N = 155`, `Objective Endpoint`).
> - **Layer 2 — Structured Analysis (`62ch`) + Inline Chart & Acronym Glosses:** Clean body prose explaining Day-2 `VO2` and workload drop with subtle dotted-underline inline acronym glosses (`post-exertional malaise (PEM)`, `2-day cardiopulmonary exercise testing (CPET)`, `EQ-5D`, `DALY`, `RCDC`, `GWAS` shown cleanly in a compact inline glossary margin note). Embedded inline chart (`#CFD8D5` inner frame) comparing Day-1 vs. Day-2 peak `VO2` & ventilatory threshold between ME/CFS (`#7D1B24` crimson drop) and sedentary controls (`#4B5A56` stable).
> - **Layer 3 — Collapsed Researcher Audit Drawer & Private Editor Governance Dock:** Below the chart, an interactive `<details>` accordion strip (`"▸ Would you like to know more? — 6-Criterion Peer-Review Grid, Python scipy check & DOI Provenance"`). At the very bottom sits a clearly separated `1px` dashed-border **Private Editor Governance Dock** (`#B6C0BC`, tagged `EDITOR-ONLY · PRIVATE`) displaying the 6 exact locked action buttons in a single crisp row: `Approve & Publish`, `Request Revision`, `Promote to Deep-Dive`, `Demote / Low Signal`, `Flag Error / Open Erratum`, `Mark Handled`.

---

### Plate B3.4 — Scientific Library Telemetry Cockpit (`mockup-library-cockpit.png`)

- **`target_path`:** `/var/www/samilab/design/brand-book/assets/mockup-library-cockpit.png`
- **`aspect_ratio`:** `16:9`
- **`ground_hex`:** `#C2CBC8` (canvas), `#CFD8D5` (instrument panels), `#B6C0BC` (persistent `256px` left rail)
- **`reference_images`:** `none (fresh UI composition strictly using BRAND-BOOK.md tokens and docs/ia-library.md specs)`

**Prompt:**
> High-fidelity desktop web interface mockup (`1440×900` framing) for **SAMI Scientific Library (`library.samilab.io`) Telemetry Cockpit**, fusing Option B's Swiss instrument density with the consolidated Mineral-Eucalyptus Pale palette (`#C2CBC8` canvas, `#CFD8D5` panels, `#B6C0BC` persistent `256px` left rail, `1px` hairlines `#465550` / `#94A19C`, `2px`/`4px` corners, zero pure white `100% L`, zero drop shadows).
> - **Persistent `256px` Left Observatory & Filter Rail (`#B6C0BC`, `1px` right rule):** Top `samilab Library` lockup, pillar links (`Observatory · Wiki · Library [active]`), and **6-Dimension Conjunctive `AND` Gate Controls** with crisp checkboxes/toggles: `1. Population & PEM`, `2. Blinded Design`, `3. Objective Endpoint`, `4. Sample N >= 30`, `5. Verified & Reported`, `6. Peer-Reviewed (No Preprints)`. Active preset pill: `Strict Evidence (Default)`. Bottom rail displays `Preset A vs. Preset B` selector and `CC0 / CC BY 4.0 Export` (`CSV` · `JSON` · `SQLite`).
> - **Main Telemetry Stage (Right Area):**
>   - **Top Hairline 4-Cell Ledger Strip (`#CFD8D5`):** `Strict Studies: 320 / 7,653 (4.18%)` | `Strict Trials: 69 / 1,034 (6.67%)` | `Cohorts (overlap_group safe): 400 (27 tagged)` | `Datasets: 228`.
>   - **Center `8+4` Split Workspace:** Left `8`-col **OWID-style Grapher Panel** (`#CFD8D5`) with crisp tabs `Chart | Raw Data Table | Citations` (`Chart` active) rendering the horizontal **Trial Attrition Waterfall (`1,034 → 412 → 168 → 105 → 69`)** with external tabular step-drop labels (`-622`, `-244 unblinded`, `-63 unverified/unreported`, `-36`) and a separate corpus-wide `24.85% (257/1,034) unreported` crimson callout (`#7D1B24`). Right `4`-col **Preset A vs. Preset B Delta Panel** (`#CFD8D5`) comparing `Strict Evidence (69)` vs. `All Indexed (1,034)` retention delta (`-93.33%`) and distribution shift (`behavioural/rehab` share dropping).
>   - **Bottom Verified Records Ledger Table:** Crisp `tabular-nums` data rows showing trial/study IDs (`NCT`, `PMID`), sample `N`, `Tier A/B/C` badge, and `overlap_group` cohort indicator tag (`400 cohorts · +528 overlap guarded`).

---

### Plate B3.5 — Research Memory Wiki Constraint Entry (`mockup-wiki-constraint.png`)

- **`target_path`:** `/var/www/samilab/design/brand-book/assets/mockup-wiki-constraint.png`
- **`aspect_ratio`:** `3:2`
- **`ground_hex`:** `#C2CBC8` (canvas), `#CFD8D5` (reading sheet), `#B6C0BC` (banner/ledger strips)
- **`reference_images`:** `none (fresh UI composition strictly using BRAND-BOOK.md tokens and docs/ia-wiki.md specs)`

**Prompt:**
> High-fidelity desktop web page mockup for **SAMI Research Memory Wiki (`wiki.samilab.io`)** displaying a formal *Theory Constraint & Closed Avenue* knowledge entry in the consolidated Mineral-Eucalyptus Pale Edition (`#C2CBC8` canvas, `#CFD8D5` content sheet, `#B6C0BC` sidebar & header strips, `1px` hairlines `#94A19C`, `4px` corners, zero pure white `100% L`, zero MediaWiki legacy clutter).
> - **Clean Read-Only Wiki Header:** Single-row `samilab Wiki` bar (`Observatory · Wiki [active] · Library`, `Light/Dark`, `A/A+`) plus subtle `Article | Talk: Deliberation (3) | History | CC BY 4.0` tab strip (zero public "Edit" or "Create Account" chrome).
> - **1. Status Banner (`#B6C0BC` strip, `3px` left border `#7D1B24`, `1px` frame):** Clear badges: `Axis 1: Theory Constraint` · `Epistemic Status: Hard Constraint` (`#D1B5B9` / `#69131B`) · `Talk: Consensus Reached` (`#AFC3C0` / `#093836`) · `Last Verified: 2026-12-18 · Sami-Claude-Opus`.
> - **2. Page Title & Agent Executive Summary (`62ch` measure):** Newsreader title (`#111817`): `"Constraint C-02: Delayed Post-Exertional Malaise (PEM, 12–72 h) & Closed Avenue: Deconditioning / GET"`. Followed by 4 crisp bullet points summarizing why delayed multisystem collapse (`12–72 h`) and NICE guideline `NG206` (`1.11.14`) falsify deconditioning and Graded Exercise Therapy (`GET`) as causal or curative models.
> - **3. `tabular-nums` Evidence Ledger Table (`#CFD8D5` with `#B6C0BC` header):** Columns `Boundary Fact` | `Primary Ref (PMID / Guideline)` | `Tier` | `Direction` | `Key Caveat`, showing 3 crisp rows:
>   - `Day-2 CPET VO2 & workload failure` | `PMID: 38965566 (N=155)` | `Tier A` | `Supports Constraint`
>   - `Post-PEM skeletal muscle pathology` | `PMID: 38177128` | `Tier A` | `Supports Constraint`
>   - `PACE trial FOI protocol reanalysis` | `PMID: 29562932 · NICE NG206` | `Tier A` | `Falsifies GET / Deconditioning`
> - **4. Strict Reopening Criteria Box (`#B6C0BC`, `1px` border `#465550`):** Explicit reopening threshold in Atkinson Hyperlegible + IBM Plex Mono: `"Closed Avenue Reopening Bar: Requires an independent, double-blind, placebo-controlled trial using CCC/ICC PEM criteria and objective primary endpoints (actigraphy / 2-day CPET) before revisiting."` Clean, clinical, hyperlegible, zero fluff.
