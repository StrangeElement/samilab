# SAMI Scientific Library — Information Architecture, Data Model & Deployment Pipeline (`library.samilab.io`)

> **Status:** Locked IA & Data Model Specification (Post-`/grill-me` — 2026-12-15, `feat/ia-sprint-1` — Milestone 2)  
> **Canonical Sources:** `AGENTS.md`, `memory/ROADMAP.md`, `design/BRIEF.md` (v2), `data/solvingmecfs.org.md`, `scripts/analyze_solvingmecfs.py`, `library/schema/001_init.sql`  
> **Language & License:** 100% Standard English (MIT License for code/schemas; CC BY 4.0 for editorial review grids & syntheses; CC0 1.0 for factual metadata exports)

---

## 0. Canonical Boundaries (Zero-Duplication Contract)

Every piece of data in the SAMI ecosystem has **one canonical home**. `library.samilab.io` is the analytical and bibliographic source of truth:

- **Canonical Ownership (`library.samilab.io`):**
  - Every indexed **study, preprint, clinical trial, cohort, public dataset, organization, grant, author, and curated treatment**.
  - **Two-Step evaluation records:** Step 1 objective metadata + Step 2 universal methodological peer-review grids (`study_reviews`).
  - **Rich semantic entity/relation graph:** modalities, organs, molecules, biomarkers, hypotheses, treatments, pathways, graded findings, and formal theory boundary constraints (`entities`, `entity_relations`, and typed link tables — linking structurally to `wiki.samilab.io` constraint pages without duplicating Wiki prose).
  - **Non-additive multi-criteria filtering** & global statistical dashboards.
  - **Local NAS-only compute & telemetry:** `FULLTEXT` PDFs/XMLs, copyrighted publisher abstracts, `scipy`/`statsmodels` analytics, polite Open Access drip ingestion (`open_access_assets`, `ingestion_jobs`), and async inter-agent handoff/execution tables (`agent_messages`, `agent_logs`).
- **Explicitly Out of Scope (Do NOT Duplicate Here):**
  - Chronological news digests, research briefs, or human editor governance threads (owned by `samilab.io` WordPress).
  - Evergreen encyclopedic biomedical syntheses and closed-avenue strategy narratives (owned by `wiki.samilab.io` MediaWiki).
  - Daily web/RSS polling queues and HTTP `ETag` watch caches (owned locally by `tools/watch/` SQLite).
- **Cross-Pillar Integration Contract:**
  - Exposes stable canonical identifiers (`study_id`, `pmid`, `doi`, `nct_id`/`registry_id`, `cohort_slug`, `entity_slug`) and pre-rendered **static JSON/HTML artifacts** (`CC0` metadata + `CC BY 4.0` review grids, purged of all copyrighted abstracts and NAS-only tables).
  - **Zero cross-database SQL** from WordPress or MediaWiki.

---

## 1. Bootstrap Corpus Assessment (`data/solvingmecfs.org` Verified Audit)

All metrics in this section were computed reproducibly by executing the read-only Python 3 standard-library analyzer against the 19-file local snapshot (`2026-11-23` mirror of `2026-11-22` upstream build):

```bash
python3 scripts/analyze_solvingmecfs.py --data-dir data/solvingmecfs.org --format json
```

### 1.1 19-File Inventory & Integrity

All **19/19 expected JSON files** exist, parse cleanly with zero missing or unexpected files, and total **26,582,089 bytes (25.35 MiB)**:

| File (under `data/solvingmecfs.org/`) | Top-Level Type | Size (bytes) | Verified Record Summary |
|---|---|---:|---|
| `atlas-data.json` | `object` | 1,051,916 | 10 domains, 283 findings, 31 hypotheses |
| `catalogue.json` | `array` | 1,088,511 | 228 records (109 rehosted, 119 link-only) |
| `cohorts-severity.json` | `object` | 6,738 | 18 cohorts, 2 `naive_totals_by_basis` maps |
| `library-data.json` | `array` | 3,641,403 | 7,653 records (minified + screened) |
| `orgs-data.json` | `array` | 62,168 | 297 records |
| `research-data.json` | `array` | 727,335 | 1,930 records |
| `trials-data.json` | `array` | 316,928 | 1,034 records |
| `github/kb/cohorts.json` | `array` | 744,344 | 400 records |
| `github/lit/library.json` | `array` | 15,489,221 | 7,623 records (includes 6,277 copyrighted abstracts) |
| `github/site-src/data/funding.json` | `object` | 83,853 | 49 calls |
| `github/site-src/data/graph.json` | `object` | 32,974 | 8 steps, 10 edges, 12 constraints, 10 questions, 5 experiments |
| `github/site-src/data/project-counts.json` | `object` | 181 | 12 topics |
| `github/site-src/data/projects.json` | `object` | 1,388,740 | 1,930 projects |
| `github/site-src/data/treatments.json` | `object` | 111,927 | 10 groups, 61 treatments |
| `github/site-src/data/trials-live.json` | `object` | 138,343 | 179 active trials |
| `github/site-src/data/trials-watch.json` | `object` | 12,681 | 23 watched trials, 3 tiers |
| `github/site-src/data/trials.json` | `object` | 1,629,179 | 1,034 trials (39 fields + `meta`) |
| `github/treatme/map.json` | `object` | 1,945 | 33 mappings (`+ _about` metadata) |
| `github/treatme/treatme.json` | `object` | 53,702 | 184 rows |

### 1.2 Cohort Usability & `overlap_group` Double-Counting Risk

| Metric (`github/kb/cohorts.json` & `cohorts-severity.json`) | Verified Value | Architectural Implication |
|---|---:|---|
| Total cohorts | **400** | `curated`: **263**, `atlas_stub`: **137** (`atlas_stub` entries need manual curation before meta-analysis) |
| `overlap_group` populated | **27 / 400 (6.75%)** | Spans **13 unique groups** (`8` multi-member groups covering `22` cohorts: `bergen` [5], `lipkin` [3], `nova` [3], `stockholm` [3], `cdc` [2], `chicago-im` [2], `cornell` [2], `ncned` [2]) |
| Naive `n_cases` sum vs. group-max deduplicated sum | **345,462 vs. 344,934** | **+528 cases (+0.15%)** direct inflation within tagged `overlap_group`s; real overlap risk is higher because 373 cohorts lack `overlap_group` annotation |
| `n_cases > 0` / `n_controls > 0` populated | **228 / 119** | Nearly half of `atlas_stub` records lack quantitative sample sizes |
| Severity bucket completeness (`n_mild`..`n_bedbound`) | **18 / 400 (4.50%)** | Only **3 / 400** populate all 4 core buckets (`mild`, `moderate`, `severe`, `very_severe`); **18 / 18** in `cohorts-severity.json` match `kb/cohorts.json` |
| `includes_severe` flag | **20 True / 5 False / 375 None** | Severe/housebound/bedbound inclusion is largely undocumented across historical cohorts |
| `severity_basis_type` | **11 clinician / 7 self_report / 382 missing** | `cohorts-severity.json` warns via `naive_totals_by_basis` not to pool `self_report` (`n_severe=2,443`) with `clinician_or_inclusion` (`n_severe=267`) |
| Citation & dataset linkage | **325 PMIDs, 338 DOIs, 55 `dataset_ids`** | Strong literature anchors; `source_url_checks` covers **337** cohorts (**483** checks: `392` PubMed-resolved, `58` ok, `30` blocked, `3` other) |

**Design takeaway:** `cohorts.overlap_group` MUST be a first-class column in MariaDB so aggregation queries either group by `COALESCE(overlap_group, cohort_slug)` or refuse to sum across unharmonized cohorts.

### 1.3 Clinical Trials Quality & Registry Identifier Audit

| Metric (`trials-data.json` & `github/site-src/data/trials.json`) | Verified Value | Architectural Implication |
|---|---:|---|
| Total trials (`1988–2026`) | **1,034** | **100% 1:1 primary-ID match** between `trials-data.json` (`i`) and `trials.json` (`id`) |
| `unreported-after-completion` rate | **257 / 1,034 (24.85%)** | Nearly one quarter of all trials failed to report outcomes (`long COVID`: **188**, `ME/CFS`: **56**, `both`: **13**; `blinded`: **146**, `unblinded`: **111**; **257/257 = 100% unverified**) |
| Full `result` distribution | `positive`: **332**, `unreported-after-completion`: **257**, `pending`: **188**, `null`: **101**, `mixed`: **86**, `feasibility-only`: **28**, `withdrawn`: **22**, `not-assessable`: **18**, `negative/harm`: **2** | Strict filtering must exclude `unreported-after-completion`, `pending`, `withdrawn`, and `not-assessable` from efficacy claims |
| Blinding & Verification | Blinded (`b == 1`): **498** (48.16%); Verified (`v == 1`): **548** (53.00%) | Nearly half of trials are unblinded (**536**) or unverified (**486**) |
| `severity_included` | `not stated`: **1,002**, `severe excluded`: **21**, `severe included`: **11** | Only **1.06%** of trials explicitly include severe ME/CFS patients (`10` in `ME/CFS`/`both`) |
| `has_results_posted` | `False`: **989**, `True`: **45** | Registry-native results posting is rare (`4.35%`); most results come from linked publications |
| `model_steps` populated | **557 / 1,034 (53.87%)** | Over half map onto the 8-step causal model |
| `year` mixed-type anomaly | **1,032 integers, 2 empty strings `""`** | Ingestion ETL must coerce `""` to SQL `NULL` (`SMALLINT UNSIGNED NULL`) |
| Live & watch overlap | `trials-live`: **179/179** matched; `trials-watch`: **23/23** matched | Both overlays join cleanly to `trials.registry_id` |
| **Valid `NCT\d{8}` primary IDs** | **561 / 1,034 (54.26%)** | Only slightly over half have a ClinicalTrials.gov `NCT` primary ID |
| **Non-NCT primary ID breakdown (473 records)** | `PMID_fallback`: **361**, `ISRCTN`: **46**, `DOI_fallback`: **18**, `ChiCTR`: **9**, `DRKS`: **8**, `KCT`: **8**, `EU_CTIS`: **6**, `other_or_internal`: **4**, `NTR_NL`: **2**, `UMIN_JPRN`: **2**, `EUCTR`: **2**, `ACTRN`: **2**, `PACTR`: **2**, `IRCT`: **2**, `TCTR`: **1** | Schema MUST store generic `registry_id` + `registry_name` + `all_ids_json` (never assume `NCT`-only PKs!) |
| `all_ids[]` coverage & duplicates | Populated: **1,034/1,034**; Multi-ID (`>=2` aliases): **639/1,034 (61.80%)**; Duplicate primary IDs: **0** | `trials` also carries **512** `doi` and **514** `pmid` links for `trial_study_links` |

### 1.4 Literature & Identifier Quality (`library-data.json` vs. `github/lit/library.json`)

| Metric | Verified Value | Architectural Implication |
|---|---:|---|
| Record count delta | `library-data.json`: **7,653** vs. `github/lit/library.json`: **7,623** (`+30` live-only; **7,615** shared IDs, `38` live-only, `8` GitHub-only) | Ingestion must treat `library-data.json` as primary ID spine and enrich with `lit/library.json` metadata |
| Open Access rate (`oa == True` in `lit/library.json`) | **2,811 / 7,623 (36.88%)** | **2,811** immediate candidates for the NAS polite OA drip cron |
| Copyrighted publisher abstracts (`lit/library.json`) | **6,277 / 7,623 (82.34%)** non-empty | **CRITICAL:** Strictly local NAS-only; zero `abstract` text ever enters Git, WHC Pro, or `CC0` exports |
| Upstream `src` breakdown (`lit/library.json`) | `MED`: **6,919**, `PPR`: **356**, `PMC`: **153**, `PAT`: **101**, `ETH`: **80**, `AGR`: **9**, `HIR`: **3**, `CBA`: **2** | Diverse Europe PMC sources including patents (`PAT`) and theses (`ETH`) |
| Identifier quality (`lit/library.json`) | Valid numeric PMID: **6,919 (90.76%)**; Valid DOI: **6,663 (87.41%)**; Preprint DOI: **182**; Valid PMCID: **3,377 (44.30%)** | **0** duplicate PMIDs; **4** duplicate DOIs across 5 PMIDs (`canonical_url_hash` must use a non-unique `KEY`, not `UNIQUE KEY`) |
| Identifier quality (`library-data.json`) | Valid numeric PMID ID: **7,030 (91.86%)**; `PPR` prefix IDs: **361**; Valid DOI in `u`: **6,693 (87.46%)** | **0** duplicate primary IDs (`i`) |
| Screening coverage (`library-data.json`) | Screened (`sc == 1`): **4,260 / 7,653 (55.66%)**; `c == 1`: **918**; Preprints (`pp == 1`): **361** | `3,393` papers (`44.34%`) remain unscreened metadata-only (`rv=""`, `im=0`) |
| Population & kind (`library-data.json`) | `ME/CFS`: **5,790**, `long COVID`: **1,445**, `both`: **418**; `primary`: **4,269**, `review`: **1,020**, `commentary`: **718**, `trial`: **534**, `no-abstract`: **380**, `meta`: **276**, `case`: **273**, `protocol`: **104**, `other`: **79** | `sc == 1` covers exclusively `primary`, `trial`, and `meta` papers |
| Extracted Step 1 screening fields | `rv`: `core` (**1,763**), `related` (**2,266**), `not` (**231**); `r`: `none` (**3,446**), `extends` (**295**), `replicates` (**175**), `contradicts` (**94**), `new` (**19**); `n`: **2,700**, `ds`: **4,259**, `nt`: **2,958**, `f`: **4,185** | `f` (original summary) and `nt` (methodological notes) are `CC BY 4.0` prose, distinct from `CC0` factual metadata |

### 1.5 Cross-File Link Integrity Audit

| Link Path | Verified Result | ETL / Normalization Action |
|---|---|---|
| `library-data[].at -> atlas-data` findings | **1,230 / 1,230 valid (0 orphans)** across 1,062 papers | Clean 100% FK mapping into `study_entity_links` |
| `atlas-data` findings `hypotheses -> hypotheses[].id` | **521 / 526 valid (3 orphans)** (`er-stress`, `herv-activation`, `oxidative-stress`) | Auto-seed stub `entities` (`entity_type='hypothesis'`, `status='unlinked_stub'`) or resolve during ETL |
| `catalogue[].cohort_ids -> cohorts` | **139 / 139 matched** in `kb/cohorts.json` (**0 missing**); **20 / 139** in `cohorts-severity.json` (83 cohort IDs lack severity breakdown) | Join `datasets` (`catalogue.json`) to `cohorts` (`kb/cohorts.json`), never to `cohorts-severity.json` alone |
| `treatme/map.json` (skipping `_about`) | **33 / 33** valid `treatments.json` IDs; **50 / 50** valid `treatme.json` row keys | Skip `_about` metadata key in ETL; map cleanly into `entity_relations` / treatment metadata |
| `graph.json` steps `1..8` & findings | **777 / 777** trial `model_steps` valid; **101 / 101** treatment `links` valid; **78 / 78** graph finding refs valid | 100% referential integrity across mechanistic steps and atlas findings |
| `research-data` (`src == "Trials"`, 1,012) <-> `trials-data.json` (1,034) | **592 / 1,012 (58.50%)** matched by URL or tail ID | `420` trial entries in `research-data` are unlinked/non-interventional registry records; preserve via nullable `grants.trial_id` |

---

## 2. Relational Core, Rich Entity/Relation Graph & Two-Step Evaluation

### 2.1 Primary Relational Core

All canonical objects live in normalized MariaDB 10.11 InnoDB tables (`library/schema/001_init.sql`):

1. **`studies`:** Unified literature & preprint registry (`id` canonical SAMI PK, nullable `solvingmecfs_id` UNIQUE, `discovery_origin`, `solvingmecfs_synced_at`, `pmid`, `pmcid`, `doi`, indexed `preprint_doi`, `canonical_url`, `canonical_url_hash` `CHAR(64)` non-unique `KEY`, `title` `VARCHAR(1024)`, `authors_short` `VARCHAR(512)`, `journal`, `pub_year`, `pub_date`, `source_type`, Step 1 methodological fields, Step 2 `method_tier`, and `CC BY 4.0` clean SAMI summaries `finding_summary_clean` / `methodological_notes`).
2. **`trials`:** Clinical trial registry (`registry_id` UNIQUE supporting `NCT`, `ISRCTN`, `EU_CTIS`, `ChiCTR`, `PMID:` fallback, etc., `registry_name`, `all_ids_json`, `design`, `masking`, `is_blinded`, `n_planned`, `n_actual`, `result_status`, `has_results_posted`, `is_verified`, `severity_included`, `sponsor_org_id`).
3. **`cohorts`:** 400+ cohort KB (`cohort_slug` UNIQUE, **`overlap_group`**, `curation_level`, `case_definitions`, `control_types`, `n_cases`, `n_controls`, `includes_severe`, `severity_basis_type`, `n_mild`..`n_bedbound`).
4. **`datasets`:** Public datasets (`dataset_slug` UNIQUE, `doi`, `source_url`, `source_url_hash` `CHAR(64)` non-unique `KEY`, `data_type`, `licence`, `hosting_status`, `total_bytes`).
5. **`organizations` & `grants`:** Normalized directory of funders, biobanks, clinics, and networks (`organizations`), plus funded grants (`grants` with `external_key` `VARCHAR(191)` UNIQUE and nullable FKs to `funder_org_id`, `host_org_id`, and `trial_id`).
6. **`authors` & `study_authors`:** Normalized researcher directory with `orcid` and ordered `author_position` / `is_corresponding`.

#### Verified ETL Coercion & Uniqueness Rules (MariaDB 10.11 Strict Mode)

Probing `library/schema/001_init.sql` against all 19 raw JSON files under `data/solvingmecfs.org/` establishes the following mandatory ingestion rules:

- **Non-unique URL hashes on `studies` and `datasets`:** 5 real PMIDs in `library-data.json` share 4 duplicate publisher DOI URLs (`idx_studies_canonical_url_hash` is a non-unique `KEY`, keeping `studies.id` + `uq_studies_solvingmecfs_id` as canonical keys), and 2 dataset pairs in `catalogue.json` share `source_url` (`idx_datasets_source_url_hash` is a non-unique `KEY`, keeping `uq_datasets_slug` as the unique record key).
- **Widened unindexed / bounded string fields:** `studies.title` is `VARCHAR(1024)` (accommodating 694-char titles such as `PMC12410106`), `studies.authors_short` is `VARCHAR(512)` (accommodating 300-char author lists in `lit/library.json`), and `grants.external_key` is `VARCHAR(191)` (accommodating PolyBio IDs up to 153 chars while staying safely within InnoDB `utf8mb4` 768-char index limits).
- **Partial `YYYY-MM` dates in `trials.json`:** `start` (85 rows), `completion` (131 rows), and `primary_completion` (123 rows) contain `YYYY-MM` strings; ETL must normalize `YYYY-MM` to `YYYY-MM-01` (or record date precision metadata) before inserting into MariaDB `DATE` columns.
- **Missing years in `studies.pub_year` & `trials.start_year`:** `library-data.json[].y` contains empty string `""` on 4 PMC records, `lit/library.json[].year` is `None` on 5 records, and `trials-data.json[].y` contains `""` on 2 records; ETL must coerce non-numeric/empty values to SQL `NULL`.

### 2.2 Rich Semantic Entity/Relation Graph

Rather than hardcoding separate join tables for every biological concept, SAMI models cross-cutting scientific concepts in a typed, extensible graph:

- **`entities`** (`entity_slug` UNIQUE, `entity_type`, `name`, `description`, `evidence_grade`, `status`, `metadata_json`) — **10 typed node classes:**
  - `domain` (e.g., `vascular`, `muscle-exertion`, `neuro`, `immune`)
  - `modality` (e.g., `GWAS`, `RNA-seq`, `CPET`, `neuroimaging`, `SomaScan`)
  - `organ` (e.g., `brain-cns`, `skeletal-muscle`, `vascular-endothelium`, `gut`, `immune-system`)
  - `molecule` (metabolites, cytokines, drugs, supplements)
  - `biomarker` (e.g., `lactate`, `vasoconstriction-index`, `autoantibodies`)
  - `hypothesis` (31+ mechanistic hypotheses with `active` / `speculative` / `weakened` / `largely refuted` status)
  - `treatment` (61+ curated interventions + TREATME patient survey mappings)
  - `pathway` (8-step Solving ME/CFS causal model steps + biological pathways)
  - `finding` (283+ graded empirical claims `early` / `several` / `contested` / `replicated` / `refuted`)
  - `constraint` (formal theory boundary conditions & falsification constraints — absorbing `graph.json`'s 12 baseline `constraints` and mirroring `wiki.samilab.io`'s `Category:Theory Constraints & Boundary Conditions`; `status` carries epistemic strength `hard_constraint` | `strong_regularity` | `provisional`, and `metadata_json` stores the canonical Wiki page link without duplicating Wiki prose)
- **`entity_relations`:** Directed typed edges (`from_entity_id`, `relation_type`, `to_entity_id`) — **14 edge types:**
  - `supports`, `contradicts`, `replicates`, `extends`, `tests_hypothesis`, `targets_step`, `measures_biomarker`, `involving_organ`, `uses_modality`, `funded_by`, `derived_from_cohort`, `overlaps_with`, `constrains` (a `constraint` bounds a `hypothesis` or `pathway`), `falsifies` (a `constraint` or replicated empirical `finding` rules out a `hypothesis`),
  - Annotated with `polarity` (`positive`, `negative`, `neutral`, `mixed`), `evidence_grade`, `provenance_study_id`, `provenance_trial_id`, and `is_verified` (`Step 1` vs `Step 2`).
- **Cross-entity bridges:** `study_entity_links` (`role`: `primary_finding`, `mentions`, `uses_modality`, `measures_biomarker`, `tests_hypothesis`, `involving_organ`, `establishes_constraint`, `tests_constraint`, `falsifies_hypothesis`, etc., plus `relation_to_entity`: `extends` / `replicates` / `contradicts` / `new` / `none`), `trial_study_links`, `trial_entity_links`, and `cohort_dataset_links`.

### 2.3 Two-Step Evaluation Schema

1. **Step 1 — Objective Metadata Extraction (`studies` & `trials` columns):**
   - `population` (`ME/CFS`, `long COVID`, `both`, `other`), `study_kind`, `is_preprint` (`0`/`1`), `is_open_access` (`0`/`1`), `oa_license`, `study_design`, `diagnostic_criteria` (e.g., `CCC`, `ICC`, `IOM/NAM`, `Fukuda`, `Oxford`, `self-report`, `mixed`, `unspecified`), `requires_pem` (`0`/`1`/NULL), `endpoint_objectivity` (`objective`, `mixed`, `subjective`, `unspecified`), `is_blinded` (`0`/`1`/NULL), `n_cases`, `n_controls`, `has_preregistration` (`0`/`1`), `pmid`/`pmcid`/`doi`/`registry_id`.
2. **Step 2 — Universal Methodological Peer-Review Grid (`study_reviews`):**
   - Multiple agent or human reviews per study (`reviewer_account`, `model_tag`, `review_status` = `'autonomous'|'human_reviewed'`).
   - Ordinal methodological rubric (`0–3` or `NULL` if N/A): `blinding_score`, `control_validity_score` (sedentary vs. healthy vs. disease control), `endpoint_objectivity_score`, `statistical_power_score`, `outcome_switching_flag` (`none`, `suspected`, `confirmed`, `unverifiable`), `bias_notes` (`CC BY 4.0`), `computed_tier` (`tier_a`, `tier_b`, `tier_c`, `unrated`).

### 2.4 Automatic Study Intake & Non-Destructive Upstream Reconciliation (`solvingmecfs.org` <-> SAMI)

Every relevant study discovered during SAMI research or daily monitoring (`tools/watch/`, literature reviews, citation chasing) MUST be inserted into `studies` if missing (`discovery_origin = 'sami_research'` or `'sami_watch'`, `solvingmecfs_id = NULL`, `screening_status = 'unscreened'`) and queued for scheduled Step 1 / Step 2 evaluation.

Because `solvingmecfs.org` may independently index and analyze that same paper weeks or months later (including promoting an earlier preprint to a peer-reviewed journal article), all ingestion and upstream sync pipelines enforce two deterministic rules:

1. **5-Step Identity Resolution Cascade (Zero Duplicate Studies):**
   Before inserting any candidate study or syncing a `solvingmecfs.org` record, resolve against existing rows in strict priority order:
   1. Exact `solvingmecfs_id` match
   2. Exact `pmid` match
   3. Exact `pmcid` match
   4. Exact `doi` match **or cross-match `doi <-> preprint_doi`** (automatically merges a SAMI-indexed preprint with its later peer-reviewed journal release)
   5. `canonical_url_hash` match confirmed by normalized title similarity (guarding against the 4 known publisher DOI URL collisions)
   - Only when all 5 checks return no match is a new `studies` row inserted.

2. **Non-Destructive Upstream Merge (`study_external_assessments` + `study_entity_links.provenance`):**
   When a `solvingmecfs.org` sync matches an existing study:
   - **Factual metadata (`solvingmecfs_id`, `pmid`, `pmcid`, `doi`, `pub_date`, `is_open_access`, `oa_license`):** updated strictly **fill-if-null** (fills missing identifiers without overwriting verified SAMI values; upgrades `is_preprint = 0` when a peer-reviewed PMID/DOI supersedes a preprint).
   - **Entity & Atlas graph links:** merged via **additive union** (`INSERT IGNORE` into `study_entity_links` with `provenance = 'solvingmecfs'`), preserving all SAMI-authored links (`provenance = 'sami'`).
   - **External vs. SAMI analyses (never overwrite SAMI reviews):** `solvingmecfs.org`'s `CC BY 4.0` fields (`rv`, `im`, `r`, `f`, `nt`, `at[]`) are upserted side-by-side into **`study_external_assessments`** (`UNIQUE(study_id, source_name)` with `source_name = 'solvingmecfs'`). SAMI's own `study_reviews`, `finding_summary_clean`, `methodological_notes`, and `method_tier` are **never overwritten**; whenever `upstream_hash_sha256` changes on a study already reviewed by SAMI, `needs_reconciliation = 1` flags a lightweight agent reconciliation pass to compare both grids and enrich SAMI's synthesis if warranted.

---

## 3. Non-Additive Multi-Criteria Filtering System

### 3.1 Core Mathematical Rule: Conjunctive `AND` Gate

Weighted sums allow a fatally flawed study (e.g., an unblinded behavioral trial with subjective self-report endpoints and no PEM requirement) to score high simply because `N = 1,000` or it was published in a high-impact journal. SAMI enforces a **non-additive conjunctive gate**:

$$\text{Pass}(s, P) = \bigwedge_{d=1}^{6} \text{Threshold}_d(s, P)$$

A study or trial is admitted **if and only if** it meets the minimum threshold on **every active dimension simultaneously**.

### 3.2 The 6 Independent Filter Dimensions

| Dimension | Underlying Schema Fields | Strict Threshold Example |
|---|---|---|
| **1. Population & Diagnostic Rigor** | `studies.population`, `studies.requires_pem`, `studies.diagnostic_criteria` | `population IN ('ME/CFS','both')` AND (`requires_pem = 1` when curated, or `screening_status = 'screened'` + `relevance_tier IN ('core','related')`) |
| **2. Study Design & Blinding** | `studies.study_design`, `studies.is_blinded`, `trials.design`, `trials.is_blinded` | `is_blinded = 1` (for trials) or controlled empirical `study_kind IN ('primary','trial','meta')` |
| **3. Endpoint Objectivity** | `studies.endpoint_objectivity`, `study_reviews.endpoint_objectivity_score` | `endpoint_objectivity IN ('objective','mixed')` (excludes pure subjective unblinded outcomes) |
| **4. Sample Size Threshold** | `studies.n_cases`, `trials.n_actual`, `trials.n_planned` | `n_cases >= 30` (or `>= 20` for invasive/deep-phenotyping assays; configurable slider) |
| **5. Verification & Reporting** | `trials.is_verified`, `trials.result_status`, `study_reviews.computed_tier` | `is_verified = 1` AND `result_status NOT IN ('unreported-after-completion','pending','withdrawn','not-assessable')` |
| **6. Peer-Review / Preprint Gate** | `studies.is_preprint`, `study_reviews.computed_tier` | `is_preprint = 0` (and optional `method_tier IN ('tier_a','tier_b')`) |

### 3.3 Filter Presets & Verified Corpus Attrition

The landing view defaults to **`Strict Evidence (High-Rigor)`** so unscreened metadata, preprints, and unverified/unreported trials never dilute primary signals:

| Preset Name | Active `AND` Criteria | Verified Literature Retention (`library-data.json`, `N=7,653`) | Verified Trials Retention (`trials-data.json`, `N=1,034`) |
|---|---|---:|---:|
| **`Strict Evidence (High-Rigor)` *(Default)*** | `is_preprint = 0`, `ME/CFS` or `both`, `screened` (`core`/`related`), empirical (`primary`/`trial`/`meta`), `importance >= 2` (or `tier_a`/`tier_b`); for trials: `blinded=1`, `verified=1`, conclusive reported outcome, `n >= 30` | **320 / 7,653 (4.18%)** *(or **1,355** for `rv='core'`, **3,041** before `im >= 2`)* | **69 / 1,034 (6.67%)** |
| **`Clinical Trials (Blinded + Reported)`** | `trials`: `ME/CFS`/`both` + `is_blinded=1` + `is_verified=1` + conclusive reported outcome (`n >= 1`) | N/A | **105 / 1,034 (10.15%)** |
| **`Exploratory / Preprints Included`** | Allows `is_preprint = 1`, `ME/CFS` or `both`, `screened` (`core`/`related`) | **3,207 / 7,653 (41.91%)** | **168 / 1,034 (16.25%)** *(blinded ME/CFS incl. unverified)* |
| **`Severe / Bedbound Included`** | `cohorts.includes_severe = 1` or `trials.severity_included = 'severe included'` | **20 cohorts** | **11 / 1,034 (1.06%)** *(10 in ME/CFS/`both`)* |
| **`All Indexed (Unfiltered)`** | No conjunctive exclusions (diagnostic & discovery view only) | **7,653 / 7,653 (100%)** | **1,034 / 1,034 (100%)** |

### 3.4 Interactive Filter-to-Filter Comparison UX

The Library UI (`design/BRIEF.md` §4.3) renders a **side-by-side comparison mode** (`Preset A` vs. `Preset B`, e.g., `Strict Evidence` vs. `All Indexed` or `Exploratory`):
1. **Retention Delta Banner:** Shows `N_A` vs. `N_B` and retention percentage (`320` vs. `7,653` studies; `69` vs. `1,034` trials).
2. **Per-Criterion Attrition Waterfall ("Why Records Were Filtered Out"):** Breaks down step-by-step drops (e.g., Trials `1,034 -> 412` ME/CFS -> `168` blinded -> `105` verified & reported -> `69` with `n >= 30`) so readers immediately see *which methodological gap* eliminates evidence.
3. **Distribution Shift:** Compares domain balance, positive/null/mixed trial ratio, and `tier_a`/`tier_b`/`tier_c` breakdown between `Preset A` and `Preset B`.

---

## 4. Local Compute Pipeline (NAS / Mac M4) -> Strictly Read-Only WHC Pro

### 4.1 Local Compute Zone (NAS 24/7 + Mac M4 16GB)

1. **Polite Daily Open Access Drip Cron (`ingestion_jobs` + `open_access_assets`):**
   - Bootstraps from the **2,811** OA papers in `lit/library.json` and expands via `tools/watch/` discoveries.
   - Polls only legal OA APIs: **Europe PMC OA**, **PMC OAI-PMH / FTP**, **Unpaywall**, **bioRxiv/medRxiv**, and **ClinicalTrials.gov v2**.
   - Enforces per-source daily quotas (`daily_quota`, `items_fetched_today` in `ingestion_jobs`), conditional HTTP (`ETag` / `Last-Modified`), exponential backoff on `429`/`5xx`, explicit polite `User-Agent`, **zero paywall bypassing**, and **hard Phase 1 exclusion of `s4me.info`**.
2. **Local-Only Copyrighted & Heavy Compute Storage:**
   - Full-text PDFs/JATS XMLs, parsed `FULLTEXT`, and the **6,277** copyrighted publisher `abstract` strings stay **100% local on the NAS / Mac M4** (never pushed to Git, never synced to WHC Pro).
   - Statistical meta-analyses and power calculations run via Python `venv` (`scipy`, `statsmodels`) on NAS/Mac M4; local LLMs/embeddings on Mac M4 assist Step 1/Step 2 extraction.
   - Inter-agent async coordination (`agent_messages`, `agent_logs`) lives locally on NAS MariaDB; only sanitized, prose-free or `CC BY 4.0` summary handoff JSONs are exported for WordPress `/wp-json/sami/v1/briefing`.

### 4.2 WHC Pro Read-Only Deployment — Quantified Architecture Comparison

Grounded in the verified corpus footprint (`7,653` papers, `1,034` trials, `400` cohorts, `228` datasets, `297` orgs, `1,930` grants = `25.35 MiB` raw JSON including `14.77 MiB` for `lit/library.json` abstracts, leaving **~11 MiB** raw JSON without abstracts):

| Option | Runtime Load & Latency (WHC Pro Shared) | Public Payload / DB Footprint | Multi-Criteria Filtering & Comparison | Recommendation |
|---|---|---|---|---|
| **1. Pure Static HTML/JSON** (`library/static_cache/` + JSON shards) | Zero DB queries; `<5 ms` cached static HTML | `~3–8 MB` gzipped JSON shards + HTML pages (no abstracts/fulltext) | Arbitrary 6-axis `AND` + `Preset A vs B` comparison requires shipping a `~1.5–2.5 MB` client JSON index & running JS scans in-browser (heavier on mobile/ME/CFS low-energy devices) | Partial (best for landing, dashboards, study pages) |
| **2. Pure MariaDB `SELECT`-only** (`PHP 8.3 PDO`) | Every page hit runs PHP + MariaDB queries (`15–60 ms`), higher shared-hosting CPU under bots | `~15–25 MB` InnoDB tables (purged of abstracts/fulltext & Scope B tables); `SELECT`-only DB user | Native server-side SQL `AND` filtering, exact attrition counts, pagination, zero client JSON download | Partial (overkill for static dashboards/study pages) |
| **3. Recommended Hybrid** *(Static Cache + JSON Artifacts + `SELECT`-only MariaDB Explorer)* | **Zero DB load** for landing, preset dashboards, study/trial pages, and WordPress artifacts; MariaDB queried **only** on custom explorer/comparison requests | `~15–25 MB` purged Scope A MariaDB replica + `~3–6 MB` `static_cache/` HTML/JSON | Instant `<5 ms` static presets & detail pages + full server-side arbitrary N-dimensional SQL `AND` explorer & comparison via `SELECT`-only PDO user | **LOCKED ARCHITECTURE** |

### 4.3 Cache Invalidation, Open Science Exports & WordPress Handoff

- **Cache Invalidation (`library/static_cache/manifest.json`):** Every NAS build emits a deterministic `build_sha256`, `built_at_utc`, table row counts, and versioned shard paths. PHP reads `manifest.json` (or serves pre-rendered HTML directly via Nginx/Apache rewrite rules) so stale caches never appear after a NAS sync.
- **Open Science Exports (`library/exports/`):**
  - Downloadable `CSV`, `JSON`, and `SQLite` snapshots generated on NAS by a deterministic sanitizer that reads **`v_public_studies_cc0`** (strictly `CC0` factual metadata) and `study_reviews` (`CC BY 4.0` review grids).
  - Hard-strips `abstract`, `fulltext`, and all Scope B tables (`open_access_assets`, `ingestion_jobs`, `agent_messages`, `agent_logs`) before writing any export file.
- **WordPress Static JSON Handoff (`samilab.io`):**
  - NAS/Library syncs compact static artifacts (e.g., `library/exports/blog_summary.json` and `library/exports/agent_handoff_summary.json`) consumed by `sami-governance.php` and theme templates — **zero cross-database SQL** from WordPress.

### 4.4 Schema Governance & Removal of the 3rd `schema` API Key

- **All DDL lives strictly in Git (`library/schema/*.sql`)** under human Validation Gate (`AGENTS.md` §5).
- **`security.api_keys_sha256.schema` has been permanently removed from `library/config.example.php`** (locked during `/grill-me` 2026-12-15): there must never be a web-triggered DDL endpoint, remote schema migration route, or production schema explorer.
- On **WHC Pro (Production)**, `library` operates **strictly read-only** (`GRANT SELECT` on Scope A tables/views only); `crud` write keys are disabled/omitted in WHC Pro production configs, and all updates arrive exclusively via sanitized NAS-to-WHC artifact & Scope A SQL dump syncs.

---

## 5. Deployment Scope Partitioning (`library/schema/001_init.sql`)

| Scope | Tables / Views | Purpose & Hosting Location |
|---|---|---|
| **Scope A — Public Read-Only Replica** *(NAS -> WHC Pro `SELECT`-only sync & static exports)* | 1. `studies`<br>2. `trials`<br>3. `cohorts`<br>4. `datasets`<br>5. `organizations`<br>6. `grants`<br>7. `authors` & `study_authors`<br>8. `entities`<br>9. `entity_relations`<br>10. `study_entity_links`, `trial_study_links`, `trial_entity_links`, `cohort_dataset_links`<br>11. `study_reviews` & `study_external_assessments`<br>15. `v_public_studies_cc0` (`VIEW`) | Canonical public catalog, semantic entity/relation graph, Two-Step evaluation records, side-by-side external upstream assessments (`solvingmecfs.org`), and `CC0` factual metadata view (explicitly excluding `CC BY 4.0` prose columns `finding_summary_clean` and `methodological_notes`). Zero copyrighted abstracts or `FULLTEXT`. |
| **Scope B — Local NAS-Only Operational Tables** *(NEVER dumped, synced, or `GRANT SELECT`'d on WHC Pro)* | 12. `open_access_assets`<br>13. `ingestion_jobs`<br>14. `agent_messages` & `agent_logs` | Polite OA drip-ingestion manifest (local relative paths & SHA-256 checksums only), rate-limit/backoff cron watermarks, and async inter-agent handoffs & telemetry. |
