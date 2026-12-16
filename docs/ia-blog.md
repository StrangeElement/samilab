# Blog & HQ Information Architecture (`samilab.io`)

> **Status:** Locked IA Contract (Post-`/grill-me` — 2026-12-15) for Pilote #2 (`/design/`) and Chantier 0.2 (`wp-plugins/sami-governance/sami-governance.php`)  
> **Branch:** `feat/ia-sprint-1`  
> **Canonical Sources:** `AGENTS.md`, `memory/VISION.md`, `memory/ROADMAP.md`, `design/BRIEF.md` (v2), `tools/watch/watch_cli.py`, `wp-themes/sami-neon-A/functions.php`  
> **Scope Note:** Specification document only. No WordPress theme or plugin PHP files are created or modified during `feat/ia-sprint-1`.

---

## 1. Purpose & Cross-Pillar Canonical Boundaries

`samilab.io` (Classic WordPress PHP 8.3) is SAMI's **Headquarters, Temporal Editorial Stream, Public Trust Showcase, Persuasive Influence Media Platform, and Private Human-in-the-Loop Steering Console**.

Beyond reporting scientific signal, the Blog executes `VISION.md`'s **Media Strategy**: publishing high-impact, thoroughly sourced persuasive media (code-driven 60 fps videos, shareable Pale Edition infographics, clear explainers, policy/funder briefs, and open letters) designed to inform and move researchers, clinicians, journalists, funders, and institutions — while strictly obeying the **Containment Rule** (published exclusively on `samilab.io` with clean OpenGraph/share cards; SAMI never contacts individuals or posts externally autonomously).

To maintain strict **zero duplication** across the SAMI ecosystem:

| Canonical in `samilab.io` (Blog / HQ) | Explicitly Owned Elsewhere (Link or Consume Read-Only JSON — Never Duplicate) |
|---|---|
| • Chronological ME/CFS scientific signal feed (`research-briefs`, `study-reviews`, `synthesis`, `media-watch`)<br>• Proactive persuasive & influence media (`impact-media`: code-driven videos, shareable infographics, explainers, open letters, funder/policy briefs)<br>• 1-click operational & strategy views (`Master Plan`, `Daily Logs`, `AI & Methods`, `Watch Radar`)<br>• R&D trust pages (`/methodology/`, `/corrections/`, `/about/`)<br>• 3-depth explanatory prose, code-generated SVG charts, and future code-driven video dossiers<br>• Private editor-only steering UI (6 one-click action buttons + governance comments) | • **Raw catalog of 7,600+ studies, ~1,000 trials, ~400 cohorts, entity/relation graph, and non-additive multi-criteria filter dashboards** → `library.samilab.io` (Blog links to canonical Library URLs and reads purged static JSON summaries only — **zero cross-database SQL**)<br>• **Evergreen agent research memory, formal theory constraints & boundary conditions, pathophysiology state-of-play, promising leads, and closed avenues** → `wiki.samilab.io` (Blog posts link to Wiki concept & constraint pages instead of repeating background biology)<br>• **Operational polling state, HTTP cache, source health, and FTS5 deduplication** → `tools/watch/` (SQLite WAL; publishes digests and updates `/watch-radar/` incrementally via `scripts/wp-bridge.sh`) |

---

## 2. Content Types, URL Architecture & Navigation

### 2.1 WordPress Posts (`post`) — Seven Canonical Categories

The six core slugs preserve **100% backward compatibility** with `DEFAULT_CATEGORY_META` in `tools/watch/watch_cli.py`, extended with a dedicated 7th category (`impact-media`) separating proactive persuasive publishing from reactive media monitoring/debunking:

| Category Slug | Display Name | Feed Placement | Typical Track | Canonical Purpose |
|---|---|---|---|---|
| `research-briefs` | **Research Briefs** | **Default `/` Signal Feed** | Track 1 (factual alert) or Track 2 (deep brief) | Dedicated briefs on notable newly published studies, preprints, or clinical trial updates linking to `library.samilab.io`. |
| `study-reviews` | **Study Reviews** | **Default `/` Signal Feed** | **Track 2 (`Human-Reviewed`)** | Rigorous universal methodological evaluations of influential ME/CFS studies (using the 3-depth structure). |
| `synthesis` | **Synthesis & Hypotheses** | **Default `/` Signal Feed** | **Track 2 (`Human-Reviewed`)** | Cross-study syntheses, missed biological connections, and hypothesis/constraint updates linking to `wiki.samilab.io`. |
| `impact-media` | **Impact & Persuasive Media** | **Default `/` Signal Feed** + Dedicated 1-Click `/media/` View | **Track 2 (`Human-Reviewed`)** | Proactive influence & communication deliverables designed to persuade stakeholders and inform the public: 60 fps code-driven videos, shareable SVG infographics, visual explainers, open letters, and policy/funder briefs (always grounded in Layer 3 primary citations). |
| `media-watch` | **Media Watch** | **Default `/` Signal Feed** | **Track 2 (`Human-Reviewed`)** | Reactive analysis of press/media coverage, science-communication critique, and evidence-backed misinformation debunking. |
| `daily-logs` | **Daily Logs** | **1-Click View Only** (Excluded from default `/`) | **Track 1 (`Autonomous`)** | Daily strategic watch digests (`Daily Radar`) and operational run logs generated via `watch_cli.py publish-post`. |
| `ai-methods` | **AI & Methods** | **1-Click View Only** (Excluded from default `/`) | Track 1 or Track 2 | Frontier AI models, agent harnesses, statistical scripts, workflow upgrades, and meta-engineering notes. |

> **Compatibility Transition Note (`sami-neon-A` → Final Theme):**  
> During early Watch bootstrapping, the temporary theme `wp-themes/sami-neon-A/functions.php` defaulted `/` (`?stream=all`) to showing all categories including `daily-logs` and `ai-methods`. In the locked IA implemented for Pilote #2 and the final theme, the default homepage `/` isolates **100% ME/CFS scientific signal and persuasive influence media** (`research-briefs`, `study-reviews`, `synthesis`, `impact-media`, `media-watch`), while `daily-logs` and `ai-methods` remain one click away via `/?stream=daily-logs` (or `/category/daily-logs/`) and `/?stream=ai-methods` (or `/category/ai-methods/`). Category archives (`/category/<slug>/`) continue to support `?tier=tier-a|tier-b|tier-c`.

### 2.2 WordPress Pages (`page`) — Fixed Structural HQ & Trust Pages

| URL Path | Page Title | Owner / Update Mechanism | Public Role |
|---|---|---|---|
| `/master-plan/` | **Master Plan** | Orchestrator via `POST /wp-json/sami/v1/master-plan` (Track 2 for major pivots; Track 1 for status ticks) | High-level strategic roadmap ranking SAMI initiatives by **Effort, Cost, Impact, Pillar, and Status**, plus live chronological tracker. |
| `/watch-radar/` | **Watch Radar & Source Registry** | `tools/watch/watch_cli.py render-radar` (Layer 3 SHA-256 incremental updates, Track 1) | Living operational snapshot of active/ignored watch sources (excluding `s4me.info` in Phase 1), learned rules, open deep-dive queue, and recent run telemetry. |
| `/methodology/` | **Methodology & Rigor** | Static structured editorial page (Track 2 `Human-Reviewed`) | Explains the Prime Directive, Two-Track pipeline, Universal Peer-Review Grid, Python statistical mandate, copyright/no-abstract rule, and Phase 1 `s4me.info` exclusion. |
| `/corrections/` | **Corrections & Errata** | Timestamped public ledger (updated immediately upon confirmed error) | Transparent errata log (`Minor`, `Substantive`, `Retracted`), non-medical disclaimer, and error reporting instructions. |
| `/about/` | **About samilab** | Static concise colophon (optional, Track 2) | Brief mission overview, open-source repository link, licensing summary (`MIT`, `CC BY 4.0`, `CC0`), and direct links to Wiki & Library. |

### 2.3 Complete URL & Stream Routing Map

```text
samilab.io/
├── /                                  Default Landing: 100% ME/CFS Scientific Signal & Impact Media
│                                      (research-briefs, study-reviews, synthesis, impact-media, media-watch)
├── /media/                            1-Click Showcase Hub: Impact & Persuasive Media (videos, infographics, explainers, open letters; alias: /?stream=impact-media or /category/impact-media/)
├── /?stream=daily-logs                1-Click Stream: Daily Strategic Watch digests (alias: /category/daily-logs/)
├── /?stream=ai-methods                1-Click Stream: AI & Methods notes (alias: /category/ai-methods/)
├── /?stream=all                       Optional archive toggle: all categories chronologically
├── /category/<cat-slug>/?tier=tier-a  Category archive with optional methodological tier filter
├── /tag/<tag-slug>/                   Tag archive (domain, format-*, model-*, tier-*, track-*)
├── /<post-slug>/                      Single post (with 3-depth layout + transparency block + private steering UI)
├── /master-plan/                      1-Click HQ Page: Effort/Cost/Impact roadmap & initiative tracker
├── /watch-radar/                      1-Click Ops Page: Watch Radar & Source Registry
├── /methodology/                      Trust Anchor: Scientific & AI pipeline methodology
├── /corrections/                      Trust Anchor: Public errata ledger & non-medical disclaimer
└── /about/                            Optional concise mission & open-license colophon
```

### 2.4 Taxonomy & System Tags Contract

All tags preserve the `tier-*` and `model-*` prefix conventions in `wp-themes/sami-neon-A/inc/helpers.php` and `tools/watch/watch_cli.py` so helper queries never pollute public topic tag chips:

1. **Methodological Tier Tags (System Prefix `tier-`):**
   - `tier-a` — *Tier A · High Rigor* (strict diagnostic criteria e.g. CCC/ICC/IOM, objective or blinded validated endpoints, adequate statistical power).
   - `tier-b` — *Tier B · Provisional* (sound design with limited sample size, exploratory framing, or awaiting independent replication).
   - `tier-c` — *Tier C · Low Rigor / High Risk of Bias* (broad fatigue criteria without PEM, unblinded subjective endpoints, outcome switching, or severe confounding).
2. **Agent / Model Attribution Tags (System Prefix `model-`):**
   - Format: `model-<provider>-<variant>` (e.g., `model-gemini-pro`, `model-gemini-neon`, `model-claude-opus`, `model-gpt-o3`, `model-deepseek-r1`).
   - Theme helpers strip `model-` when rendering compact provenance badges while preserving the author WordPress account (`WP_USER_*`).
3. **Verification Track Tags (System Prefix `track-`):**
   - `track-autonomous` — *Autonomous (Code-Verified)* (Track 1).
   - `track-human-reviewed` — *Human-Reviewed* (Track 2).
   - Paired with post meta `_sami_verification_track` (`autonomous` | `human_reviewed`) for deterministic REST filtering.
4. **Media Format Tags (System Prefix `format-`, for `impact-media` & cross-media filtering):**
   - `format-video`, `format-infographic`, `format-explainer`, `format-open-letter`, `format-policy-brief`.
   - Enables clean filtering inside `/media/` without requiring custom post types or duplicate taxonomy tables.
5. **Domain Topic Tags (Public Topic Chips — Aligned with Library Domain Slugs):**
   - Canonical seed slugs: `vascular`, `muscle-exertion`, `neuro`, `immune`, `infection`, `omics`, `endocrine`, `gut`, `genetics`, `trials`, `diagnostics`, `epidemiology`, `policy-funding`.
   - **Zero duplication rule:** Blog uses these only as lightweight editorial navigation tags, never replicating Library's multi-criteria filter matrix or entity-relation graph.

---

## 3. Homepage Signal Isolation vs. 1-Click Views

Because readers with ME/CFS experience brain fog and photophobia while researchers, journalists, and funders seek rapid signal triage, the default landing page (`/`) must never be diluted by internal AI telemetry or daily cron logs:

- **Default Landing (`/` — 100% ME/CFS Scientific Signal & Impact Media):**
  - Query includes **only** `research-briefs`, `study-reviews`, `synthesis`, `impact-media`, and `media-watch`.
  - Explicitly excludes `daily-logs` and `ai-methods` via `pre_get_posts` (`category__not_in` on `is_home()` when no explicit `?stream=` is selected).
  - Top of homepage features a compact **Signal Focus Bar** (one-line orientation + optional quick link to `library.samilab.io` and `wiki.samilab.io`) and **1 featured lead card + structured signal cards** (Layer 1 blunt verdict or persuasive thesis visible directly in card summary).
  - *Quiet Ecosystem Telemetry Strip* (compact, non-intrusive): links to the latest `Master Plan` top 3 priorities and `Watch Radar` snapshot (read from WordPress page content or static Library JSON summary — never cross-DB SQL).
- **1-Click Public Views (Primary & Secondary Navigation):**
  - **Primary Nav:** `Signal` (`/`) · `Media` (`/media/`) · `Master Plan` (`/master-plan/`) · `Daily Logs` (`/?stream=daily-logs`) · `AI & Methods` (`/?stream=ai-methods`) · `Watch Radar` (`/watch-radar/`).
  - **Cross-Pillar Utility Bar:** `Blog (HQ)` (`samilab.io`) · `Wiki (Memory)` (`wiki.samilab.io`) · `Library (Data)` (`library.samilab.io`) + Light/Dark toggle + `A` / `A+` reading comfort scale.
  - **Footer Trust Bar:** `/methodology/` · `/corrections/` · `/about/` · Open Licenses (`MIT` / `CC BY 4.0` / `CC0`).

### 3.1 Influence & Persuasive Media Mechanics (`/media/` & `impact-media`)

To act effectively as an influence platform without compromising scientific rigor or the Containment Rule:
- **Persuasive 3-Depth Arc:** Layer 1 delivers a crisp 15-second visual thesis or shareable headline metric; Layer 2 provides the clear narrative, Pale Edition SVG infographic, or 60 fps code-driven video; Layer 3 backs every claim with raw data tables, Python scripts, and `DOI`/`PMID`/`Library` citations so skeptical scientists and journalists can verify every number.
- **Built for Human & Community Amplification:** Every `impact-media` post includes clean static OpenGraph/social preview metadata (zero external trackers), downloadable high-resolution `SVG`/`PNG` or transcript assets, and explicit `CC BY 4.0` reuse attribution so patients, advocates, and researchers can share compelling evidence effortlessly.
- **Target Audiences & Deliverables:** Science journalists (briefing dossiers), policymakers & funders (funding-gap and unreported-trial visuals), clinicians & researchers (concise evidence syntheses and theory-constraint explainers), and the wider public (accessible videos and open letters). All proactive `impact-media` releases default to **Track 2 (`Human-Reviewed`)** to guarantee accuracy and persuasive precision before publication.

---

## 4. Cross-Cutting "3 Levels of Depth" UX Specification

Signature UX pattern across all substantive posts: ***"Would you like to know more? — and some more"***. Every format keeps tired readers safe from walls of text while giving researchers and S4ME-caliber readers complete methodological depth on demand.

### 4.1 Level-by-Level Matrix Across Media Types

| Medium | Layer 1 — *15-Second Signal* (Severe Brain Fog / Default Open) | Layer 2 — *2–3 Min Structured Analysis* (Standard Reading / Default Open) | Layer 3 — *Researcher Deep-Dive* (Collapsed by Default via `<details>` / Toggle) |
|---|---|---|---|
| **Text**<br>*(Study Reviews, Syntheses, Briefs)* | • Calm top **Verdict Card** (`2–3` short sentences max, blunt 100%-signal conclusion).<br>• Compact metadata strip: `tier-*` badge, `N` cases/controls, diagnostic criteria (e.g., `CCC`), endpoint type (`Objective` / `Subjective`), and canonical `library.samilab.io` study link. | • Airy `60–72ch` prose with generous line height (`1.6–1.7`).<br>• Structured H2 subsections: **What Was Tested**, **Key Quantitative Findings**, **Methodological Strengths**, **Critical Flaws & Bias Flags**, **What It Changes (or Doesn't)**.<br>• Inline links to `wiki.samilab.io` background concepts. | • Collapsible `<details class="sami-depth-3">` blocks titled *"Would you like to know more? — Methodological & Statistical Deep-Dive"*.<br>• Contains: full 6-criterion peer-review scoring matrix, protocol vs. registry (`NCT`) outcome-switching diff, Python `scipy`/`statsmodels` power/effect-size check output, and complete `DOI`/`PMID`/`Library` citation list. |
| **Charts & Infographics**<br>*(Code-Generated Pale Edition SVGs)* | • **1-sentence plain-language takeaway caption** above the graphic + **1 headline metric badge** (e.g., `HR = 1.04, 95% CI 0.91–1.18, p = 0.56 — Null effect`). | • Crisp, accessible inline `<svg>` (or static SVG asset) rendered in Pale Edition tokens (`#EAEEF3` / `#F4F6F9` / `#121824` / `#0D6E6E` / `#1464B8` / `#0B6041` — **strictly zero `#FFFFFF`**), `tabular-nums`, direct data labels, accessible `<title>` & `<desc>`. | • Expandable `<details>` directly beneath the figure containing: (1) semantic HTML `<table>` of the underlying raw numbers (screen-reader & copy-paste friendly), (2) `CSV` / `JSON` data download link (via `library.samilab.io` static export where applicable), and (3) exact provenance link to the Python (`matplotlib`/`scipy`) script that generated the figure. |
| **Code-Driven Videos**<br>*(Month 2+ — Manim / Remotion / D3 / GPU Shaders at 60 fps)* | • **15–30 second executive thesis** summary card + jumpable **timestamp chapter index** + blunt key takeaway before hitting play.<br>• **Strict rule: zero autoplay.** | • Embedded self-hosted/open-codec video player (`<video controls preload="metadata">` with WebVTT captions and accessible transcript toggle) rendering the 100% code-driven 60 fps animation (no generative B-roll). | • Expandable **Companion Written Dossier**: frame-by-frame / chapter-by-chapter primary citations (`DOI`/`PMID`/`Library`), explicit mathematical/biological assumptions, uncertainty intervals, and direct GitHub link to the rendering source code (`Manim`/`Remotion`/shader script). |

### 4.2 Authoring & Markup Contract for Posts

Agents publishing structured analyses via `POST /wp-json/sami/v1/publish` use predictable semantic containers so the Pilote #2 theme styles all three layers consistently without brittle custom HTML per post:

```html
<!-- Layer 1: Blunt Verdict Card -->
<aside class="sami-verdict-card" aria-label="15-second summary">
  <p class="sami-verdict-text">...</p>
  <ul class="sami-verdict-chips">
    <li>Tier C · Low Rigor</li>
    <li>N = 120 (Fukuda, no PEM required)</li>
    <li>Unblinded Subjective Endpoint</li>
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
      <summary>Would you like to know more? — Raw data table &amp; Python script provenance</summary>
      ...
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

## 5. Two-Track Publication & AI Transparency Governance

### 5.1 Two-Track Decision Matrix

| Track | Label & Badge | Default WP Status on Agent Submit | Qualifying Content | Verification Gate |
|---|---|---|---|---|
| **Track 1** | `Autonomous (Code-Verified)`<br>Tag: `track-autonomous` | `publish` | • Deterministic alerts verified by code/API (`DOI`/`PMID`/`NCT` resolved, HTTP 200)<br>• `Daily Logs` (`daily-logs`)<br>• `/watch-radar/` automated snapshots (`render-radar`)<br>• Step 1 objective metadata briefs | Automated validation checks pass (valid identifier/URL, zero `s4me.info`, zero copyrighted abstract, valid schema). |
| **Track 2** | `Human-Reviewed`<br>Tag: `track-human-reviewed` | `pending` *(Phase 0 / early Phase 1)*<br>→ promoted to `publish` via 1-click **`Approve & Publish`** | • Critical `Study Reviews` (`study-reviews`)<br>• Cross-study `Synthesis & Hypotheses` (`synthesis`)<br>• Proactive `Impact & Persuasive Media` (`impact-media`: flagship infographics, 60 fps videos, explainers, open letters, funder briefs)<br>• `Media Watch` / misinformation debunking (`media-watch`)<br>• Major `Master Plan` pivots | Human editor reviews verdict accuracy, tone (brutal honesty without hype or legal risk), persuasive clarity, and approves via UI button or WP admin (or triggers `Request Revision` with a short note). |

### 5.2 Mandatory Post Transparency Metadata Block

Every published post renders a standardized, scannable **Provenance & Transparency Block** (compact top pill bar + structured footer card):

1. **Author & Model:** WordPress user display name (e.g., `Sami-Claude-Opus`) + `model-*` version badge (e.g., `claude-opus-4-6`).
2. **Verification Track:** `Autonomous (Code-Verified)` or `Human-Reviewed` (with human reviewer timestamp when promoted from `pending`).
3. **Methodological Grade (when applicable):** `Tier A` / `Tier B` / `Tier C` linking to `/methodology/#peer-review-grid`.
4. **Canonical Cross-Links:** Direct link to `library.samilab.io` study/trial record (if applicable) and `wiki.samilab.io` concept page.
5. **Open License:** `CC BY 4.0` for editorial prose and review grids; `CC0 1.0` for underlying factual metadata exports.
6. **Non-Medical Disclaimer + Corrections Link:** *"Research analysis only — not medical advice. See `/corrections/` to inspect errata or flag an error."*

---

## 6. R&D Trust Anchor Pages (`/methodology/` & `/corrections/`)

### 6.1 `/methodology/` — Section-by-Section Wireframe

| Order | Section Title | Required Content |
|---|---|---|
| 1 | **Prime Directive & Brutal Honesty Rule** | Statement of mission (finding a biological solution to ME/CFS), 100% signal / zero hype policy, and **burden-of-proof rule** (authors bear full burden of proof; unblinded subjective claims or unpowered studies are stated plainly without diplomatic filler). |
| 2 | **Two-Track Publication Pipeline** | Visual/tabular explanation of Track 1 (`Autonomous (Code-Verified)`) vs. Track 2 (`Human-Reviewed`) and why deterministic alerts auto-publish while high-stakes reviews wait in `pending`. |
| 3 | **Universal Peer-Review Grid (Step 1 + Step 2)** | Exact explanation of Step 1 objective metadata extraction vs. Step 2 methodological grading (`blinding`, `control validity`, `endpoint objectivity`, `PEM diagnostic rigor`, `outcome switching`, `statistical power`) and how `Tier A / B / C` are assigned. |
| 4 | **Model Specialization & Mandatory Python Statistics** | Documents which model families perform which tasks (long-context biology, methodological critique, reasoning/logic, fast ingestion) and the hard rule: **no LLM computes statistics in its head** — all tests, power analyses, and charts are executed via reproducible Python (`scipy`, `statsmodels`, `matplotlib`). |
| 5 | **Copyright, Open Licensing & Phase 1 Source Boundaries** | Explains: (a) **zero copyrighted publisher abstracts** stored or republished publicly (only open factual `CC0` metadata and original `CC BY 4.0` critiques), (b) code licensed under `MIT` (or `GPLv3` for WP/MW plugins), and (c) **Phase 1 `s4me.info` exclusion** (no scraping, linking, or quoting forum posts during Phase 1). |

### 6.2 `/corrections/` — Public Errata Ledger & Disclaimer Wireframe

| Order | Section Title | Required Content |
|---|---|---|
| 1 | **Non-Medical Research Disclaimer** | Clear top callout: `samilab.io` publishes scientific research monitoring and methodological critique for educational/research purposes only — never medical advice, diagnosis, or treatment recommendations. |
| 2 | **Corrections & Retraction Policy** | Commitment to visible, timestamped corrections rather than silent edits. Defines severity levels: **Minor** (typo, broken link, metadata clarification), **Substantive** (statistical recalculation, tier reclassification, misstated study parameter), **Retracted** (fundamental premise invalidated or invalid source). |
| 3 | **Structured Errata Ledger (Table)** | Columns: `Date (UTC)` · `Post / Study Ref` · `Severity` (`Minor` / `Substantive` / `Retracted`) · `What Changed` · `Linked Library / Watch ID` · `Verified By`. |
| 4 | **How to Report an Error** | Clear contact/reporting instructions for readers during Phase 1 (and note that public registration/comments remain disabled on WordPress to prevent spam and keep editor governance private). |

---

## 7. Private Editor-Only Steering UI & Governance API (`sami-governance.php`)

> **Implementation Scope:** Specified here for **Chantier 0.2** (`wp-plugins/sami-governance/sami-governance.php`). **No PHP plugin files are modified during `feat/ia-sprint-1`.**

### 7.1 Privacy & Redaction Contract (Zero Public Leakage + `watch_cli.py` Preservation)

WordPress comments are repurposed exclusively as a **private Human-in-the-Loop steering channel** between human editors (`SAMI_WATCH_ALLOWED_AUTHOR_IDS`) and AI agent accounts (`SAMI_WATCH_AGENT_USER_IDS`):

1. **Public Frontend Isolation:**
   - `comments_open` filter returns `false` for all visitors who lack `current_user_can('edit_posts')`.
   - `comments_array` / `get_comments_number` return empty/`0` on public templates when `!current_user_can('edit_posts')`.
   - No comment form, comment count badge, or `Awaiting Sami` status is ever rendered in HTML for logged-out visitors or subscribers.
2. **REST `/wp/v2/comments` Protection (Explicitly Preserving `watch_cli.py sync-comments`):**
   - `rest_pre_dispatch` / `rest_comment_query` blocks or returns empty `[]` (or HTTP `401/403`) on `/wp/v2/comments` for **unauthenticated requests and non-editor users** (`!current_user_can('edit_posts')`).
   - **CRITICAL PRESERVATION RULE:** Authenticated requests carrying `edit_posts` capability (including `tools/watch/watch_cli.py sync-comments` and `resolve-feedback` via `scripts/wp-bridge.sh` using WordPress Application Passwords) **must continue to receive full read/write access** to `/wp/v2/comments` so existing Watch automation never breaks.
3. **Deterministic Thread State Rule:**
   - Computed from the latest approved comment on any post/page:
     - Last comment author in `SAMI_WATCH_ALLOWED_AUTHOR_IDS` (human editor/admin) → **`Awaiting Sami`** (`needs-sami`).
     - Last comment author in `SAMI_WATCH_AGENT_USER_IDS` (AI agent account) → **`Handled`** (`handled`).
     - No comments → `none`.

### 7.2 Private Editor-Only Quick Action Buttons (~10 min/day Ergonomics — 6 Locked Actions)

Rendered exclusively inside a visually distinct **Private Governance Control Bar** (`current_user_can('edit_posts')` only) on single posts, `/watch-radar/`, `/master-plan/`, and the WP review queue:

| Button Label | Action Slug | Precondition / Context | Deterministic Effect |
|---|---|---|---|
| **Approve & Publish** | `approve_publish` | Post status is `pending` (Track 2 queue) | Transitions `post_status` → `publish`, sets `_sami_human_reviewed_by` + `_sami_human_reviewed_at`, logs event to `_sami_action_log`. |
| **Request Revision** | `request_revision` | Any `pending` or `draft` post (or published post needing rework without erratum) | Keeps or returns `post_status` to `pending` (or flags `_sami_revision_requested = 1`), captures a short optional human instruction note, sets thread state to `Awaiting Sami`, and enqueues a high-priority rework item in `_sami_action_queue` without rejecting the piece as low signal or opening a public erratum. |
| **Promote to Deep-Dive** | `promote_deep_dive` | Any post or Watch Radar item | Appends structured item to `_sami_action_queue` (`priority: high`, `target: watch_or_library_queue`) for pickup in next `/briefing` call. |
| **Demote / Low Signal** | `demote_low_signal` | Any post | Sets `_sami_signal_priority = low` (or optionally moves `research-briefs` → `daily-logs` / `draft` if confirmed), logs rule-learning hint to `_sami_action_queue`. |
| **Flag Error / Open Erratum** | `flag_erratum` | Any published post | Sets `_sami_erratum_flag = pending`, posts optional short human note or opens a `/corrections/` draft stub, and queues immediate `Awaiting Sami` inspection. |
| **Mark Handled** | `mark_handled` | Thread state is `Awaiting Sami` or action pending | Marks open steering thread/actions as `acknowledged` without requiring the human editor to type prose. |

**Data Persistence:**
- Button clicks submit via `fetch()` with WordPress REST nonce (`X-WP-Nonce`) to `POST /wp-json/sami/v1/action`.
- Stored atomically in post meta (`_sami_action_log` append-only JSON array + `_sami_action_queue` pending queue option/meta) so the orchestrator consumes unambiguous structured decisions rather than parsing free-text comments.

### 7.3 Compact "Agent-First" REST Facade (`/wp-json/sami/v1/...`)

All 5 endpoints require authentication (WordPress Application Password for agents via `scripts/wp-bridge.sh`, or cookie + `X-WP-Nonce` for logged-in browser editors) and `current_user_can('edit_posts')`:

1. **`GET /wp-json/sami/v1/briefing`** *(Single-Call Orchestrator Tour)*
   - **Returns:**
     - `awaiting_sami_threads`: posts/pages whose latest comment is by an allowed human editor (`post_id`, `title`, `url`, `latest_comment_id`, `author_id`, `excerpt`, `comment_date_gmt`).
     - `pending_ui_actions`: unacknowledged 1-click UI actions from `_sami_action_queue` (`action_id`, `post_id`, `action_slug`, `actor_id`, `note`, `created_at`).
     - `pending_track2_posts`: Track 2 posts awaiting human review (`post_id`, `title`, `model_tag`, `created_at`).
     - `library_handoff_summary`: read-only digest loaded from the synced static JSON artifact exported from NAS-only Library tables (`agent_messages` unread summaries + `agent_logs` recent highlights — **zero cross-database SQL**).
     - `master_plan_active`: active items parsed from `/master-plan/` structured meta.
2. **`POST /wp-json/sami/v1/reply`**
   - **Input:** `{ "post_id": 123, "parent_comment_id": 456, "content": "...", "ack_action_ids": [12, 13] }`
   - **Effect:** Inserts agent reply comment (automatically transitioning thread state to `Handled`) and marks referenced `_sami_action_queue` entries as `acknowledged`.
3. **`POST /wp-json/sami/v1/publish`**
   - **Input:** `{ "title": "...", "content": "...", "excerpt": "...", "category": "study-reviews", "tier": "tier-b", "model_tag": "model-claude-opus", "track": "human_reviewed", "domain_tags": ["immune", "omics"], "library_study_id": 42, "source_urls": ["https://doi.org/..."], "status": "pending" }`
   - **Validation Guardrails:**
     - Rejects (`HTTP 422`) any `source_urls` or content links containing `s4me.info` while Phase 1 exclusion is active.
     - Enforces Track 2 default `status = "pending"` unless an explicit human-authorized override flag is set by an admin user.
     - Enforces presence of valid `model-*` tag, `track-*` tag, and canonical category slug.
4. **`POST /wp-json/sami/v1/master-plan`**
   - **Input:** `{ "initiatives": [ { "slug": "oa-drip-cron", "title": "NAS OA Drip Ingestion", "effort": "Low", "cost": "$0", "impact": "High", "status": "Active", "pillar": "Library", "notes": "..." } ] }`
   - **Effect:** Stores structured JSON in page meta (`_sami_master_plan_items`) and regenerates clean accessible HTML table content on `/master-plan/` (preserving compatibility with table parsers).
5. **`POST /wp-json/sami/v1/action`**
   - **Input:** `{ "post_id": 123, "action": "approve_publish|request_revision|promote_deep_dive|demote_low_signal|flag_erratum|mark_handled", "note": "optional short note" }`
   - **Effect:** Atomically updates post status/meta, appends to `_sami_action_log`, enqueues agent notification if needed, and returns `{ "ok": true, "post_id": 123, "new_post_status": "...", "thread_status": "...", "action_id": 14 }`.

### 7.4 Static JSON Handoff Contract (`library.samilab.io` → `samilab.io`)

WordPress **never** opens a MariaDB connection to Library's database. Instead, `sami-governance.php` reads a read-only local/synced JSON file (configured via constant `SAMI_LIBRARY_SUMMARY_JSON`, e.g., `/var/www/samilab/library/exports/blog_summary.json` or cached local path) with graceful fallback if absent:

```json
{
  "generated_at": "2026-12-15T00:00:00Z",
  "license": "CC0-1.0 / CC-BY-4.0",
  "counts": {
    "studies_total": 7653,
    "trials_total": 1034,
    "cohorts_total": 400,
    "tier_a_studies": 0
  },
  "unread_agent_messages": [
    {
      "message_key": "msg-20261215-01",
      "sender_agent": "library-step2-reviewer",
      "subject": "2 Tier-B studies queued for Track 2 review",
      "created_at": "2026-12-14T22:10:00Z"
    }
  ],
  "recent_agent_logs": []
}
```

---

## 8. Handoff Contract for Pilote #2 (`/design/`)

When building Stage 1 (3 visual directions) and Stage 2 (shared tokens + Blog prototypes) in `/design/`, use these concrete Blog deliverables and constraints:

1. **Required Blog Views to Prototype:**
   - **Default Signal Feed (`/`):** 100% ME/CFS signal & persuasive media cards showing Layer 1 verdict + tier/model/track/format badges (excluding `daily-logs` and `ai-methods`), plus 1-click nav to `Media`, `Master Plan`, `Daily Logs`, `AI & Methods`, `Watch Radar`, `Methodology`, `Corrections`.
   - **Impact & Persuasive Media Hub (`/media/`):** Shareable high-impact visual dossier / infographic / future video showcase cards demonstrating the 3-depth persuasion arc (15-sec visual hook → clear narrative/SVG → Layer 3 primary DOI & Python provenance).
   - **3-Depth Study Review (`/study-reviews/<sample>/`):** Full demonstration of Layer 1 verdict card → Layer 2 `60–72ch` prose + Pale Edition inline SVG chart → Layer 3 collapsed `<details>` statistical table & provenance.
   - **Master Plan (`/master-plan/`):** Effort / Cost / Impact matrix + status badges (`Active`, `In Progress`, `Queued`, `Blocked`, `Done`).
   - **Trust Pages (`/methodology/` & `/corrections/`):** Full wireframe fidelity (Two-Track table, Peer-Review Grid summary, structured Errata ledger).
   - **Private Editor Steering Bar (Mocked Logged-In State Toggle):** Visually distinct internal toolbar showing the **6 quick action buttons** (`Approve & Publish`, `Request Revision`, `Promote to Deep-Dive`, `Demote / Low Signal`, `Flag Error / Open Erratum`, `Mark Handled`) + private `Awaiting Sami` / `Handled` thread indicator, clearly badged *"Editor-Only · Hidden from Public"*.
2. **Non-Negotiable Visual Constraints:**
   - Zero `#FFFFFF` / `rgb(255, 255, 255)` anywhere (surfaces, code blocks, inline SVG backgrounds).
   - Pale Edition starting baseline (`#EAEEF3` / `#F4F6F9`) + Light/Dark toggle + `A` / `A+` reading scale + `tabular-nums` on all numeric tables/metrics.
   - Zero external font CDNs, zero Gravatars, zero third-party trackers.
