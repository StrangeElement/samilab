# Stage 1 v2 Design Decisions Log — samilab Observatory (`/design/DECISIONS.md`)

> **Status:** Stage 1 v2 — **Observatory Architectural Rebuild Verified** (`feat/design-stage-1`, 2026-12-22)  
> **Scope:** Documents engineering, photophobia/anti-halation luminance, liberated SVG brand mark, primary-source economic research, Hostile Skeptic rhetorical auditing, and Google Chrome 159 Pass 1 &rarr; Pass 2 visual QA decisions governing the rebuilt `http://design.test` comparator (`Option A`, `Option B`, `Option C`). Explicitly preserves the Stage 1 scope boundary (zero `design/tokens/samilab-tokens.css` created before human `/grill-me` lock).

---

## 1. Locked Stage 1 v2 Engineering & Visual Decisions

### D-01 — Zero-Build Observatory Architecture & Deferred Shared Token File
- **Decision:** Keep Stage 1 v2 100% build-free: pure semantic HTML5, CSS custom properties (`var(--*)`), CSS Grid/Flexbox, inline `<svg>`, and lightweight vanilla `ES2020` JS (`design/assets/app.js`). Do **not** create `design/tokens/samilab-tokens.css` until Stage 2 (after Richard selects the winning visual system and complementary role fusion).
- **Rationale:** All three production pillars (`samilab.io` Classic WordPress PHP 8.3, `wiki.samilab.io` MediaWiki, `library.samilab.io` Read-Only PHP 8.3) consume static assets directly with zero Node/npm build chains (`AGENTS.md` &sect;5, `design/BRIEF.md` v3).

### D-02 — Three Radically Distinct Universes (Zero Shared Wireframes; Complementary by Role in Stage 2)
- **Decision:** Replace Stage 1 v1's three skins of a single blog template with three completely separate Observatory architectures, palettes, font pairings, and inline SVG brand marks:
  - **Option A — *The Scrolled Evidence Atlas*** (*The Pudding &times; OWID* Narrative Essay): single minimalist `64px` floating top bar, Mineral Slate Light/Dark, `Source Serif 4` + `Inter` + `JetBrains Mono`, liberated Monoline Editorial S-Helix Crest, sequential 4-chapter visual narrative with live Hero EQ-5D/SF-36 and Chapter II Dividend/Pipeline toggles, 6-row typographic Dossier index, and compact Dispatches band.
  - **Option B — *The Live Telemetry Cockpit*** (*OWID Grapher &times; Swiss Lab Instrument*): persistent `256px` left Observatory rail (collapsing to a toggleable drawer `< 960px`), Warm Limestone / Lifted Graphite Light/Dark, `IBM Plex Sans` + `IBM Plex Mono` (zero serif), 4-cell hairline macro ledger, `8+4` Bento cockpit with 4-dataset OWID Grapher (`Chart | Raw Data Table | Citations & Provenance`) beside a live interactive Non-Additive Evidence Gate Simulator and Wiki `Hard Constraints` ledger.
  - **Option C — *The Investigative Broadsheet & Dossier Deck*** (*NYT Graphics &times; Rest of World &times; Atkinson Hyperlegible*): double-rule Broadsheet Masthead with Botanical-Clinical S-Helix Seal, Sage Eucalyptus / Lifted Spruce Light/Dark, `Newsreader` (`400/400i/500/600`) + `Atkinson Hyperlegible` (strictly `400/700` normal) + `JetBrains Mono`, `7+5` front-page feature pairing the Disability/Investment Inversion SVG against `[IN 30 SECONDS · 5 MYTHS DEMOLISHED BY DATA]`, followed by `3×2` Fractal Dossier Briefing Plates each carrying a bespoke `220×56` inline mini-SVG.

### D-03 — Tightened Photophobia & Anti-Halation Luminance Envelope (Python-Verified)
- **Decision:** Eliminate v1's near-white Light cards (`#F4F6F9`/`#F5F2E9`, 94–97% L) and near-black Dark canvases (`#121824`/`#151412`, 7–11% L) across all three directions, `base.css`, and `comparator.css`:
  - **Zero Pure White Anywhere:** Zero `#FFFFFF`, `#FFF`, `rgb(255,255,255)`, `hsl(0,0%,100%)`, or CSS/SVG `white` across all `.html`, `.css`, `.svg`, and `.js`.
  - **Light Mode Bounds:** `--bg` strictly `74.0–82.0%` HSL L (`80.0%` A / `76.5%` B / `78.2%` C), `--surface <= 85.0%` (`84.7%` A / `81.4%` B / `83.3%` C), `--surface-alt` in `70.0–77.5%` (`75.9%` A / `71.4%` B / `73.9%` C).
  - **Dark Mode Bounds:** `--bg` strictly `16.0–22.0%` HSL L (`19.2%` A / `19.0%` B / `19.4%` C), `--surface` in `20.5–25.0%`, `--surface-alt` strictly `>= 16.0%` (`16.5%` A / `16.3%` B / `16.5%` C), and softly toned `--text` strictly `82.0–88.0%` (`87.3%` A / `85.1%` B / `85.9%` C).
  - **WCAG Contrast Verified by `scripts/qa_design_stage1.py`:** Primary prose `--text` **WCAG AAA (`7.60:1` to `9.83:1` min across all 3 surfaces)**; all AA semantic/link/muted/badge/button pairs **`>= 4.84:1`**; all UI borders/focus (`--border-strong`, `--focus-ring`) and SVG data series (`--chart-1..3`, `--chart-muted`) **`>= 3.81:1`**.

### D-04 — Liberated Adaptive Inline `<svg>` Brand Marks & Zero Faux-Weights
- **Decision:** Retire legacy raster PNG header wordmarks (`samilab-logo-*.png`) in favor of three direction-native inline `<svg class="sami-brand-mark">` marks retaining the core `S + DNA double helix + AI data graph` concept, colored strictly via CSS custom properties (`var(--text)`, `var(--accent)`, `var(--link)`, `var(--danger)`, `var(--surface)`). Enforce global `font-synthesis: none;`, `text-wrap: balance;` on headings, `text-wrap: pretty;` on prose, and 100% local OFL-1.1 `.woff2` fonts (`23` verified `wOF2` binaries; zero external CDNs).

### D-05 — Clinical Demolition & Opportunity-Cost Co-Pillar + Added Primary Economic Sources
- **Decision:** Elevate **both** irrefutable clinical severity (`-0.29` EQ-5D / `0.469` utility, `SF-36 PCS 26.8` vs. Depression `45.4`, `89% -> 35%` employment, DecodeME 8 loci, 2-day CPET `PMID: 38965566`, post-PEM muscle pathology `PMID: 38177128`, NICE NG206) **and** the **Recoverable Economic Dividend Slipping Away** (`$36–$51B/yr` pre-COVID / `$149–$362B/yr` post-COVID US toll vs. `$12M` FY2025 NIH RCDC = `>3,000:1`) right onto Layer 0 across all three options.
- **Additional Verified Primary Sources Added to `design/mecfs-macro-brief.md` (Verified via Europe PMC Open Access XML, 2026-12-22):**
  1. **Pheby DFH et al. / EUROMENE (2020), *Healthcare*** (`PMID: 32272608`, `PMCID: PMC7349118`, `DOI: 10.3390/healthcare8020088`) — Europe-wide annual economic burden estimated at **~&euro;40B/yr** (explicitly scoped as UK-extrapolated; indirect productivity loss is the dominant share).
  2. **Close S et al. (2020), *Frontiers in Public Health*** (`PMID: 32974259`, `PMCID: PMC7472917`, `DOI: 10.3389/fpubh.2020.00420`) — Australian annual ME/CFS cost estimated at **AUD $14.5B/yr** (`$14,499M` across ~191,544 patients; `$75,697`/person/yr), of which **70% is lost income**, 24% direct personal OOP, and 6% (`AUD $858M/yr`) direct government healthcare expenditure.
  3. **Gandjour A (2024), *PLoS ONE*** (`PMID: 39024303`, `PMCID: PMC11257356`, `DOI: 10.1371/journal.pone.0307086`) — Even a single prospective ME/CFS drug in Germany alone yields **&euro;2.6B** in societal value (~29,000 QALYs), justifying **&euro;676M** in optimal public R&amp;D investment — **56&times;** the entire annual U.S. NIH ME/CFS RCDC budget (`$12M`).

### D-06 — Comparator Iframe Isolation, Anti-Flash `<head>`, and v2 Interactive Controls
- **Decision:** Keep iframe isolation (`option-{a,b,c}.html?embed=1`), single view (`Desktop 1440px` / `Reading 960px` / `Mobile 390px`) + `Split Compare (A | B | C)`, synchronous anti-flash `<head>` persistence, and bidirectional `postMessage` + `localStorage` sync (`theme` & `scale`). Extend `design/assets/app.js` cleanly for all v2 interactions: Option A hero & Chapter II SVG toggles, Option B 4-dataset OWID Grapher + `Chart | Raw Data Table | Citations` tabs + live Evidence Gate Simulator + mobile rail drawer, Option C Dossier Deck cluster filters, and toggleable Private Editor Steering Docks with all 6 locked actions across A/B/C.

---

## 2. Mandatory "Hostile Skeptic" 30-Second Rhetorical Audit

Every rendered Option (A, B, C) was audited from the standpoint of a skeptical NIH Institute Director, Treasury Analyst, and Science Editor giving the first screen 30 seconds:

| Skeptical Objection | How Layer 0 + Chart Assertion Headlines Dismantle It Across A / B / C | Status |
|---|---|---|
| *"It's rare or marginal"* | `3.3M` US adults (`1.3%`, CDC NCHS #488), `>580k` Canadians (`1.4–1.6%` StatCan CCHS), `4.5%` post-SARS-CoV-2 (`HR 4.93`, RECOVER), `84–91%` historically undiagnosed. | **Dismantled** |
| *"It's just fatigue, deconditioning, or depression"* | `-0.29` EQ-5D disutility (`0.469` utility, `>2×` Stroke), `SF-36 PCS 26.8` vs. Depression `45.4`, DecodeME `8` neural/immune GWAS loci (zero psychiatric genetic overlap), Day-2 CPET collapse (`PMID: 38965566`), post-PEM muscle pathology (`PMID: 38177128`), NICE NG206 prohibits GET. | **Dismantled** |
| *"Patients recover on their own"* | `5%` median full recovery (`PMID: 15699087`), employment collapsing `89% → 35%` (vs. MS `93% → 60%`, `PMID: 29536371`), `~25%` housebound/bedbound, `0` approved drugs. | **Dismantled** |
| *"Science already tried and hit a wall"* | FY2025 NIH spend fell to `$12M` (`~7%` fair share), only `9` unique recruiting Ph2/3 trials (vs. `73` MS / `82` Lupus / `63` RA), `93.3%` attrition (`1,034 → 69`), `30.8%` behavioural/rehab, `24.85%` unreported, `1.06%` severe included. | **Dismantled** |
| *"Why invest heavily now?"* | **`>3,000:1`** annual recoverable economic dividend (`$36–$51B/yr` pre-COVID / `$149–$362B/yr` post-COVID US; `~€40B` EU; `AUD $14.5B` AU; `€676M` Germany 1-drug optimal R&amp;D), `R² = 0.68` Long COVID overlap, reversibility clues, and near-`$0` open AI synthesis. | **Dismantled** |
| *Passive chart titles check* | Audited every `<figure>` and OWID Grapher title across A, B, and C — **zero** passive variable titles; 100% carry unanswerable comparative assertions. | **PASS** |

---

## 3. Google Chrome 159 Headless CDP Visual QA Log (Pass 1 &rarr; Pass 2)

Executed locally via real `Google Chrome 159.0.8154.112` headless CDP across all **16 viewport &times; theme &times; scale cells** (`index.html` Desktop Light/Dark Single + Split Compare; `option-{a,b,c}.html` Desktop `1440×900` Light/Dark + Mobile `390×844` `A+` Light/Dark) plus automated SVG `<text>` bounding-box collision/clipping inspection and live DOM interaction tests:

| Ref | Pass 1 Finding (Visual + Automated CDP Audit) | Exact Fix Applied Before Pass 2 | Verified Files |
|---|---|---|---|
| **QA-V2-01..05** | In Option A (`svg-a1-s1`, `svg-a1-s2`, `svg-a2-s5`, `svg-a2-s3`, `svg-a3`), wide monospace SVG footnote strings and right-side bar labels clipped past the SVG `viewBox` right edge (`7px`–`278px`). | Relocated multi-clause RCDC/CT.gov/NICE footnotes into wrapping HTML `.atlas-figure-source` captions, widened `svg-a3` to `980×355` with symmetric twin callout boxes, and recalibrated `svg-a1-s2` x-scale (`13px/pt`) so all labels sit well inside bounds. | `design/option-a.html` |
| **QA-V2-06** | On Option A Desktop `1440×900` above the fold, Figure 1's header crossed `900px` while the actual ME/CFS `-0.29` bar began just below the fold. | Tightened hero top padding, heading max-width (`28ch`), proof-ribbon padding, and figure header spacing so the focal ME/CFS `-0.29` lollipop bar is immediately visible inside the first `900px` viewport. | `design/assets/option-a.css` |
| **QA-V2-07..09** | In Option B, `svg-b1` and `svg-b4` SVG footnotes overflowed right (`213px` / `49px`), the top opportunity-cost box text approached the right border, and left rail dossier slugs (`/funding-gap/`) wrapped mid-hyphen at `240px`. | Moved `svg-b1` & `svg-b4` footnotes into wrapping `.owid-chart-note` HTML, shortened top box summary cleanly with `24px` right margin, increased desktop rail width to `256px` with `white-space: nowrap` slug codes so all 6 dossiers sit on crisp single Swiss rows. | `design/option-b.html`, `design/assets/option-b.css` |
| **QA-V2-10..13** | In Option C, `svg-c1`, `svg-c2`, and `svg-c3` bottom callout/source lines clipped right (`31px`–`136px`), and Dossier `[05]` mini-SVG labels (`228 Datasets` / `Watchdog`) touched vertically by `2px`. | Moved multi-clause sources into `.sheet-plate-source` HTML below SVGs, shortened in-box callouts cleanly inside `viewBox`, and separated Dossier `[05]` coordinates (`y=17` vs `y=36`) for zero overlap. | `design/option-c.html`, `design/assets/option-c.css` |
| **QA-V2-14** | Pass 1 visual inspection revealed 8 literal markdown backtick characters rendered in HTML figure subtitles/citations across A, B, and C. | Replaced every stray backtick with clean semantic `<code>` tags or plain prose typography across all three directions. | `design/option-{a,b,c}.html` |

### Pass 2 Final Verification Scoreboard (2026-12-22)
- **`scripts/qa_design_stage1.py`:** **5/5 PASS** (0 pure white, 54 local resource refs / 0 external, 23 `wOF2` fonts verified, 100% tightened Light & Dark luminance envelope + WCAG AAA prose `7.60–9.83:1` / AA `>= 4.84:1` / UI & chart `>= 3.81:1`, 100% Observatory v2 content & structural divergence).
- **Chrome 159 Pass 2 CDP Matrix (`16/16` captures + `4/4` interactive suites):** **`TOTAL DIAGNOSTIC ISSUES: 0`** — `0px` horizontal overflow across every `1440×900` and `390×844 A+` capture, `0` console/JS errors, `0` failed or external network requests, `0` SVG text clips or collisions across both default and toggled/hidden SVGs, and verified bidirectional `index.html ↔ iframe` theme/scale sync.
- **`./scripts/check-git-security.sh`:** **PASS** (0 tracked secrets, 0 tracked raw `data/*.json`).

---

## 4. Stage 1 v2 Human `/grill-me` Decision Questions (Before Stage 2)

1. **Winning Visual System (Palette + Typography + SVG Logo):** Which aesthetic universe best protects eye comfort and conveys unmistakable authority for `samilab` — **Option A** (*Mineral Slate + Source Serif 4/Inter + Monoline Crest*), **Option B** (*Warm Limestone / Lifted Graphite + IBM Plex Sans/Mono + Orthogonal Lattice*), or **Option C** (*Sage Eucalyptus / Lifted Spruce + Newsreader/Atkinson Hyperlegible + Botanical-Clinical Seal*)?
2. **Complementary Role Fusion for Stage 2:** Once the winning aesthetic system is locked into `design/tokens/samilab-tokens.css`, confirm how to fuse our validated layouts by pillar/page role — e.g., **Option C's Front-Page Broadsheet + 5-Myth Plate & Dossier Deck** (or **Option A's Scrolled Evidence Atlas**) on `samilab.io/`, **Option B's OWID Grapher + Non-Additive Gate Simulator + Persistent Rail** on `/trials/` and `library.samilab.io`, and **Option A/C's 3-Depth Narrative** on Study Reviews & Wiki?
3. **Default First-Visit Theme & Reading Font:** Keep low-glare Pale Light (`76.5–80.0%` L) as default with `prefers-color-scheme: dark` respected, or force Lifted Dark (`19.0–19.4%` L) by default? And did **`Atkinson Hyperlegible`** (`Option C`) noticeably outperform `Inter` / `IBM Plex Sans` for brain-fog scannability?
4. **Economic Co-Pillar Emphasis:** Does the newly integrated international dividend framing (**US `$36–$51B` / `$149–$362B`**, **EU `~€40B`**, **AU `AUD $14.5B`**, **UK `£3.3B`**, **Germany `€676M` optimal public R&amp;D for 1 drug**) hit the exact tone you want for policymakers and funders without feeling overstated?
5. **Stage 2 Go-Ahead & Commit Gate:** Once you inspect `http://design.test` locally, authorize committing Stage 1 v2 on `feat/design-stage-1` and opening Stage 2 (`design/tokens/samilab-tokens.css` + 3-pillar static prototypes for Observatory, Library, and Wiki).
