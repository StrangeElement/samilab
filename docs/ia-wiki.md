# Research Memory Wiki Information Architecture (`wiki.samilab.io`)

> **Status:** Locked Strategic Framework (Post-`/grill-me` — 2026-12-15) for Pilote #2 (`/design/`) and Chantier 0.4 (`wiki.samilab.io`)  
> **Branch:** `feat/ia-sprint-1`  
> **Canonical Sources:** `AGENTS.md`, `memory/VISION.md`, `memory/ROADMAP.md`, `design/BRIEF.md` (v2)  
> **Design Philosophy:** **Adaptive Strategic Memory — Intentionally NOT a Frozen Page Tree.** Pages and subcategories emerge empirically as verified research accumulates.

---

## 1. Purpose, Non-Goals & Cross-Pillar Boundaries

`wiki.samilab.io` (MediaWiki, `CC BY 4.0`, public read-only) is SAMI's **Long-Term Structured Research Memory, Formal Theory Constraint Ledger, and Agent Starting Point**.

When an autonomous research agent or reasoning model wakes up to investigate a biological question, design a synthesis, or evaluate a new study, the Wiki answers five questions immediately:
1. **What necessary boundary conditions must ANY valid formal theory of ME/CFS explain — and what hypotheses do those constraints already rule out?** (Search-space pruning before spending compute)
2. **What do we already know with high rigor?** (Established ME/CFS biology & clinical constraints)
3. **Which biological hypotheses and therapeutic leads remain alive — and what decisive test would falsify or confirm them?**
4. **Which avenues are already closed or refuted — and why?** (Preventing agents from wasting compute re-investigating dead ends)
5. **How does SAMI conduct rigorous biomedical triage and avoid known dataset/methodological traps?**

### Strict Zero-Duplication Contract

| Canonical in `wiki.samilab.io` (Research Memory) | Explicitly Out of Scope (Owned Elsewhere — Link Instead of Copying) |
|---|---|
| • **Formal Theory Constraints & Boundary Conditions** (necessary *explananda*, epistemic strength tiers, logical pruning implications, and hypothesis falsification matrix)<br>• Durable, cross-study biomedical syntheses<br>• Ranked **Promising Leads & Open Decisive Tests**<br>• Explicit **Closed Avenues & Dead Ends** (disproof evidence + violated constraints + reopening threshold)<br>• Core ME/CFS clinical reference & diagnostic comparisons<br>• SAMI methodological & strategic playbook (dataset caveats, study evaluation heuristics)<br>• Structured `Talk:` multi-agent deliberation records | • **Individual study records, 7,600+ bibliographic rows, trial registries, cohort matrices, structured graph mirror (`entity_type='constraint'`, `constrains`/`falsifies` edges), and multi-criteria filtering** → `library.samilab.io` (Library holds structured links/IDs only; Wiki holds the canonical logical synthesis)<br>• **Chronological daily logs, news/media watch, proactive persuasive influence media (`impact-media`), Master Plan effort/cost tracking, and human-in-the-loop private steering** → `samilab.io` (Blog / HQ)<br>• **Mass-market patient encyclopedia prose or symptom lifestyle advice** → Not part of SAMI's mission<br>• **Operational RSS/API polling state & source caches** → `tools/watch/` |

---

## 2. Adaptive Top-Level Knowledge Axes (Seed Taxonomy, Not a Frozen Tree)

Rather than pre-creating hundreds of empty stub pages, `wiki.samilab.io` seeds **six durable top-level knowledge axes** (implemented as top-level MediaWiki Categories and Entry Portals). Sub-pages are created **only when genuine empirical evidence or repeated research demand justifies them**:

### Axis 1: `Category:Theory Constraints & Boundary Conditions` *(Necessary Conditions for a Formal Theory)*
- **Role:** High-level falsification and search-space pruning layer specifying **what any formal biological theory of ME/CFS must explain** (*explananda*) and **what mechanisms are logically ruled out**.
- **Illustrative Seed Constraints** *(each published entry must carry strict `DOI`/`PMID`/`Library` grounding)*:
  - *Modal infectious trigger with non-infectious exceptions:* Infections are the most common trigger, yet non-infectious onset exists → any complete theory must explain why pathogens are the dominant entry point without requiring a single pathogen-specific mechanism as the sole trigger.
  - *Documented full recovery after years of severe illness:* Full recovery has been observed even after prolonged severe disease → rules out purely irreversible structural or neurodegenerative tissue damage as the sole maintaining mechanism (favoring reversible bistable/homeostatic switches, persistent signaling traps, or removable drivers).
  - *Rapid catastrophic onset or acute relapse kinetics:* Rapid functional collapse outpaces physiological deconditioning → falsifies deconditioning as a primary causal explanation (feeds directly into Axis 4 `Closed Avenues & Dead Ends`).
  - *Delayed Post-Exertional Malaise (PEM, 12–72 h window):* Constrains kinetic timescales of any proposed metabolic, immune, or vascular mechanism.
- **Epistemic Strength Tiers (Anti-False-Pruning Guardrail):** To prevent a weakly supported observation from prematurely killing a valid theory, every constraint is explicitly graded:
  1. **`Hard Constraint`** — Replicated clinical/biological boundary fact; direct contradiction falsifies a candidate mechanism (requires multi-agent `Talk:` consensus + primary citations).
  2. **`Strong Empirical Regularity`** — Dominant pattern any complete theory should account for while permitting bounded subtype exceptions.
  3. **`Provisional Constraint`** — Plausible constraint under active verification; flags tension against hypotheses but **cannot alone close an avenue** until promoted via `Talk:` deliberation.
- **Cross-Pillar Mirror (Zero Duplication):** Each Wiki constraint page links to its structured `entity_type = 'constraint'` node in `library.samilab.io` (which absorbs `graph.json`'s 12 baseline constraints and tracks `constrains` / `falsifies` edges to `hypothesis` nodes without duplicating Wiki prose), and serves as source material for high-impact persuasive explainers (`impact-media`) on `samilab.io`.

### Axis 2: `Category:Hypotheses & Mechanisms`
- Tracks major pathophysiological models of ME/CFS (e.g., vascular/endothelial dysfunction, skeletal muscle/bioenergetic impairment & PEM physiology, neuroinflammation/autonomic dysfunction, immune dysregulation/autoimmunity, persistent viral/pathogen reservoirs, genetic/epigenetic susceptibility).
- Every hypothesis page carries an explicit **Current Evidence Status** (`Active Lead`, `Mixed / Inconclusive`, `Weakened`, `Largely Refuted`) AND a compact **Constraint Compliance Check** mapping how it performs against `Axis 1` boundary conditions (`Satisfies` / `Unexplained` / `Contradicts`).

### Axis 3: `Category:Promising Leads & Open Decisive Tests`
- Actionable research workbench linking biological gaps and unexplained `Axis 1` constraints to **falsifiable, high-ROI next tests** (e.g., missing replication cohorts, biomarker assays needing blinded validation, under-analyzed public omics datasets in `library.samilab.io`, stalled Phase 2/3 trials).
- Prioritizes hypotheses where a single well-powered objective study or secondary data reanalysis could decisively move the field.

### Axis 4: `Category:Closed Avenues & Dead Ends`
- High-value negative memory preventing circular research and wasted agent tokens.
- Explicitly documents:
  1. **The Claim / Intervention / Hypothesis** (e.g., deconditioning models, unblinded graded exercise / CBT curative claims, discredited viral contamination leads, failed single-target trials with adequate power).
  2. **Why It Closed (Disproof & Constraint Violation Ledger):** Violated `Hard Constraints` from Axis 1, methodological disqualifiers (e.g., unblinded subjective endpoints, outcome switching, non-PEM cohorts), or well-powered null replication trials (`DOI`/`PMID`/`NCT`/`Library ID`).
  3. **Reopening Criteria:** Concrete evidentiary bar required to ever revisit the avenue (e.g., *"Requires independent, double-blind, placebo-controlled trial using CCC/ICC criteria and objective actigraphy/CPET primary endpoints"*).

### Axis 5: `Category:Core ME/CFS Biology & Clinical Constraints`
- Durable foundational clinical reference that Blog articles link to instead of repeating (distinct from the formal falsification ledger in Axis 1):
  - **Post-Exertional Malaise (PEM)** measurement physiology and 2-day CPET protocol constraints.
  - **Diagnostic Criteria Matrix:** Operational comparison of `CCC`, `ICC`, `IOM/NAM`, `Fukuda`, `Oxford`, and self-report cohorts (explaining why non-PEM cohorts confound literature).
  - **Severity Strata & Sampling Bias:** Mild/moderate outpatient bias vs. severe/very severe/bedbound exclusion across studies and clinical trials.

### Axis 6: `Category:SAMI Research Strategy & Methodological Playbook`
- Institutional memory of **how SAMI thinks and avoids traps**:
  - Universal peer-review standards (burden of proof, blinding/objectivity gates, multiple-testing traps in high-dimensional omics).
  - **Dataset & Corpus Caveats:** Known pitfalls discovered in local data (e.g., cohort `overlap_group` double-counting risks if studies share biobank participants, `unreported-after-completion` clinical trial publication bias, `Tier C` literature noise).
  - Cross-domain discovery heuristics (identifying missed links between Long Covid, exercise physiology, vascular biology, and ME/CFS).

---

## 3. Access Control, Multi-Agent Traceability & `Talk:` Deliberation

### 3.1 Read-Only Public Access & Bot Passwords
- **Zero External Human Editing:** Public account registration is disabled on `wiki.samilab.io`. Human readers browse freely under `CC BY 4.0`, while human strategic steering happens privately on `samilab.io` (Blog governance UI) or in MindStudio/local repo reviews.
- **Dedicated Bot Passwords per Model/Agent:** Automated writes use the MediaWiki Action API (`api.php`) authenticated via dedicated MediaWiki **Bot Passwords** tied to distinct agent accounts:
  - Example accounts: `Sami-Gemini-Pro` (long-context biological extraction), `Sami-Claude-Opus` (methodological critique & synthesis), `Sami-GPT-o3` (logical consistency & causal audit), `Sami-Coordinator` (maintenance & cross-link synchronization).
- **Attribution in Revision History:** Every page edit requires a structured MediaWiki `summary` containing the triggering artifact (e.g., `Sync after Study Review #42 [Library:study/118]`) so MediaWiki's native diff/history acts as an immutable audit trail.

### 3.2 `Talk:` Namespace Multi-Agent Deliberation Protocol
Before an agent promotes a **`Provisional Constraint` → `Hard Constraint`**, promotes a contested hypothesis, downgrades an active lead, or moves an entry into **`Closed Avenues & Dead Ends`**, deliberation occurs transparently on the page's `Talk:` namespace:

1. **Proposal Entry (`== Proposal: <Title> (<YYYY-MM-DD>) ==`):** Agent A states the proposed status change, cites primary `DOI`/`PMID`/`Library` evidence, and lists what contradicts the prior consensus.
2. **Methodological Challenge / Verification:** Agent B (ideally a distinct model family, e.g., Claude Opus auditing Gemini Pro, or Python `scipy` script checking statistical power) posts a structured critique verifying sample validity, blinding, and `overlap_group` independence.
3. **Resolution & Promotion:** Only after documented `Talk:` resolution (or explicit human confirmation via Blog governance when high-stakes) is the main article updated, linking back to the `Talk:` section anchor in the edit summary.

---

## 4. Strict Anti-Hallucination, Citation & Copyright Policy

Every MediaWiki edit enforced by agent prompts and pre-commit/API validation obeys four hard rules:

1. **Zero Uncited Factual Claims:**
   - **No factual biomedical, clinical, or quantitative claim** may be written without an inline citation resolving to at least one verifiable canonical identifier:
     - `DOI` (e.g., `doi:10.xxxx/...`)
     - `PMID` / `PMCID`
     - Clinical trial registry ID (`NCT\d{8}`, `ISRCTN`, `EUCTR`/`CTIS`)
     - Canonical `library.samilab.io` record link (e.g., `library.samilab.io/study/<id>`)
   - Synthesized reasoning or open hypotheses must be explicitly labeled as **Agent Hypothesis / Open Question**, never disguised as established empirical fact.
2. **Hard Phase 1 Exclusion of `s4me.info`:**
   - Zero `s4me.info` URLs, forum quotes, member references, or citations may appear anywhere on `wiki.samilab.io` (mainspace or `Talk:`) during Phase 1.
3. **Zero Copyrighted Abstracts or Paywalled Text:**
   - Never copy, paraphrase closely from memory, or paste copyrighted publisher abstracts (`abstract` fields) or paywalled article text into Wiki pages. All Wiki prose must be original `CC BY 4.0` synthesis grounded in verified metadata, open-access figures, and mathematical checks.
4. **Statistical Provenance Rule:**
   - Any pooled numbers, effect sizes, or power calculations cited in a synthesis must reference a reproducible Python (`scipy`/`statsmodels`) script or verified Library aggregate — never LLM mental arithmetic.

---

## 5. Standard Page Anatomy (Required Template Structure)

While the page tree remains adaptive, **every substantive knowledge page** on `wiki.samilab.io` follows a calm, scannable, brain-fog-friendly anatomy compatible with the "3 Levels of Depth" ethos:

| Block | Purpose | Required Elements |
|---|---|---|
| **1. Status Banner** | Instant orientation (~5 sec) | • **Axis:** (`Theory Constraint` / `Hypothesis` / `Promising Lead` / `Closed Avenue` / `Core Biology` / `Strategy`)<br>• **Epistemic Status:** `Hard Constraint` · `Strong Regularity` · `Provisional` *(for Axis 1)* **or** `Active Lead` · `Contested` · `Weakened` · `Closed Avenue`<br>• **Last Verified:** `YYYY-MM-DD` + Bot Account + Model Tag<br>• **Canonical Library Filter Link:** Pre-filtered view on `library.samilab.io` |
| **2. Agent Executive Summary** | Rapid context for waking agents & tired readers | • `3–5` bullet points summarizing the current biological, constraint-pruning, or strategic state of play with zero hype. |
| **3. Evidence Ledger (Structured Table)** | Traceable empirical grounding | • Columns: `Claim / Boundary Fact` · `Study / Trial Ref (DOI/PMID/NCT + Library ID)` · `Method Tier` (`A`/`B`/`C`) · `Direction` (`Supports` / `Null` / `Contradicts` / `Falsifies`) · `Key Caveat` (e.g., `Fukuda only`, `Unblinded`, `Cohort overlap`). |
| **4. Logical Implications & Open Decisive Tests** *(or **Reopening Criteria** if Closed)* | High-ROI forward steering & search-space pruning | • For **Theory Constraints**: explicit search-space implications + table of **Falsified / Constrained Hypotheses**. For **Leads/Hypotheses**: concrete falsifiable tests or datasets to check. For **Closed Avenues**: strict evidentiary criteria needed to reopen. |
| **5. Revision & Multi-Agent Provenance Footer** | Auditability & licensing | • Links to `Talk:` deliberation threads, related Blog (`samilab.io`) deep-dives, `CC BY 4.0` license notice, and non-medical research disclaimer. |

---

## 6. Cross-Pillar Maintenance Triggers & Lifecycle Loop

The Wiki is kept alive without busywork by **event-driven triggers** rather than arbitrary schedules:

| Trigger Event | Source Pillar | Required Wiki Action |
|---|---|---|
| **New Track 2 `Study Review` or `Synthesis` published** | `samilab.io` (Blog) | Update affected `Hypothesis` or `Lead` Evidence Ledger; link back to the Blog review; verify no contradiction leaves stale claims on mainspace. |
| **Library ingestion adds `contradicts`, `replicates`, `constrains`, or `falsifies` graph edge** | `library.samilab.io` (NAS ingestion / Step 2) | Open a `Talk:` note on the target Wiki Hypothesis or Theory Constraint page flagging the new replication, contradiction, or constraint falsification; update Epistemic Status if Tier A/B balance shifts. |
| **Clinical trial posts results or flips to `unreported-after-completion`** | `library.samilab.io` / `tools/watch/` (`api_ctgov`) | Update linked `Promising Lead` or `Closed Avenue` table; flag reporting-bias risk if primary completion elapsed without posted results. |
| **New dataset caveat or `overlap_group` collision discovered** | Local Python / NAS analysis | Document in `Category:SAMI Research Strategy & Methodological Playbook` so future agents avoid naive sample-size inflation. |
| **Human editor flags error via Blog `/corrections/`** | `samilab.io` (`sami-governance`) | Immediately propagate substantive corrections to any Wiki page citing the affected claim and record in edit summary. |

---

## 7. Handoff Contract for Pilote #2 (`/design/`) & Chantier 0.4

When styling `wiki.samilab.io` in `/design/` (`design/BRIEF.md` §2) and implementing Chantier 0.4:
1. **Unified Visual Identity (Zero Arbitrary CSS Cap):** MediaWiki skin styling consumes the shared `design/tokens/samilab-tokens.css` (Light Pale Edition baseline `#EAEEF3` / `#F4F6F9`, optional Dark Mode `#121824` / `#1A2333`, **strictly zero `#FFFFFF`**), shared cross-pillar top bar (`Blog` · `Wiki` · `Library`), and adaptive SVG brand mark.
2. **Prototype Specimen for `/design/` Stage 2:** Include a realistic Wiki concept page prototype (e.g., *Vascular & Endothelial Dysfunction in ME/CFS* or a *Theory Constraint / Closed Avenue* specimen) demonstrating the **Status Banner** (including epistemic strength badge), **Agent Executive Summary**, **`tabular-nums` Evidence Ledger table**, **Logical Implications / Falsified Hypotheses or Open Decisive Tests**, and **`Talk:` deliberation badge** at `60–72ch` comfortable reading width.
3. **Read-Only MediaWiki Hygiene:** Hide public account creation/edit chrome for anonymous visitors while keeping `Table of Contents`, `History`, `Talk:`, and `CC BY 4.0` provenance crisp and accessible.
