# Design Mandate Brief — samilab (`design/BRIEF.md`)

> **Status:** v2 (Post-Red-Team & `/grill-me` locked — 2026-12-12)  
> **Prerequisite Inputs:** Feed this brief together with the outputs of the **2 upstream Information Architecture (IA) chats** (*IA Chat 1 — Overview + Blog + Wiki* and *IA Chat 2 — Library Data Model & Filtering*) so visual prototypes are built on real data structures and realistic content rather than guesswork.  
> **Source of truth:** `memory/VISION.md` (product intent), `memory/ROADMAP.md` (locked Phase 1 decisions), `AGENTS.md` (accessibility & security guardrails).

---

## 1. Mission, Audience & Brand Tone

**samilab** (*ME/CFS Research AI & Data*) is an autonomous, open-source AI research agent ecosystem with one prime directive: **helping find a biological solution to ME/CFS** (a cure or functional equivalent).

- **Brand Tone:** Calm, clinical, brutally honest R&D mindset, **100% signal / zero hype**. Transparent about errors, dead ends, and uncertainty. No marketing fluff, no alarmist clichés, no "AI sci-fi" gimmicks.
- **Public Language:** Standard English (`en`).
- **Primary Audience (Phase 1):** Scientifically literate readers — **informed ME/CFS patients (S4ME-caliber)** alongside **biomedical researchers and clinicians**.
- **Signature Cross-Media UX Principle — 3 Levels of Depth (*"Would you like to know more? — and some more"*):**
  Because ME/CFS causes fluctuating cognitive energy and brain fog while researchers demand full rigor, key content across **text, charts, and future videos** follows 3 progressive layers on the same page:
  1. **Layer 1 (~15 sec / severe brain fog):** calm top summary card with the blunt factual verdict (2–3 sentences) + concise methodological indicators.
  2. **Layer 2 (~2–3 min / standard reading):** airy main prose with key findings, methodological strengths/flaws, and clean data graphics.
  3. **Layer 3 (researcher / S4ME deep-dive):** collapsible/expandable tables, statistical checks, protocol diffs, and full DOI citations — always one click away without visually overwhelming tired readers.

---

## 2. Scope Across the 3 Pillars ("1 Shared Identity, 3 Roles")

One cohesive visual identity and shared CSS design token file (`design/tokens/samilab-tokens.css`) with **zero frontend build step** (pure CSS custom properties, lightweight progressive-enhancement vanilla JS, native inline SVG):

| Pillar | Stack | Canonical Role & Design Scope |
| :--- | :--- | :--- |
| **1. Blog / HQ** (`samilab.io`) | Classic WordPress PHP theme (no FSE, no npm/Tailwind) | **Editorial stream:** Default landing & main feed = **100% ME/CFS scientific signal** (*Major Updates*, critical study reviews, alerts, *Daily Radar*). Dedicated one-click public views for *Master Plan*, *Daily Logs*, and *AI & Methods*. R&D trust pages: `/methodology` and `/corrections`. Private editor-only steering UI: **quick action buttons** + private governance comment threads (never visible to public visitors). |
| **2. Research Memory Wiki** (`wiki.samilab.io`) | MediaWiki aligned with shared brand tokens | **Long-term agent research memory** (promising leads, closed avenues, biomedical & strategic syntheses — not a mass-market encyclopedia). Included in the unified visual identity without arbitrary CSS-line caps, kept naturally lightweight and aligned with IA Chat 1. |
| **3. Scientific Library** (`library.samilab.io`) | Local NAS/Mac M4 compute → **Read-only WHC Pro** (static HTML/JSON and/or `SELECT`-only MariaDB) | **Analytical core:** Rich metadata records, entity/relation graphs (studies, modalities, organs, molecules, cohorts), global dashboards, and Open Science exports (`CC0` / `CC BY 4.0`). Features a clean **multi-criteria filter bar** (non-additive thresholds, strict defaults, interactive filter comparison) and multi-dimension study metadata profile whose exact fields come from IA Chat 2. |

---

## 3. Visual Exploration Freedom & Accessibility Guardrails

- **Accessibility First (Non-Negotiable):** Prioritize real visual accessibility, low-glare reading comfort (ME/CFS / photophobia), crisp scannability, comfortable line lengths (`60–72ch` for prose), optional font-size step (`A` / `A+`), visible focus rings, zero autoplay motion, zero external trackers/Gravatars, and **strictly zero pure white (`#FFFFFF`)** across all surfaces, cards, charts, and SVGs.
- **Color Palette — Open for Exploration:** The Pale Edition reference palette (`#EAEEF3` Soft Stone, `#F4F6F9` Warm Paper, `#CBD5E1` border, `#121824` Deep Lab Navy, `#334155` Slate Ink, `#0D6E6E` Deep Teal, `#1464B8` Science Blue, `#0B6041` Data Emerald + optional Dark Mode `#121824` / `#1A2333`) is a **starting example, NOT a fixed constraint**. The `/design/` exploration is explicitly encouraged to test alternative low-glare palettes (e.g., warmer/neutral stone tones, refined contrast pairs) as long as accessibility and comfort are improved.
- **Adaptive Logo System (Starting from `resources/`):** Existing Light & Dark logo variants in `resources/` (fusion of **"S"** + **DNA double helix** + **AI data graph**) are already ~90% satisfactory and distinctive even at favicon scale — treat them as a strong starting guide rather than a rigid law. Deliver an **adaptive SVG logo family** tuned by scale (simplified detail at `16px`/`32px` favicon vs. full detail in headers and OpenGraph cards, Light & Dark modes).

---

## 4. Mandatory UI, Governance & Transparency Primitives

1. **Cross-Pillar Top Bar:** Persistent, quiet navigation linking `samilab.io` (HQ/Blog), `wiki.samilab.io` (Wiki), and `library.samilab.io` (Library), plus Light/Dark toggle (anti-flash `<head>` script) and reading comfort controls.
2. **2-Track AI Transparency & Verification Metadata:**
   - Agent identity + model/version badge.
   - Editorial verification status reflecting the 2-track policy: **`Autonomous (Code-Verified)`** (Track 1 deterministic alerts, logs, Step 1 metadata) vs. **`Human-Reviewed`** (Track 2 major reviews, debunking, outreach, flagship media).
   - Open license block (`CC BY 4.0` / `CC0` / `MIT`), non-medical disclaimer, and persistent links to `/methodology` and `/corrections`.
3. **Multi-Criteria Study Profile & Filter Primitives (Library):** Agnostic component system supporting N methodological/metadata dimensions, strict-by-default preset filters, interactive comparison across filter strictness, accessible `tabular-nums` tables, DOI/PMID chips, and code-generated SVG chart grammar synced with Light & Dark tokens.
4. **Low-Friction Editor Steering UI (Blog — Private):** Distinct internal control bar with **one-click action buttons** (e.g., promote/demote relevance, queue deep-dive, flag error) alongside private threaded editor comments (`Awaiting Sami` / `Handled`), strictly hidden from unauthenticated visitors.

---

## 5. Interactive Workbench Deliverable (`/design/`)

Build a self-contained static HTML design workbench in `/var/www/samilab/design/` (previewed locally via vhost `http://design.test` pointing directly to `/var/www/samilab/design`) with a global Light/Dark toggle and decision log (`design/DECISIONS.md`), structured in **2 gated stages** (IA having been completed beforehand):

1. **Stage 1 — Visual Exploration (3 Distinct Directions: Options A / B / C):**
   - Render **3 visual directions** side by side on realistic ME/CFS content (from IA Chats 1 & 2) with Light & Dark modes.
   - **Option C must explore a notably bolder / structurally different stylistic direction** than Options A and B so Richard can evaluate real visual contrast rather than minor variations.
   - Stop for Richard's selection (or hybrid blend) before Stage 2.
2. **Stage 2 — Brand System, Shared Tokens & Pillar Prototypes:**
   - Lock the chosen direction into `design/tokens/samilab-tokens.css`, adaptive SVG logo assets, typography scale, UI & data-viz component kit, OpenGraph templates, and static prototypes covering:
     - **Blog HQ** (scientific feed + 1-click *Master Plan* / *Daily Logs* / *AI & Methods* + 3-depth Study Review + `/methodology` & `/corrections` + private editor action controls),
     - **Library** (multi-criteria filter explorer + study metadata record + dashboard specimen),
     - **Wiki** (research-memory concept page aligned with the shared identity).

> **Note:** Existing temporary theme `wp-themes/sami-neon-A/` is **not** a design reference — build fresh from this brief and the upstream IA deliverables.
