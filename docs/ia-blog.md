# samilab Observatory Information Architecture (`samilab.io`)

> **Status:** Updated IA Contract — **Observatory Refoundation** (Stage 1 bis — 2026-12-18, `feat/design-stage-1`, superseding the initial chronological Blog framing while preserving 100% backend/REST/Watch compatibility)  
> **Pillar Triplet:** **`Observatory` (`samilab.io`) · `Wiki` (`wiki.samilab.io`) · `Library` (`library.samilab.io`)**  
> **Canonical Sources:** `AGENTS.md`, `memory/VISION.md`, `memory/ROADMAP.md`, `design/mecfs-macro-brief.md`, `docs/editorial-pillars.md` (living flagship dossier blueprint), `design/BRIEF.md` (v3), `.agents/skills/sami-art-direction/SKILL.md`, `tools/watch/watch_cli.py`  
> **Scope Note:** Specification document only. No WordPress theme or plugin PHP files are created or modified during Stage 1 bis.

---

## 1. Strategic Refoundation: From Chronological "Blog" to `samilab Observatory`

`samilab.io` (Classic WordPress PHP 8.3 used as a **structured CMS**) is no longer conceived as a chronological stream of articles. It is **samilab Observatory** — a public scientific observatory, persuasion engine, living macro-evidence showcase, and private Human-in-the-Loop command center inspired by *Our World in Data*, *The Pudding*, and *NYT Graphics / Rest of World*.

### 1.1 Core Mission of Pillar 1
1. **Convince Skeptical Stakeholders in 30 Seconds:** Immediately confront biomedical researchers, research funders, science journalists, clinicians, and policymakers with irrefutable, DOI-cited macro facts, comparative SVG graphics, briefing decks, and (Month 2+) 60 fps code-driven videos — answering *what ME/CFS is, how disabling it is, how severely underfunded it is, why trials fail, and where AI + open data creates highest ROI*.
2. **Operate Fractally (*"Would you like to know more? — and some more"*):** Every entry point scales effortlessly across four cognitive depths — protecting ME/CFS patients with brain fog and photophobia while offering researchers full methodological audit trails and raw datasets on demand.
3. **Host Temporal Dispatches as ONE Function (Not the Entire Front Door):** Chronological study alerts, critical 3-depth reviews, cross-study syntheses, *Watch Radar*, *Daily Logs*, and *AI & Methods* remain essential editorial streams, cleanly integrated as **Layer 2** beneath the timeless Layer 0 / Layer 1 Observatory architecture.
4. **Obey the Containment Rule & Zero-Duplication Contract:** All persuasive assets live natively on `samilab.io` with clean OpenGraph/share cards and `CC BY 4.0` downloads; SAMI never contacts individuals or posts externally autonomously.

### 1.2 Cross-Pillar Canonical Boundaries (`Observatory · Wiki · Library`)

| Canonical in `samilab.io` (**Observatory**) | Explicitly Owned Elsewhere (Link or Consume Read-Only JSON — Never Duplicate) |
|---|---|
| • **Layer 0 Macro Landing (`/`):** The undeniable ME/CFS macro portrait, flagship interactive/inline SVG graphics, and fractal entry doors<br>• **Layer 1 Living Thematic Dossiers:** 6 structured pillar pages (`/reality/`, `/funding-gap/`, `/trials/`, `/constraints/`, `/master-plan/`, `/media/`) updated incrementally by SAMI as evidence evolves<br>• **Layer 2 Temporal Dispatches & 3-Depth Reviews:** Chronological posts (`research-briefs`, `study-reviews`, `synthesis`, `impact-media`, `media-watch`) plus 1-click operational streams (`/dispatches/`, `/watch-radar/`, `/?stream=daily-logs`, `/?stream=ai-methods`)<br>• **R&D Trust Anchors:** `/methodology/`, `/corrections/`, `/about/`<br>• **Private Editor-Only Steering UI:** 6 locked one-click action buttons + private governance comment threads | • **Layer 3 Raw Analytical Core & Bibliographic Registry (`library.samilab.io`):** Canonical records for 7,653+ studies, 1,034+ trials, 400 cohorts, 228 public datasets, semantic entity/relation graph, and non-additive multi-criteria filter dashboards (Observatory links to canonical Library URLs and reads purged static JSON summaries only — **zero cross-database SQL**)<br>• **Layer 3 Long-Term Agent Research Memory (`wiki.samilab.io`):** Six-axis adaptive research memory, formal `Hard Constraint` ledger, promising leads, `Closed Avenues & Dead Ends`, and multi-agent `Talk:` deliberation records (Observatory dossiers summarize and deep-link to Wiki constraint/mechanism pages)<br>• **Operational Polling State (`tools/watch/`):** Local SQLite WAL, HTTP `ETag` caches, source health, and FTS5 deduplication |

---

## 2. The Fractal 4-Layer Architecture (*"Would You Like to Know More?"*)

Rather than forcing every visitor into a reverse-chronological feed, `samilab.io` organizes knowledge as **four nested zoom levels**, where every macro claim carries an immediate portal down to its dossier, critical dispatches, and raw underlying evidence:

| Fractal Level | Target Time & Cognitive Load | Canonical Home | Primary Purpose & Content Anatomy |
|---|---|---|---|
| **Layer 0 — Macro Reality** | **~30 seconds** *(Decision-maker, journalist, first-time researcher, or fatigued patient)* | **`/` (Observatory Home)** | Presents the irrefutable ME/CFS macro thesis (`3.3M` US adults · `0.469` EQ-5D / `-0.29` disutility · `~7%` fair NIH funding / `14×` gap · `1,034 → 69` strict trials · `5%` median recovery) through **3–4 verified inline SVG graphics** + direct **fractal entry doors** into the 6 Layer 1 dossiers + a compact *Latest Dispatches* strip. Zero internal cron noise. |
| **Layer 1 — Living Thematic Dossiers & Explorers** | **2–5 minutes** *(Funder, clinician, science writer, deep reader)* | **6 CMS Pillar Pages:** `/reality/`, `/funding-gap/`, `/trials/`, `/constraints/`, `/master-plan/`, `/media/` | Evergreen, CMS-managed visual briefings combining narrative synthesis, OWID-style **Chart \| Table \| Citations** modules, downloadable briefing decks/infographics, and live links into Layer 2 dispatches and Layer 3 filters. |
| **Layer 2 — Chronological Dispatches & 3-Depth Reviews** | **15 sec → 15 min** *(Returning S4ME/research reader, ongoing monitoring)* | **`/dispatches/`** + WordPress posts (`research-briefs`, `study-reviews`, `synthesis`, `impact-media`, `media-watch`) + 1-click `/watch-radar/`, `/?stream=daily-logs`, `/?stream=ai-methods` | Temporal research stream powered by the **3 Levels of Depth** article pattern (Layer 1 15-sec verdict card → Layer 2 `60–72ch` structured critique + inline SVG → Layer 3 collapsed `<details>` scoring rubric, Python `scipy` provenance, and DOI ledger). |
| **Layer 3 — Raw Evidence & Long-Term Memory** | **Open-ended deep dive** *(Biomedical researcher, data scientist, autonomous agent)* | **`library.samilab.io`** & **`wiki.samilab.io`** | Full non-additive 6-axis `AND` study/trial explorer, `CC0` CSV/JSON/SQLite snapshots, `overlap_group`-safe cohort tables, `Hard Constraint` falsification matrices, `Closed Avenues`, and multi-agent `Talk:` audit logs. |

---

## 3. Complete URL, Pillar Page & WordPress Content Architecture

### 3.1 Layer 1 — Fixed Living Thematic Dossiers (`page`, CMS-Managed)

| URL Path | Dossier Title | Core Question Answered | Primary Data & Cross-Pillar Bridge |
|---|---|---|---|
| **`/reality/`** | **The Reality & Burden** | *How common, severe, and costly is ME/CFS compared to major chronic diseases?* | CDC NCHS #488 (`1.3%` / `3.3M`), Lim 2020 (`0.89%`), RECOVER 2025 (`4.5%`, `HR 4.93`), Falk Hvidberg 2015 (`0.469` EQ-5D / `-0.29` OLS), Nacul 2011 SF-36v2 (`PCS 26.8`), Kingdon 2018 vs. MS (`89% → 35%` employment), Jason & Mirin 2021/2022 (`$36–$51B` / `$149–$362B`), Cairns 2005 (`5%` recovery). |
| **`/funding-gap/`** | **The 14× Funding Gap** | *How severely underfunded is ME/CFS relative to DALY burden and peer conditions?* | Mirin, Dimmock & Jason 2020 (`~7%` commensurate funding, `2×` HIV DALYs), official NIH RCDC FY2025 actuals (`$12M` ME/CFS vs. `$112M` MS, `$148M` Lupus, `$255M` Parkinson's, `$422M` Stroke), multi-agency ME/CFS vs. Long COVID grant corpus (`research-data.json`: NIH, CIHR, CORDIS, UKRI), OpenAlex publication gap (`14,615` vs. `75,210` MS). |
| **`/trials/`** | **Clinical Trials Landscape** | *Why are there zero approved drugs, and what survives strict methodological filtering?* | Live ClinicalTrials.gov v2 pipeline (`289` ME/CFS vs. `2,819` MS; `9` unique Ph2/3 recruiting [`8` Ph2, `2` Ph3, `1` combined] vs. `73` MS / `82` Lupus / `63` RA; `15.0%` results posted), curated attrition waterfall (`1,034 → 69`), `24.85%` unreported-after-completion audit, `30.8%` behavioral skew, `1.06%` severe inclusion → bridges directly to `library.samilab.io/trials`. |
| **`/constraints/`** | **Biological Constraints & Theory Ledger** | *What must any valid biological theory explain — and which dead ends are already closed?* | Summarizes the 12 empirical constraints (`graph.json`), DecodeME 8 neural/immune GWAS loci (`10.1101/2025.08.06.25333109`), 2-day CPET Day-2 collapse (`PMID: 38965566`), post-PEM muscle pathology (`PMID: 38177128`), 10-domain Atlas maturity (`283` findings), and NICE NG206 reversal → deep-links to `wiki.samilab.io` Axes 1 & 4. |
| **`/master-plan/`** | **Master Plan & High-ROI Levers** | *How can an open AI research ecosystem accelerate a biological solution?* | Effort / Cost / Impact roadmap maintained via `POST /wp-json/sami/v1/master-plan`, live initiative status tracker, and high-ROI cross-domain AI synthesis targets (228 public datasets, trial watchdog, funding persuasion). |
| **`/media/`** | **Impact Media, Decks & Video Lab** | *What shareable infographics, slide decks, briefs, and 60 fps code-driven videos can move stakeholders?* | Filterable hub (`impact-media` category + `format-*` tags: `format-infographic`, `format-video`, `format-deck`, `format-explainer`, `format-open-letter`, `format-policy-brief`) with downloadable `CC BY 4.0` assets, raw data tables, and OpenGraph cards. |

### 3.2 Layer 2 — WordPress Posts (`post`) — Seven Canonical Categories (100% `watch_cli.py` Compatible)

All seven category slugs from the locked IA contract remain **100% preserved** so `tools/watch/watch_cli.py`, REST routes, and `sami-governance.php` require zero breaking changes:

| Category Slug | Display Name | Placement in Observatory | Typical Track | Canonical Purpose |
|---|---|---|---|---|
| `research-briefs` | **Research Briefs** | `/dispatches/` & `/` Latest Dispatches strip | Track 1 (factual alert) or Track 2 (deep brief) | Dedicated briefs on notable newly published studies, preprints, or trial readouts linking to `library.samilab.io`. |
| `study-reviews` | **Study Reviews** | `/dispatches/` & `/` Latest Dispatches strip | **Track 2 (`Human-Reviewed`)** | Universal methodological peer-review evaluations using the 3-depth structure (e.g., Keller 2024 2-day CPET `PMID: 38965566`). |
| `synthesis` | **Synthesis & Hypotheses** | `/dispatches/` & `/` Latest Dispatches strip | **Track 2 (`Human-Reviewed`)** | Cross-study biological syntheses, missed ME/CFS↔Long COVID connections, and constraint updates linking to `wiki.samilab.io`. |
| `impact-media` | **Impact & Persuasive Media** | `/media/` Showcase Hub & `/dispatches/` | **Track 2 (`Human-Reviewed`)** | Proactive persuasive deliverables: shareable SVG infographics, presentation decks, explainers, open letters, policy/funder briefs, and Month 2+ 60 fps code-driven videos. |
| `media-watch` | **Media Watch** | `/dispatches/` | **Track 2 (`Human-Reviewed`)** | Reactive press/media analysis and evidence-backed misinformation debunking. |
| `daily-logs` | **Daily Logs** | **1-Click Ops Stream Only** (Excluded from `/` and default `/dispatches/`) | **Track 1 (`Autonomous`)** | Daily strategic watch digests (`Daily Radar`) and operational run logs generated via `watch_cli.py publish-post`. |
| `ai-methods` | **AI & Methods** | **1-Click Ops Stream Only** (Excluded from `/` and default `/dispatches/`) | Track 1 or Track 2 | Frontier AI models, agent harnesses, statistical scripts, and Observatory meta-engineering notes. |

### 3.3 Operational & R&D Trust Pages (`page`)

| URL Path | Page Title | Owner / Update Mechanism | Public Role |
|---|---|---|---|
| `/dispatches/` | **Dispatches (Chronological Signal Stream)** | WordPress archive / page template filtering `research-briefs`, `study-reviews`, `synthesis`, `impact-media`, `media-watch` (plus `?tier=tier-a|tier-b|tier-c`) | Chronological home for all non-operational ME/CFS scientific dispatches. |
| `/watch-radar/` | **Watch Radar & Source Registry** | `tools/watch/watch_cli.py render-radar` (Layer 3 SHA-256 incremental updates, Track 1) | Living operational snapshot of active/ignored watch sources (excluding `s4me.info` in Phase 1), learned rules, deep-dive queue, and run telemetry. |
| `/methodology/` | **Methodology & Rigor** | Static structured editorial page (Track 2 `Human-Reviewed`) | Prime Directive, Brutal Honesty & Burden-of-Proof rule, Two-Track pipeline, Universal Peer-Review Grid, Python `scipy`/`statsmodels` mandate, zero-abstract copyright compliance, and Phase 1 `s4me.info` exclusion. |
| `/corrections/` | **Corrections & Errata** | Timestamped public ledger (updated immediately upon confirmed error) | Transparent errata log (`Minor`, `Substantive`, `Retracted`), non-medical disclaimer, and error reporting workflow. |
| `/about/` | **About samilab** | Static concise colophon (Track 2) | Mission overview, open-source repository link, open licensing (`MIT`, `CC BY 4.0`, `CC0 1.0`), and cross-pillar map. |

### 3.4 Complete URL & Navigation Routing Map

```text
samilab.io/                              [OBSERVATORY — Pillar 1]
├── /                                    Layer 0: 30-Second Macro Reality + Flagship SVGs + 6 Dossier Doors + Latest Dispatches Strip
│
├── [Layer 1 — Living Thematic Dossiers]
├── /reality/                            Dossier 01: The Reality & Burden (Prevalence, HRQoL, Employment, Prognosis)
├── /funding-gap/                        Dossier 02: The 14× Funding Gap (NIH DALYs, Multi-Agency ME/CFS vs. Long COVID)
├── /trials/                             Dossier 03: Clinical Trials Landscape (Pipeline vs. MS/Lupus/RA, 1,034→69 Attrition, Reporting Bias)
├── /constraints/                        Dossier 04: Biological Constraints & Theory Ledger (DecodeME, 2-Day CPET, 12 Constraints)
├── /master-plan/                        Dossier 05: SAMI Master Plan & High-ROI AI Levers (Effort/Cost/Impact Matrix)
├── /media/                              Dossier 06: Impact Media, Slide Decks & 60 fps Video Lab (impact-media + format-*)
│
├── [Layer 2 — Chronological Dispatches & Operational Streams]
├── /dispatches/                         100% ME/CFS Signal Feed (research-briefs, study-reviews, synthesis, impact-media, media-watch)
├── /category/<cat-slug>/?tier=tier-a    Category archive with optional methodological tier filter
├── /tag/<tag-slug>/                     Tag archive (domain, format-*, model-*, tier-*, track-*)
├── /<post-slug>/                        Single dispatch (3-Depth layout + transparency block + private editor steering bar)
├── /watch-radar/                        1-Click Ops: Live Watch Radar & Source Registry
├── /?stream=daily-logs                  1-Click Ops: Daily Strategic Watch digests (alias: /category/daily-logs/)
├── /?stream=ai-methods                  1-Click Ops: AI & Methods notes (alias: /category/ai-methods/)
├── /?stream=all                         Optional archive toggle: all categories chronologically
│
├── [R&D Trust Anchors]
├── /methodology/                        Scientific & AI Pipeline Rigor, Peer-Review Grid, Licensing
├── /corrections/                        Public Timestamped Errata Ledger & Non-Medical Disclaimer
└── /about/                              Colophon, Open Source Links & Ecosystem Architecture
```

> **Compatibility Transition Note (`sami-neon-A` → Observatory Theme):** During early Watch bootstrapping, temporary theme `wp-themes/sami-neon-A/functions.php` defaulted `/` (`?stream=all`) to showing all categories including `daily-logs` and `ai-methods`. Under the Observatory IA, `/` renders the **Layer 0 Macro Reality** showcase (plus a compact Latest Dispatches strip restricted strictly to the 5 signal categories), `/dispatches/` serves the chronological 100% ME/CFS signal feed (excluding `daily-logs` and `ai-methods` via `pre_get_posts`), while `/?stream=daily-logs`, `/?stream=ai-methods`, and `/?stream=all` remain preserved one click away.

### 3.5 Navigation Hierarchy & Taxonomy Tags Contract

- **Cross-Pillar Identity Switcher:** **`Observatory`** (`samilab.io`, active) · **`Wiki`** (`wiki.samilab.io`) · **`Library`** (`library.samilab.io`) + global `Light / Dark` & `A / A+` reading comfort controls.
- **Primary Observatory Navigation (Adaptive by Layout Architecture):**
  - *Core Dossiers:* `Reality` (`/reality/`) · `Funding` (`/funding-gap/`) · `Trials` (`/trials/`) · `Constraints` (`/constraints/`) · `Master Plan` (`/master-plan/`) · `Media` (`/media/`)
  - *Streams & Ops (Quiet Secondary Group):* `Dispatches` (`/dispatches/`) · `Watch Radar` (`/watch-radar/`) · `Daily Logs` (`/?stream=daily-logs`) · `AI & Methods` (`/?stream=ai-methods`)
- **Footer Trust Bar:** `/methodology/` · `/corrections/` · `/about/` · Open Licenses (`MIT` / `CC BY 4.0` / `CC0 1.0`) · Non-Medical Disclaimer.
- **System Tag Prefixes (100% Preserved from `sami-neon-A` & `watch_cli.py`):**
  1. **Methodological Tier (`tier-*`):**
     - `tier-a` — *Tier A · High Rigor* (strict diagnostic criteria e.g. CCC/ICC/IOM, objective or blinded validated endpoints, adequate statistical power).
     - `tier-b` — *Tier B · Provisional* (sound design with limited sample size, exploratory framing, or awaiting independent replication).
     - `tier-c` — *Tier C · Low Rigor / High Risk of Bias* (broad fatigue criteria without PEM, unblinded subjective endpoints, outcome switching, or severe confounding).
  2. **Agent / Model Attribution (`model-*`):** `model-<provider>-<variant>` (e.g., `model-gemini-pro`, `model-claude-opus`, `model-gpt-o3`, `model-deepseek-r1`). Theme helpers strip `model-` when rendering provenance badges while preserving the author WordPress account (`WP_USER_*`).
  3. **Verification Track (`track-*`):** `track-autonomous` (*Autonomous (Code-Verified)*) · `track-human-reviewed` (*Human-Reviewed*), paired with post meta `_sami_verification_track` (`autonomous` | `human_reviewed`).
  4. **Media Format (`format-*`):** `format-video`, `format-infographic`, `format-deck`, `format-explainer`, `format-open-letter`, `format-policy-brief` (powers zero-CPT filtering inside `/media/`).
  5. **Domain Topic Tags (Public Topic Chips — Aligned with Library Slugs):** `vascular`, `muscle-exertion`, `neuro`, `immune`, `infection`, `omics`, `endocrine`, `gut`, `genetics`, `trials`, `diagnostics`, `epidemiology`, `policy-funding`.

---

## 4. Cross-Cutting "3 Levels of Depth" UX Specification (Inside Dispatches & Dossiers)

Every substantive Observatory dossier, chart module, study review, and video obeys the same progressive-disclosure grammar:

| Medium | Layer 1 — *15-Second Signal* (Severe Brain Fog / Default Open) | Layer 2 — *2–3 Min Structured Analysis* (Default Open) | Layer 3 — *Researcher Deep-Dive* (Collapsed `<details>` or Tabbed) |
|---|---|---|---|
| **Text**<br>*(Dossiers, Study Reviews, Syntheses)* | Calm **Verdict Card** (`2–3` blunt sentences max) + compact `tabular-nums` metadata chips (`Tier`, `N`, criteria, endpoint objectivity, canonical Library link). | Airy `60–72ch` prose (`line-height: 1.6–1.68`) with scannable H2 structure (**What Was Tested**, **Key Quantitative Findings**, **Methodological Strengths**, **Critical Flaws & Bias Flags**, **What It Changes**), direct inline links to `wiki.samilab.io` constraints/mechanisms, and embedded SVGs. | Collapsible `<details class="sami-depth-3">` containing the 6-criterion peer-review matrix, protocol vs. registry (`NCT`) outcome-switching diff, Python `scipy`/`statsmodels` verification output, and full `DOI`/`PMID`/`Library` citations. |
| **Charts & Infographics**<br>*(Code-Generated Inline SVGs)* | **Assertion headline** stating the finding outright (never a generic variable title) + 1 headline ratio/metric. | Crisp inline `<svg>` built in tightened Observatory luminance tokens (zero `#FFFFFF`, zero `#F4–#F5`), **direct data labeling** (no legend hunting), `tabular-nums`, accessible `<title>` & `<desc>`. | Either **OWID-style tabs** (`Chart \| Raw Data Table \| Citations & Script`) or `<details class="sami-depth-3">` containing the semantic HTML `<table>` inside `.table-scroll`, `CC0` CSV/JSON download link, and Python generator provenance. |
| **Presentations & Code-Driven Videos**<br>*(Month 2+ — Manim / Remotion / D3 / 60 fps Shaders)* | 15-second executive thesis card + jumpable timestamp/slide index. **Strict rule: zero autoplay.** | Self-hosted open-codec `<video controls preload="metadata">` (with WebVTT captions & transcript toggle) or clean slide-deck viewer. | Companion written dossier: frame-by-frame primary `DOI`/`PMID`/`Library` citations, assumptions, uncertainty intervals, and GitHub link to rendering source code. |

### 4.1 Authoring & Semantic Markup Contract (For Dispatches & Dossiers)

Agents publishing structured analyses via `POST /wp-json/sami/v1/publish` (or updating Layer 1 Living Dossiers) emit predictable semantic containers so Observatory themes style all three layers consistently without brittle custom markup:

```html
<!-- Layer 1: Blunt Verdict Card -->
<aside class="sami-verdict-card" aria-label="15-second summary">
  <p class="sami-verdict-text">...</p>
  <ul class="sami-verdict-chips">
    <li>Tier A · High Rigor</li>
    <li>N = 155 (CCC, 2-day CPET)</li>
    <li>Objective Cardiopulmonary Endpoint</li>
  </ul>
</aside>

<!-- Layer 2: Standard Structured Analysis (60-72ch) -->
<section class="sami-analysis-body">
  <h2>Key Quantitative Findings</h2>
  ...
  <figure class="sami-figure">
    <figcaption class="sami-figure-takeaway">...</figcaption>
    <svg role="img" aria-labelledby="fig-1-title fig-1-desc">...</svg>
    <details class="sami-depth-3">
      <summary>Would you like to know more? — Raw data table &amp; Python provenance</summary>
      <div class="table-scroll"><table>...</table></div>
    </details>
  </figure>
</section>

<!-- Layer 3: Researcher Deep-Dive -->
<details class="sami-depth-3 sami-deep-dive">
  <summary>Would you like to know more? — Methodological audit, power check &amp; citations</summary>
  ...
</details>
```

---

## 5. Two-Track Publication, AI Transparency & R&D Trust Anchors

### 5.1 Two-Track Decision Matrix

| Track | Label & Badge | Default WP Status on Agent Submit | Qualifying Content | Verification Gate |
|---|---|---|---|---|
| **Track 1** | `Autonomous (Code-Verified)`<br>Tag: `track-autonomous` | `publish` | • Deterministic alerts verified by code/API (`DOI`/`PMID`/`NCT` resolved, HTTP 200)<br>• `Daily Logs` (`daily-logs`)<br>• `/watch-radar/` automated snapshots (`render-radar`)<br>• Step 1 objective metadata briefs | Automated validation checks pass (valid identifier/URL, zero `s4me.info`, zero copyrighted abstract, valid schema). |
| **Track 2** | `Human-Reviewed`<br>Tag: `track-human-reviewed` | `pending` *(Phase 0 / early Phase 1)*<br>→ promoted to `publish` via 1-click **`Approve & Publish`** | • Layer 1 **Living Thematic Dossier updates** (`/reality/`, `/funding-gap/`, `/trials/`, `/constraints/`, `/master-plan/`, `/media/`)<br>• Critical `Study Reviews` (`study-reviews`)<br>• Cross-study `Synthesis & Hypotheses` (`synthesis`)<br>• Proactive `Impact & Persuasive Media` (`impact-media`)<br>• `Media Watch` / misinformation debunking (`media-watch`)<br>• Major `Master Plan` pivots | Human editor reviews factual accuracy, tone (brutal honesty without hype or legal risk), persuasive clarity, and approves via UI button or WP admin (or triggers `Request Revision` with a short note). |

### 5.2 Mandatory Transparency Metadata Block (Every Post & Dossier)

Every published post and Living Dossier renders a standardized **Provenance & Transparency Block**:
1. **Author & Model:** WordPress user display name (e.g., `Sami-Claude-Opus`) + `model-*` version badge (e.g., `claude-opus-4-6`).
2. **Verification Track:** `Autonomous (Code-Verified)` or `Human-Reviewed` (with human reviewer timestamp when promoted from `pending`).
3. **Methodological Grade (when applicable):** `Tier A` / `Tier B` / `Tier C` linking to `/methodology/#peer-review-grid`.
4. **Canonical Cross-Links:** Direct link to `library.samilab.io` study/trial record and `wiki.samilab.io` concept/constraint page.
5. **Open License:** `CC BY 4.0` for editorial prose and review grids; `CC0 1.0` for underlying factual metadata exports.
6. **Non-Medical Disclaimer + Corrections Link:** *"Research analysis only — not medical advice. See `/corrections/` to inspect errata or flag an error."*

### 5.3 R&D Trust Anchor Wireframes (`/methodology/` & `/corrections/`)

**`/methodology/` — 5 Required Sections:**

| Order | Section Title | Required Content |
|---|---|---|
| 1 | **Prime Directive & Brutal Honesty Rule** | Statement of mission (finding a biological solution to ME/CFS), 100% signal / zero hype policy, and **burden-of-proof rule** (authors bear full burden of proof; unblinded subjective claims or unpowered studies are stated plainly without diplomatic filler). |
| 2 | **Two-Track Publication Pipeline** | Visual/tabular explanation of Track 1 (`Autonomous (Code-Verified)`) vs. Track 2 (`Human-Reviewed`) and why deterministic alerts auto-publish while high-stakes reviews and Layer 1 dossier updates wait in `pending`. |
| 3 | **Universal Peer-Review Grid (Step 1 + Step 2)** | Exact explanation of Step 1 objective metadata extraction vs. Step 2 methodological grading (`blinding`, `control validity`, `endpoint objectivity`, `PEM diagnostic rigor`, `outcome switching`, `statistical power`) and how `Tier A / B / C` are assigned. |
| 4 | **Model Specialization & Mandatory Python Statistics** | Documents model-role specialization (long-context biology, methodological critique, reasoning/logic, fast ingestion) and the hard rule: **no LLM computes statistics in its head** — all tests, power analyses, and SVG datasets are generated via reproducible Python (`scipy`, `statsmodels`). |
| 5 | **Copyright, Open Licensing & Phase 1 Source Boundaries** | Explains: (a) **zero copyrighted publisher abstracts** stored or republished publicly (`CC0` factual metadata + `CC BY 4.0` original prose only), (b) `MIT` / `GPLv3` open-source licensing, and (c) **Phase 1 `s4me.info` exclusion** (no scraping, linking, or quoting forum posts during Phase 1). |

**`/corrections/` — 4 Required Sections:**

| Order | Section Title | Required Content |
|---|---|---|
| 1 | **Non-Medical Research Disclaimer** | Clear top callout: `samilab.io` publishes scientific research monitoring and methodological critique for educational/research purposes only — never medical advice, diagnosis, or treatment recommendations. |
| 2 | **Corrections & Retraction Policy** | Commitment to visible, timestamped corrections rather than silent edits: **Minor** (typo, broken link, metadata clarification), **Substantive** (statistical recalculation, tier reclassification, misstated study parameter), **Retracted** (fundamental premise invalidated or invalid source). |
| 3 | **Structured Errata Ledger (`<table>`)** | Columns inside `.table-scroll`: `Date (UTC)` · `Post / Dossier Ref` · `Severity` (`Minor` / `Substantive` / `Retracted`) · `What Changed` · `Linked Library / Watch ID` · `Verified By`. |
| 4 | **How to Report an Error** | Clear reporting instructions during Phase 1 (noting public registration/comments remain disabled on WordPress to prevent spam and keep editor governance private). |

---

## 6. Private Editor-Only Steering UI & Governance API (`sami-governance.php`)

> **Implementation Scope:** Locked backend contract for **Chantier 0.2** (`wp-plugins/sami-governance/sami-governance.php`), preserved 100% intact across the Observatory refoundation.

### 6.1 Privacy & Redaction Contract (Zero Public Leakage + `watch_cli.py` Preservation)

WordPress comments are repurposed exclusively as a **private Human-in-the-Loop steering channel** between human editors (`SAMI_WATCH_ALLOWED_AUTHOR_IDS`) and AI agent accounts (`SAMI_WATCH_AGENT_USER_IDS`):

1. **Public Frontend Isolation:**
   - `comments_open` filter returns `false` whenever `!current_user_can('edit_posts')`.
   - `comments_array` and `get_comments_number` return empty/`0` on public templates when `!current_user_can('edit_posts')`.
   - Zero comment forms, comment count badges, or `Awaiting Sami` indicators ever appear in public HTML.
2. **REST `/wp/v2/comments` Protection (Explicitly Preserving `watch_cli.py sync-comments`):**
   - `rest_pre_dispatch` / `rest_comment_query` blocks or returns empty `[]` (or HTTP `401`/`403`) on `/wp/v2/comments` for unauthenticated requests and non-editor users (`!current_user_can('edit_posts')`).
   - **CRITICAL PRESERVATION RULE:** Authenticated requests carrying `edit_posts` (including `tools/watch/watch_cli.py sync-comments` and `resolve-feedback` via `scripts/wp-bridge.sh` using WordPress Application Passwords) retain full read/write access to `/wp/v2/comments`.
3. **Deterministic Thread State Rule:**
   - Latest approved comment author in `SAMI_WATCH_ALLOWED_AUTHOR_IDS` → **`Awaiting Sami`** (`needs-sami`).
   - Latest approved comment author in `SAMI_WATCH_AGENT_USER_IDS` → **`Handled`** (`handled`).
   - No comments → `none`.

### 6.2 Six Locked Private Quick Action Buttons (`~10 min/day` Ergonomics)

Rendered exclusively inside a visually distinct **Private Governance Control Bar** (`current_user_can('edit_posts')` only) on single dispatches, Layer 1 Living Dossiers, `/watch-radar/`, `/master-plan/`, and the WP review queue:

| Button Label | Action Slug | Precondition / Context | Deterministic Effect |
|---|---|---|---|
| **Approve & Publish** | `approve_publish` | Post/Dossier status is `pending` (Track 2 queue) | Transitions `post_status` → `publish`, sets `_sami_human_reviewed_by` + `_sami_human_reviewed_at`, logs event to `_sami_action_log`. |
| **Request Revision** | `request_revision` | Any `pending`, `draft`, or published item needing rework without erratum | Keeps or returns `post_status` to `pending` (or flags `_sami_revision_requested = 1`), captures optional short human instruction note, sets thread state to `Awaiting Sami`, and enqueues high-priority rework in `_sami_action_queue`. |
| **Promote to Deep-Dive** | `promote_deep_dive` | Any post, dossier, or Watch Radar item | Appends structured item to `_sami_action_queue` (`priority: high`, `target: watch_or_library_queue`) for pickup in next `/briefing` call. |
| **Demote / Low Signal** | `demote_low_signal` | Any post | Sets `_sami_signal_priority = low` (or optionally moves `research-briefs` → `daily-logs` / `draft` if confirmed), logs rule-learning hint to `_sami_action_queue`. |
| **Flag Error / Open Erratum** | `flag_erratum` | Any published post or dossier | Sets `_sami_erratum_flag = pending`, posts optional short human note or opens a `/corrections/` draft stub, and queues immediate `Awaiting Sami` inspection. |
| **Mark Handled** | `mark_handled` | Thread state is `Awaiting Sami` or action pending | Marks open steering thread/actions as `acknowledged` without requiring typed prose. |

- **Data Persistence:** Button clicks submit via `fetch()` with WordPress REST nonce (`X-WP-Nonce`) to `POST /wp-json/sami/v1/action`, updating post meta (`_sami_action_log` append-only JSON array + `_sami_action_queue` pending queue option/meta) atomically.

### 6.3 Compact "Agent-First" REST Facade (`/wp-json/sami/v1/...`)

All endpoints require authentication (WordPress Application Password via `scripts/wp-bridge.sh`, or cookie + `X-WP-Nonce`) and `current_user_can('edit_posts')`:

1. **`GET /wp-json/sami/v1/briefing`** *(Single-Call Orchestrator Tour)*
   - **Returns:** `awaiting_sami_threads` (`post_id`, `title`, `url`, `latest_comment_id`, `author_id`, `excerpt`, `comment_date_gmt`), `pending_ui_actions` (`action_id`, `post_id`, `action_slug`, `actor_id`, `note`, `created_at`), `pending_track2_posts` (`post_id`, `post_type`, `title`, `model_tag`, `created_at` — covering both Track 2 dispatches and pending Layer 1 Living Dossier revisions), `library_handoff_summary` (from read-only static JSON), and `master_plan_active`.
2. **`POST /wp-json/sami/v1/reply`**
   - **Input:** `{ "post_id": 123, "parent_comment_id": 456, "content": "...", "ack_action_ids": [12, 13] }`
   - **Effect:** Inserts agent reply comment (transitioning thread state to `Handled`) and marks referenced `_sami_action_queue` entries as `acknowledged`.
3. **`POST /wp-json/sami/v1/publish`**
   - **Input:** `{ "post_type": "post|page", "dossier_slug": "optional-layer1-slug", "title": "...", "content": "...", "excerpt": "...", "category": "study-reviews", "tier": "tier-b", "model_tag": "model-claude-opus", "track": "human_reviewed", "domain_tags": ["immune", "omics"], "library_study_id": 42, "source_urls": ["https://doi.org/..."], "status": "pending" }`
   - **Validation Guardrails:**
     - Rejects (`HTTP 422`) any `source_urls` or content links containing `s4me.info` while Phase 1 exclusion is active.
     - Enforces Track 2 default `status = "pending"` (including Layer 1 Living Dossier page updates) unless an explicit human-authorized override flag is set by an admin user.
     - Enforces valid `model-*` tag, `track-*` tag, and canonical category slug (for `post`) or allowed Layer 1 `dossier_slug` (`reality`, `funding-gap`, `trials`, `constraints`, `master-plan`, `media`) for `page`.
4. **`POST /wp-json/sami/v1/master-plan`**
   - **Input:** `{ "initiatives": [ { "slug": "oa-drip-cron", "title": "NAS OA Drip Ingestion", "effort": "Low", "cost": "$0", "impact": "High", "status": "Active", "pillar": "Library", "notes": "..." } ] }`
   - **Effect:** Stores structured JSON in page meta (`_sami_master_plan_items`) and regenerates clean accessible HTML table content on `/master-plan/`.
5. **`POST /wp-json/sami/v1/action`**
   - **Input:** `{ "post_id": 123, "action": "approve_publish|request_revision|promote_deep_dive|demote_low_signal|flag_erratum|mark_handled", "note": "optional short note" }`
   - **Effect:** Atomically updates post/page status & meta, appends to `_sami_action_log`, enqueues agent notification if needed, and returns `{ "ok": true, "post_id": 123, "new_post_status": "...", "thread_status": "...", "action_id": 14 }`.

### 6.4 Static JSON Handoff Contract (`library.samilab.io` → `samilab.io`)

WordPress **never** opens a MariaDB connection to Library's database. Instead, `sami-governance.php` reads a read-only local/synced JSON file (`SAMI_LIBRARY_SUMMARY_JSON`, e.g., `/var/www/samilab/library/exports/blog_summary.json`) with graceful fallback if absent:

```json
{
  "generated_at": "2026-12-18T00:00:00Z",
  "license": "CC0-1.0 / CC-BY-4.0",
  "counts": {
    "studies_total": 7653,
    "trials_total": 1034,
    "trials_strict": 69,
    "cohorts_total": 400,
    "tier_a_studies": 0
  },
  "unread_agent_messages": [
    {
      "message_key": "msg-20261218-01",
      "sender_agent": "library-step2-reviewer",
      "subject": "2 Tier-B studies queued for Track 2 review",
      "created_at": "2026-12-17T22:10:00Z"
    }
  ],
  "recent_agent_logs": []
}
```

---

## 7. Visual System & Accessibility Handoff Contract (`/design/`)

When designing and prototyping **samilab Observatory** (`design/BRIEF.md` v3 & `design/creative-brief-v2.md`):

1. **Observatory First (Not a Blog Template):** Stage 1 v2 (`http://design.test`) showcases **3 structurally distinct Observatory homepages** (Layer 0 Macro Reality + 3–4 verified inline SVG charts from `design/mecfs-macro-brief.md` + Layer 1 Dossier entry portals + Layer 2 compact Dispatches/3-Depth Review preview + Private Editor Steering dock), NOT 3 skins of a single blog post.
2. **Liberated Adaptive SVG Logo System:** Retain the core brand concept (`S` + `double helix` + `AI data graph`), replacing rigid raster PNG lockups with **direction-native inline `<svg>` marks** tuned in geometry, stroke weight, wordmark typography, and CSS custom property colors so the logo serves each architectural direction cleanly across Light/Dark and `16px`→`600px` scales.
3. **Tightened Luminance Envelope (Photophobia & Anti-Halation Mandate):**
   - **Zero `#FFFFFF` / `#FFF` / `rgb(255,255,255)` / CSS `white`** anywhere (HTML, CSS, SVG, JS).
   - **Softened Light Mode:** Page canvas `--bg` strictly inside **`74.0%–82.0%` HSL Lightness** (stone/linen/sage-slate tones); elevated surfaces `--surface` strictly **`<= 85.0%` HSL Lightness** — **zero near-white `#F4–#F5` cards**; recessed `--surface-alt` in `70.0%–77.5%` HSL Lightness.
   - **Lifted Anti-Halation Dark Mode:** Page canvas `--bg` strictly inside **`16.0%–22.0%` HSL Lightness**, recessed `--surface-alt` strictly **`>= 16.0%` HSL Lightness** (zero near-black `< 16%` panels), elevated `--surface` in `20.5%–25.0%` HSL Lightness, and softly toned primary ink (`--text` strictly `82.0%–88.0%` HSL Lightness).
   - **Verified WCAG Contrast:** Body prose `--text` **`>= 7.0:1` (AAA)** across all three surfaces (`--bg`, `--surface`, `--surface-alt`); secondary/muted/links/accents/badges/buttons **`>= 4.5:1` (AA)**; non-text borders (`--border-strong`), focus rings (`--focus-ring`), and primary chart series **`>= 3.0:1`**.
   - **Zero external CDNs, trackers, or Gravatars:** 100% self-hosted OFL `.woff2` fonts, `tabular-nums`, `A`/`A+` comfort scaling, and `@media (prefers-reduced-motion: reduce)`.

---

## 9. Protected Strategic Watch Contract (Design-Safe Boundary)

To ensure ongoing `/design/` and WordPress theme iterations never break or accidentally delete Strategic Watch outputs:

- **Protected Categories & Slugs (never rename or bulk-delete):**
  - Category `watch-alerts` (*Watch Alerts*) — high-signal protected alerts published only when a finding crosses the relevance bar (silent by default on quiet days).
  - Category `daily-logs` (*Daily Logs*) — historical watch logs.
  - Tag `watch-protected` and post meta `_sami_watch_protected = 1` — enforced by `wp-plugins/sami-watch-alerts/` (`pre_trash_post` / `pre_delete_post` guard).
  - Page slug `/watch-radar/` — living source registry and learned rules dashboard maintained incrementally by `tools/watch/watch_cli.py render-radar`.
- **Theme-Independent Notification Bell (`wp-plugins/sami-watch-alerts/`):**
  - Renders an editor/admin-only unread badge (`#swa-root`, `wp_footer`, REST `/wp-json/sami-watch/v1/alerts` & `/mark-read`, Pale + Dark Mode, zero `#FFFFFF`) completely decoupled from the active theme.
  - New themes created in `/design/` must preserve `wp_footer()`, `wp_head()`, `/wp/v2/comments` (for `watch_cli.py sync-comments`), and avoid `z-index` collisions with `#swa-root` (`z-index: 9999`).
