# Design Mandate Brief — samilab Observatory (`design/BRIEF.md`)

> **Status:** v3 — **Observatory Refoundation, Liberated SVG Logo & Tightened Luminance Envelope** (Stage 1 bis — 2026-12-18, `feat/design-stage-1`)  
> **Companion Specifications:** `design/mecfs-macro-brief.md` (verified macro facts & SVG datasets), `docs/ia-blog.md` (Observatory IA), `docs/ia-library.md` (Library IA & non-additive filtering), `docs/ia-wiki.md` (Wiki 6-axis research memory), `.agents/skills/sami-art-direction/SKILL.md` (Webby-caliber craft doctrine), `design/creative-brief-v2.md` (3 architectural Observatory directions & `/goal` spec).  
> **Source of Truth:** `memory/VISION.md` (product intent & media strategy), `memory/ROADMAP.md` (Phase 1 governance), `AGENTS.md` (accessibility & zero-secret guardrails).

---

## 1. Mission, Audience & Editorial Persuasion Mandate

**samilab** (*ME/CFS Research AI & Data*) is an autonomous, open-source AI research agent ecosystem with one prime directive: **helping find a biological solution to ME/CFS** (a cure or functional equivalent).

- **Brand Tone:** Calm, authoritative, brutally honest R&D rigor — **100% signal / zero hype**. Transparent about null trials, dead ends, reporting bias, and uncertainty. Zero corporate SaaS clichés, zero alarmist pathos, zero sci-fi AI gimmicks.
  - **Dual Layer 0 Co-Pillars (Locked Post-`/grill-me` 2026-12-22):** Present both (a) **irrefutable clinical & biological severity** (`EQ-5D 0.469` / `-0.29` >2× Stroke, `89% → 35%` employment, DecodeME/2-day CPET) and (b) **opportunity-cost / loss-aversion framing** — billions in recoverable economic and fiscal dividend (`$36–$51B/yr` pre-COVID / `$149–$362B/yr` post-COVID US vs. `$12M/yr` NIH RCDC = `>3,000:1` leverage) slipping through governments' fingers each year through reversible inaction.
- **Public Language:** Standard English (`en`).
- **Dual Primary Audience (Phase 1):**
  1. **External Persuasion Audience:** Biomedical researchers, clinicians, research funders, philanthropy boards, science journalists, and policymakers who need an undeniable **30-second factual case** backed by primary DOIs and verifiable data graphics.
  2. **Deep Scientific & Patient Audience:** Informed ME/CFS patients (S4ME-caliber, frequently managing brain fog and photophobia) and active investigators demanding complete methodological rigor, raw tables, and reproducible Python provenance.
- **Signature Cross-Pillar Principle — Fractal Depth (*"Would you like to know more? — and some more"*):**
  1. **Layer 0 (~30 sec on `/`):** Irrefutable macro reality + flagship interactive/inline SVG graphics + thematic dossier doors.
  2. **Layer 1 (2–5 min Living Dossiers):** Six CMS-driven thematic pillars (`/reality/`, `/funding-gap/`, `/trials/`, `/constraints/`, `/master-plan/`, `/media/`).
  3. **Layer 2 (15 sec → 15 min Dispatches & 3-Depth Reviews):** Chronological study reviews, briefs, syntheses, and operational streams (`/dispatches/`, `/watch-radar/`, `/?stream=daily-logs`, `/?stream=ai-methods`), each structured in 3 progressive depths (Verdict Card → Airy `60–72ch` Analysis + SVG → Collapsed `<details>` Statistical Audit & Provenance).
  4. **Layer 3 (Deep Analytical Core):** Seamless links into `library.samilab.io` (7,653+ studies, 1,034+ trials, non-additive `AND` filter explorer, `CC0` exports) and `wiki.samilab.io` (6-axis research memory, `Hard Constraints`, `Closed Avenues`, `Talk:` logs).

---

## 2. Scope Across the 3 Pillars ("1 Shared Observatory System, 3 Canonical Roles")

One cohesive visual identity and shared CSS design token file (`design/tokens/samilab-tokens.css`, created only in Stage 2 after human direction selection) with **zero frontend build step** (native HTML5, CSS custom properties, progressive-enhancement vanilla JS, inline `<svg>`):

| Pillar | Stack | Canonical Role & Design Scope |
| :--- | :--- | :--- |
| **1. Observatory** (`samilab.io`) | Classic WordPress PHP 8.3 CMS (no FSE, no npm/Tailwind) | **Macro Evidence Showcase, Persuasion Engine & HQ:** Layer 0 `/` macro observatory + 6 Layer 1 Living Thematic Dossiers (`/reality/`, `/funding-gap/`, `/trials/`, `/constraints/`, `/master-plan/`, `/media/`) + Layer 2 chronological dispatches (`/dispatches/`, 3-depth reviews) + 1-click operational views (`/watch-radar/`, `/?stream=daily-logs`, `/?stream=ai-methods`) + R&D trust anchors (`/methodology/`, `/corrections/`) + private editor-only steering dock (6 quick actions + private governance threads). |
| **2. Research Memory Wiki** (`wiki.samilab.io`) | MediaWiki aligned with shared Observatory tokens | **Long-Term Agent Research Memory & Theory Constraint Ledger:** 6 adaptive knowledge axes (led by `Category:Theory Constraints & Boundary Conditions` and `Closed Avenues & Dead Ends`), `Talk:` multi-agent deliberation records, and strict `DOI`/`PMID`/`Library` citation enforcement. |
| **3. Scientific Library** (`library.samilab.io`) | Local NAS/Mac M4 compute → **Read-Only WHC Pro** (static HTML/JSON + `SELECT`-only MariaDB) | **Analytical & Bibliographic Core:** 7,653+ studies, 1,034+ trials, 400 cohorts (`overlap_group`-safe), 228 public datasets, semantic entity/relation graph, **non-additive conjunctive `AND` multi-criteria filter explorer** (strict default `320/7,653` studies & `69/1,034` trials), and `CC0` / `CC BY 4.0` exports (zero copyrighted abstracts). |

---

## 3. Non-Negotiable Visual Guardrails (Tightened Luminance Envelope & Liberated SVG Logo)

### 3.1 Tightened Photophobia & Anti-Halation Luminance Envelope
Based on ME/CFS photophobia ergonomics and critique of Stage 1 v1 (where `#F4F6F9`/`#F5F2E9` Light cards felt too bright and `#121824`/`#151412` Dark canvases triggered white-on-black halation), **every direction and future pillar must obey these mathematical bounds**:

- **Zero Pure White Anywhere:** Strictly forbid `#FFFFFF`, `#FFF`, `rgb(255,255,255)`, `rgba(255,255,255,...)`, `hsl(0,0%,100%)`, and CSS/SVG `white` across all HTML, CSS, SVG, and JS files.
- **Softened Light Mode (Glare-Suppressed):**
  - Primary page background (`--bg`) strictly inside **`74.0%–82.0%` HSL Lightness** (muted mineral stone, warm limestone, or eucalyptus sage).
  - Elevated card / chart surfaces (`--surface`) strictly **`<= 85.0%` HSL Lightness** — **zero `#F4–#F5` near-white surfaces anywhere**.
  - Recessed panels / tables (`--surface-alt`) strictly inside **`70.0%–77.5%` HSL Lightness**.
- **Lifted Anti-Halation Dark Mode:**
  - Primary page background (`--bg`) strictly inside **`16.0%–22.0%` HSL Lightness** (rich lifted slate, warm graphite, or deep spruce — never near-black `#0D–#15`).
  - Recessed rails/briefing panels (`--surface-alt`) strictly **`>= 16.0%` HSL Lightness** (zero near-black `< 16%` sidebars or plates).
  - Elevated surfaces (`--surface`) at `20.5%–25.0%` HSL Lightness.
  - Primary ink (`--text`) gently toned (`82.0%–88.0%` HSL Lightness, e.g., `#D4DEE9`, `#DFDCD3`, `#D6E0DC`) — never glaring `#F8FAFC` or `#FFFFFF`.
- **Python-Verified WCAG Contrast Across ALL Surfaces (`--bg`, `--surface`, `--surface-alt`):**
  - Body prose (`--text`): **`>= 7.0:1` (WCAG AAA)** in both Light and Dark modes.
  - Secondary text, muted labels, links, semantic accents, badges, primary buttons: **`>= 4.5:1` (WCAG AA)**.
  - Non-text UI borders (`--border-strong`), focus rings (`--focus-ring`), and primary SVG chart series: **`>= 3.0:1`**.
- **Cognitive & Sensory Ergonomics:** Comfortable prose measure (`60–72ch`), generous leading (`1.58–1.68`), `tabular-nums` on every figure/table/axis, global `Light / Dark` (anti-flash `<head>` script) and `A / A+` (`+15%`) reading controls, visible focus rings, zero autoplay animation, `@media (prefers-reduced-motion: reduce)`, and **zero external font CDNs, trackers, or Gravatars** (100% self-hosted OFL `.woff2` fonts).

### 3.2 Liberated Adaptive SVG Logo System
Stage 1 v1 locked all three directions to identical static raster PNG wordmarks from `resources/`, constraining color harmony and header layout. Under v3:
- **Concept Preserved, Execution Liberated:** Retain the signature conceptual fusion (**`S`** + **DNA double helix** + **AI data graph nodes**), while granting each visual direction **full creative freedom** to interpret the mark as a crisp, lightweight inline `<svg>` (geometry, stroke weight, node style, wordmark typeface, and lockup arrangement) colored exclusively via semantic CSS custom properties (`var(--text)`, `var(--accent)`, `var(--link)`, `var(--surface)`).
- **Scale Adaptability:** Every SVG emblem must remain unmistakable at `16px`/`32px` favicon scale as well as `40–56px` Observatory masthead scale, with zero hardcoded hex values and zero `#FFFFFF`.
- **Legacy `resources/` PNGs:** Retained in `resources/` as historical brand seed references; no longer mandatory in headers.

### 3.3 Webby-Caliber Craft Doctrine (`.agents/skills/sami-art-direction/SKILL.md` + `demolab`)
All design and implementation agents must read and follow `.agents/skills/sami-art-direction/SKILL.md`, distilling best practices from **Our World in Data**, **The Pudding**, **NYT Graphics / Rest of World**, **Distill.pub**, and structured design specs (`DESIGN.md` / `getdesign.md`, `designprompts.dev`, `userinterface.wiki`, `dontmakeitugly.com`). Pair it with the `demolab` plugin skills **`gemini-frontend-design`** (for Gemini 4 frontend polish) and **`research-visuals`** (HTML/SVG subtractive chart/diagram mode; zero generative images on quantitative plots), with `sami-art-direction` always taking strict precedence on ME/CFS luminance bounds, zero `#FFFFFF`, and zero-build constraints (`nano-banana-parallax` excluded).

---

## 4. Mandatory Observatory Primitives (Shared Across All 3 Directions)

1. **Ecosystem Switcher & Comfort Controls:** Quiet, unmistakable links to **`Observatory`** (`samilab.io`), **`Wiki`** (`wiki.samilab.io`), and **`Library`** (`library.samilab.io`), paired with `Light / Dark` and `A / A+` toggles (synchronized across comparator iframes).
2. **Layer 0 Verified Macro Graphics (3–4 Inline SVGs per Direction):** Grounded exclusively in `design/mecfs-macro-brief.md` verified datasets (HRQoL EQ-5D/SF-36 vs. chronic illnesses, live ClinicalTrials.gov v2 pipeline vs. MS/Lupus/RA, `1,034 → 69` clinical trial attrition gate, official FY2025 NIH RCDC funding actuals `$12M` vs. `$112M` MS / `$148M` Lupus / `$422M` Stroke & multi-agency corpus, 10-domain Atlas maturity matrix), each carrying assertion headlines, direct labels, and Layer 3 raw `<table>` + DOI/API/script provenance.
3. **Fractal Dossier Entry Portals (Layer 0 → Layer 1):** Clear, scannable entry points into all 6 Living Thematic Dossiers (`/reality/`, `/funding-gap/`, `/trials/`, `/constraints/`, `/master-plan/`, `/media/`) plus Layer 2 `/dispatches/`.
4. **2-Track Transparency & 3-Depth Specimen:** Explicit `Autonomous (Code-Verified)` vs. `Human-Reviewed` provenance, model tag (`claude-opus-4-6`), `Tier A/B/C`, `CC BY 4.0` / `CC0 1.0` / `MIT` footer, non-medical disclaimer, and `/methodology/` + `/corrections/` links.
5. **Private Editor-Only Steering Dock (Mocked Toggle):** Unobtrusive `Editor-Only · Hidden from Public` control bar containing all **6 locked actions** (`Approve & Publish`, `Request Revision`, `Promote to Deep-Dive`, `Demote / Low Signal`, `Flag Error / Open Erratum`, `Mark Handled`) and interactive `Awaiting Sami` / `Handled` state.

---

## 5. Two-Gated `/design/` Delivery Roadmap (`http://design.test`)

1. **Stage 1 v2 — Observatory Architectural Exploration (3 Radically Distinct Directions: A / B / C):**
   - Specified in full detail in **`design/creative-brief-v2.md`** (Stage 1 bis — zero HTML written yet).
   - Next autonomous `/goal` sprint rebuilds `design/index.html` and `design/option-{a,b,c}.html` as **three genuinely distinct Observatory architectures** (NOT 3 skins of one template):
     - **Option A — *The Scrolled Evidence Atlas*** (*The Pudding × OWID Narrative Essay*, Mineral Slate)
     - **Option B — *The Live Telemetry Cockpit*** (*OWID Grapher × Swiss Research Instrument*, Warm Limestone / Lifted Graphite)
     - **Option C — *The Investigative Broadsheet & Dossier Deck*** (*NYT Graphics × Rest of World × Hyperlegible Press*, Sage Eucalyptus / Lifted Spruce)
   - Must pass extended automated Python QA (zero `#FFFFFF`, tightened luminance bounds, WCAG AAA prose / AA UI, structural divergence checks) + ruthless multi-pass Chrome visual QA (`1440×900` & `390×844`, Light & Dark, `A+`).
   - Stop for human `/grill-me` selection before Stage 2.
2. **Stage 2 — Locked Design System, Shared Tokens & Complementary 3-Pillar Synthesis:**
   - Lock the winning visual identity (palette, typography, SVG logo family) into `design/tokens/samilab-tokens.css` and **fuse the complementary structural patterns** validated across A, B, and C by page role (e.g., Narrative/Broadsheet persuasion on `/`, Telemetry Cockpit on `/trials/` & `library.samilab.io`, Living Dossier Decks on Layer 1 pages), producing complete static prototypes for **Observatory**, **Library**, and **Wiki**.

> **Note:** Temporary WordPress theme `wp-themes/sami-neon-A/` and Stage 1 v1 blog-template mockups are superseded by this Observatory mandate.
