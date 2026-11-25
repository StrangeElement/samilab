# Solving ME/CFS Open Data Snapshot (`solvingmecfs.org`)

- **Source website:** <https://solvingmecfs.org/>
- **Upstream repository:** <https://github.com/michaeljelly/solvingmecfs>
- **Author:** Michael Jelly (with AI-assisted literature review and data analysis)
- **Snapshot downloaded:** `2026-11-23` (upstream site build: `2026-11-22`)
- **Local directory:** `data/solvingmecfs.org/` (19 JSON files total, ~26.6 MB: 7 live site endpoints in the root folder + 12 upstream GitHub source datasets under `github/`)
- **Licence & Attribution:**
  - Solving ME/CFS analysis outputs, curated tables, and editorial syntheses are published under **CC BY 4.0**; upstream analysis scripts are **MIT** (unless an individual dataset entry in `catalogue.json` specifies otherwise).
  - Underlying datasets catalogued in `catalogue.json` retain their original licences (e.g., `CC-BY-4.0`, `CC0`, controlled-access repositories). Always cite the original study authors when reusing any underlying dataset.
  - Because `solvingmecfs.org` uses AI-assisted screening and extraction for portions of its library and trial register, downstream SAMI analyses must treat these files as structured indices/starting points and verify critical claims against primary publications.

---

## 1. File Inventory

All 7 public JSON endpoints served by `https://solvingmecfs.org/` are mirrored verbatim in `data/solvingmecfs.org/`:

| Local file | Source URL | Size (bytes) | Top-level type | Record count | Primary content |
|---|---|---:|---|---:|---|
| [`atlas-data.json`](solvingmecfs.org/atlas-data.json) | `https://solvingmecfs.org/atlas-data.json` | 1,051,916 | `object` | 10 domains, 283 findings, 31 hypotheses | Graded ME/CFS evidence atlas & mechanistic hypotheses |
| [`catalogue.json`](solvingmecfs.org/catalogue.json) | `https://solvingmecfs.org/data/catalogue.json` | 1,088,511 | `array` | 228 datasets | Public ME/CFS dataset catalogue (109 re-hosted, 119 link-only) |
| [`cohorts-severity.json`](solvingmecfs.org/cohorts-severity.json) | `https://solvingmecfs.org/data/cohorts-severity.json` | 6,738 | `object` | 18 cohorts | Illness severity breakdowns across ME/CFS cohorts |
| [`library-data.json`](solvingmecfs.org/library-data.json) | `https://solvingmecfs.org/library-data.json` | 3,641,403 | `array` | 7,653 papers | Literature database (1956–2027) with screening & atlas links |
| [`orgs-data.json`](solvingmecfs.org/orgs-data.json) | `https://solvingmecfs.org/orgs-data.json` | 62,168 | `array` | 297 organizations | Global directory of funders, biobanks, cohorts, clinics & orgs |
| [`research-data.json`](solvingmecfs.org/research-data.json) | `https://solvingmecfs.org/research-data.json` | 727,335 | `array` | 1,930 projects | Funded research projects & trial registry entries (8 sources) |
| [`trials-data.json`](solvingmecfs.org/trials-data.json) | `https://solvingmecfs.org/trials-data.json` | 316,928 | `array` | 1,034 trials | Clinical treatment trial register (1988–2026) |

> **Note on upstream GitHub source datasets:** In addition to the 7 live site endpoints above, the 12 core structured source datasets from the upstream GitHub repository (`michaeljelly/solvingmecfs`) are mirrored under `data/solvingmecfs.org/github/` and documented in **Section 3**. Intermediate AI screening/verification batch shards (`lit/screen/*.json`, `lit/verify/out-*.json`) and per-domain build intermediates (`atlas/build/research/*.json`) are intentionally omitted.

---

## 2. File-by-File Schema & Content Reference

### 2.1 `atlas-data.json` — Evidence Atlas & Mechanistic Hypotheses

Powers <https://solvingmecfs.org/atlas>. Organizes ME/CFS biological and clinical evidence into 10 domains and 31 cross-cutting mechanistic hypotheses.

**Top-level structure (`object`):**
- `built` (`string`, ISO date): Build date of the atlas (`"2026-11-22"`).
- `domains` (`array<object>`, 10 items): Domain-level evidence dossiers.
- `hypotheses` (`array<object>`, 31 items): Mechanistic hypotheses evaluated across domains.

**Domain slugs (`domains[].domain`):**
`vascular`, `muscle-exertion`, `neuro`, `immune`, `infection`, `omics`, `endocrine`, `gut`, `genetics`, `trials`.

**`domains[]` fields:**

| Field | Type | Presence | Description |
|---|---|---|---|
| `domain` | `string` | 10/10 | Canonical domain slug (used as foreign key across files). |
| `title` | `string` | 10/10 | Human-readable domain title (e.g., `"Blood flow, vessels and blood"`). |
| `overview` | `string` | 10/10 | Prose synthesis of the domain's strongest and weakest findings. |
| `findings` | `array<object>` | 10/10 | Graded empirical findings (283 total across all 10 domains). |
| `gaps` | `array<string>` | 10/10 | Open methodological or replication gaps in the domain. |
| `glossary` | `array<object>` | 10/10 | Plain-language definitions (`{term, plain}`). |
| `key_reviews` | `array<object>` | 10/10 | Reference review papers (`{cite, url, why}`). |
| `hypotheses_notes` | `array<object>` | 10/10 | Domain-specific evidence notes linked to hypothesis IDs (`{id, for, against, ...}`). |
| `comprehensive_studies` | `array<object>` | 1/10 | Multi-compartment anchor studies (e.g., Walitt 2024 NIH intramural study). |

**`domains[].findings[]` fields (283 items):**

| Field | Type | Presence | Description |
|---|---|---|---|
| `id` | `string` | 283/283 | Stable finding slug (e.g., `"vascular-low-red-cell-volume"`). Referenced by `library-data.json[].at`. |
| `subdomain` | `string` | 283/283 | Sub-category label within the domain (e.g., `"Blood volume"`). |
| `finding` | `string` | 283/283 | Technical summary of the finding. |
| `plain` | `string` | 283/283 | Plain-language explanation for non-specialists. |
| `detail` | `string` | 283/283 | Detailed narrative citing specific effect sizes and caveats. |
| `grade` | `string` | 283/283 | Evidence grade: `early` (108), `several` (67), `contested` (58), `replicated` (29), `refuted` (21). |
| `studies` | `array<object>` | 283/283 | Supporting primary studies (`{cite, n, design, result, url, verified}`). |
| `contradicting` | `array<object>` | 283/283 | Null or contradicting studies (same shape as `studies`). |
| `sweep` | `array<object>` | 126/283 | Additional papers added by automated literature sweeps (`{cite, n, design, result, url, verified, sweep, checked, relation, importance}`). |
| `hypotheses` | `array<string>` | 283/283 | Related hypothesis IDs (from top-level `hypotheses[].id`). |
| `open_questions` | `array<string>` | 283/283 | Unresolved scientific questions tied to this finding. |
| `test_available` | `bool \| string` | 283/283 | Whether a clinical/research test is available (`false` or descriptive string). |
| `added` | `string` | 25/283 | Optional date/tag when newly added to the atlas. |
| `regrade_note` | `string` | 3/283 | Optional audit note explaining a grade change. |

**`hypotheses[]` fields (31 items):**
`id`, `name`, `one_line`, `claim`, `status` (`active`: 16, `speculative`: 7, `weakened`: 6, `largely refuted`: 2), `proponents` (`array<string>`), `predictions` (`array<string>`), `evidence_for` (`array<string>`), `evidence_against` (`array<string>`), `decisive_tests` (`array<string>`), `related` (`array<string>` of hypothesis IDs), `key_refs` (`array<{cite, url, verified}>`).

---

### 2.2 `catalogue.json` — Public ME/CFS Dataset Catalogue

Powers <https://solvingmecfs.org/data>. Lists 228 public ME/CFS datasets across omics, GWAS, neuroimaging, microbiome, clinical surveys, and biobanks.

**Top-level structure:** `array<object>` (228 entries).

| Field | Type | Presence (Non-empty) | Description |
|---|---|---|---|
| `id` | `string` | 228 (228) | Unique dataset slug (e.g., `"decodeme-gwas"`). |
| `name` | `string` | 228 (228) | Human-readable dataset name. |
| `citation` | `string` | 228 (228) | Full bibliographic citation for attribution. |
| `source_url` | `string` | 228 (228) | Original repository or publication URL (OSF, GEO, MetaboLights, etc.). |
| `doi` | `string` | 228 (107) | Paper or dataset DOI (empty string when unavailable). |
| `n` | `string` | 228 (162) | Free-text sample size description (cases vs controls, subgroups). |
| `data_type` | `string` | 228 (188) | Assay/data modality and format (e.g., GWAS summary stats, RNA-seq, SomaScan). |
| `licence` | `string` | 228 (228) | Licence identifier or access tier (e.g., `CC-BY-4.0`, `CC0`, `controlled`). |
| `licence_url` | `string` | 228 (206) | URL to the licence text. |
| `status` | `string` | 228 (228) | Hosting mode: `link_only` (119) or `rehosted` (109). |
| `index_url` | `string` | 109 (109) | Present only when `status == "rehosted"`; HTML directory index on `data.solvingmecfs.org`. |
| `files` | `array<object>` | 228 (109) | List of mirrored files (`{path, url, bytes}`) when `status == "rehosted"`; empty array otherwise. |
| `total_bytes` | `int` | 228 (228) | Total size in bytes of mirrored files (`0` for `link_only` entries). |
| `our_analyses` | `array` | 228 (68) | Links/references to Solving ME/CFS re-analyses using this dataset. |
| `cohort_ids` | `array<string>` | 228 (132) | Cohort identifiers linking to `cohorts-severity.json[].id` (e.g., `["decodeme"]`). |
| `severity` | `string` | 5 (5) | Optional summary of severity composition for cohorts with explicit severity data. |
| `notes` | `string` | 228 (228) | Curation notes, known data bugs, preprocessing caveats, and attribution instructions. |

---

### 2.3 `cohorts-severity.json` — Cohort Severity Breakdown

Also loaded by <https://solvingmecfs.org/data>. Tracks representation of mild, moderate, severe, very severe, housebound, and bedbound patients across 18 named cohorts.

**Top-level structure (`object`):**
- `cohorts` (`array<object>`, 18 items)
- `naive_totals_by_basis` (`object` with keys `self_report` and `clinician_or_inclusion`, each mapping severity columns to summed integers)

**`cohorts[]` fields:**

| Field | Type | Description |
|---|---|---|
| `id` | `string` | Cohort identifier (matches `catalogue.json[].cohort_ids`). |
| `name` | `string` | Cohort display name (e.g., `"DecodeME"`, `"UK ME/CFS Biobank (CureME, LSHTM)"`). |
| `basis` | `string` | Severity assessment basis: `clinician_or_inclusion` (11) or `self_report` (7). |
| `scale` | `string` | Instrument or inclusion rule (e.g., `"clinician-rated 5-level scale"`, `"Bell score; SF-36; PCFS"`). |
| `n_cases` | `int \| null` | Total ME/CFS cases in the cohort. |
| `sample_types` | `string \| null` | Biological specimens collected (e.g., `"serum, plasma"`, `"saliva DNA"`, `"CSF"`). |
| `n_mild` | `int \| null` | Count of mild patients. |
| `n_moderate` | `int \| null` | Count of moderate patients. |
| `n_severe` | `int \| null` | Count of severe patients. |
| `n_very_severe` | `int \| null` | Count of very severe patients. |
| `n_housebound` | `int \| null` | Count of housebound patients. |
| `n_bedbound` | `int \| null` | Count of bedbound patients. |

> **Caveat:** As its key name indicates, `naive_totals_by_basis` is a raw sum across cohorts and does **not** deduplicate patients enrolled in multiple cohorts or harmonize differing severity scales.

---

### 2.4 `library-data.json` — Literature Database (Minified Keys)

Powers <https://solvingmecfs.org/library>. Contains 7,653 ME/CFS and long COVID papers spanning **1956–2027** (ahead-of-print dates included). Uses short minified keys to reduce client payload size.

**Top-level structure:** `array<object>` (7,653 entries). All 21 keys are present on 100% of records.

| Key | Full meaning | Type | Values / Format |
|---|---|---|---|
| `i` | Identifier | `string` | PubMed ID (PMID, e.g., `"43061946"`) or preprint/source ID. |
| `u` | URL | `string` | Canonical DOI or article URL. |
| `t` | Title | `string` | Paper title. |
| `a` | Authors | `string` | Short author citation (e.g., `"López-Viñas L et al."`). |
| `j` | Journal / source tag | `string` | `""` (7,292) or `"Preprint"` (361). |
| `y` | Year | `string` | 4-digit publication year (`"1956"` to `"2027"`). |
| `dt` | Date | `string` | ISO publication/indexing date (`"YYYY-MM-DD"`), used for chronological sorting. |
| `p` | Population | `string` | `ME/CFS` (5,790), `long COVID` (1,445), `both` (418). |
| `k` | Kind / article type | `string` | `primary` (4,269), `review` (1,020), `commentary` (718), `trial` (534), `no-abstract` (380), `meta` (276), `case` (273), `protocol` (104), `other` (79). |
| `pp` | Preprint flag | `int` | `0` (7,292 = peer-reviewed/published) or `1` (361 = preprint). |
| `dm` | Domains | `array<string>` | Topic tags: `neuro` (3,887), `trials` (2,660), `epi` (2,614), `muscle-exertion` (2,011), `immune` (1,967), `infection` (1,782), `omics` (1,429), `vascular` (1,046), `endocrine` (407), `genetics` (304), `gut` (260). |
| `c` | Checked / core flag | `int` | `0` (6,735) or `1` (918). |
| `sc` | Screened flag | `int` | `1` (4,260 = AI/curated screening completed) or `0` (3,393 = unscreened metadata only). |
| `rv` | Relevance | `string` | `""` (3,393 unscreened), `related` (2,266), `core` (1,763), `not` (231). |
| `r` | Relation to atlas | `string` | `""` (3,624), `none` (3,446 = Background), `extends` (295), `replicates` (175), `contradicts` (94), `new` (19). |
| `f` | Finding summary | `string` | Concise extracted finding summary (populated for screened papers). |
| `at` | Atlas finding IDs | `array<string>` | Foreign keys pointing to `atlas-data.json` `domains[].findings[].id` (rendered as `/atlas#f-<id>`). |
| `im` | Importance score | `int` | `0` (3,393 unscreened), `1` (3,824), `2` (413), `3` (23 = highest importance). |
| `n` | Sample size | `string` | Free-text sample size (e.g., `"21 vs 21"`), empty if not extracted. |
| `ds` | Design | `string` | Study design label (e.g., `"case-control"`), empty if not extracted. |
| `nt` | Methodological notes | `string` | Concise critique / limitations note (e.g., sample size, PEM criteria, overfitting risk). |

---

### 2.5 `orgs-data.json` — Organizations & Infrastructure Directory (Minified Keys)

Powers the organizations directory on <https://solvingmecfs.org/research>.

**Top-level structure:** `array<object>` (297 entries). All 6 keys are present on 100% of records.

| Key | Full meaning | Type | Values / Format |
|---|---|---|---|
| `n` | Name | `string` | Organization, biobank, cohort, or initiative name. |
| `ty` | Type | `string` | `funder` (50), `patient_org` (36), `research_group` (36), `cohort` (29), `data_portal` (28), `registry` (19), `biobank` (18), `government_plan` (17), `conference` (16), `clinic` (13), `research_network` (13), `initiative` (11), `journal` (5), `industry_sponsor` (3), `trial_network` (3). |
| `c` | Country / region | `string` | Country code or name (e.g., `"US"`, `"UK"`, `"International"`). |
| `st` | Status | `string` | `active` (274), `ended` (10), `unknown` (9), `planned` (4). |
| `d` | Description | `string` | Short summary of scope or relevance to ME/CFS. |
| `u` | URL | `string` | Official website URL (may be empty). |

---

### 2.6 `research-data.json` — Research Projects & Grants Register (Minified Keys)

Powers the projects tracker on <https://solvingmecfs.org/research>. Aggregates 1,930 grants and registered studies from 8 public sources.

**Top-level structure:** `array<object>` (1,930 entries). All 15 keys are present on 100% of records.

| Key | Full meaning | Type | Values / Format |
|---|---|---|---|
| `t` | Title | `string` | Project or study title. |
| `u` | URL | `string` | Upstream grant/registry record URL. |
| `p` | Population | `string` | `long COVID` (1,175), `ME/CFS` (629), `both` (126). |
| `f` | Primary focus flag | `int` | `1` (1,506 = `focus: "primary"`) or `0` (424 = `focus: "related"`); toggled by UI filter `#ff` on `/research`. |
| `o` | Organization | `string` | Host institution / university / sponsor. |
| `c` | Country | `string` | Country name (e.g., `"USA"`, `"Netherlands"`). |
| `pi` | Principal Investigator | `string` | Lead researcher name (may be empty). |
| `fu` | Funder | `string` | Funding agency/institute (e.g., `"NIH NIAID"`). |
| `s` | Start year | `string` | Start year (e.g., `"2026"`). |
| `en` | End year | `string` | End year (e.g., `"2030"`). |
| `st` | Status | `string` | `completed` (1,317), `active` (556), `unknown` (57). |
| `tp` | Topics | `array<string>` | `trials` (1,182), `epi` (518), `neuro` (432), `immune` (299), `omics` (176), `infection` (165), `muscle-exertion` (161), `vascular` (115), `gut` (56), `genetics` (52), `other` (42), `endocrine` (12). |
| `src` | Data source | `string` | `Trials` (1,012), `NIH` (419), `CIHR` (161), `MRR` (149), `UKRI` (77), `PolyBio` (48), `CORDIS` (34), `ISRCTN` (30). |
| `a` | Funding amount | `int` | Funding amount in USD-equivalent (`0` when unreported/not applicable; formatted by UI as `$Xk` / `$X.XM`). |
| `iv` | Intervention | `string` | Intervention name for clinical trial entries (empty for non-interventional grants). |

---

### 2.7 `trials-data.json` — Clinical Treatment Trials Register (Minified Keys)

Powers <https://solvingmecfs.org/trials>. Tracks 1,034 clinical treatment trials (years **1988–2026**) for ME/CFS and long COVID, linked to the 8-step Solving ME/CFS mechanistic model.

**Top-level structure:** `array<object>` (1,034 entries). All 14 keys are present on 100% of records.

| Key | Full meaning | Type | Values / Format |
|---|---|---|---|
| `i` | Trial ID | `string` | Registry identifier (e.g., `"NCT00478465"`, ISRCTN, EUCTR, or internal ID). |
| `u` | URL | `string` | Registry or publication URL. |
| `t` | Trial acronym / title | `string` | Short trial name (e.g., `"CFS201"`); may be `""` (UI falls back to `x`). |
| `x` | Intervention | `string` | Tested drug, supplement, device, or therapy (e.g., `"valganciclovir"`). |
| `c` | Category | `string` | `behavioural/rehab` (399), `other` (216), `supplement` (121), `device/neuromodulation` (88), `immunomodulator` (81), `metabolic/mitochondrial` (53), `autonomic/vasoactive` (29), `antiviral` (22), `microbiome` (13), `apheresis/immunoadsorption` (12). |
| `p` | Population | `string` | `long COVID` (622), `ME/CFS` (372), `both` (40). |
| `d` | Design | `string` | `RCT-placebo` (305), `single-arm` (233), `RCT-usual-care` (198), `RCT-active` (172), `crossover` (61), `open-label` (37), `RCT-unspecified` (21), `n-of-1` (5), `unclear` (2). |
| `b` | Blinded | `int` | `0` (536 = unblinded/unknown) or `1` (498 = blinded). |
| `n` | Sample size | `int` | Enrolled/planned participant count (`0` when unreported). |
| `y` | Year | `int \| string` | Start or publication year (1988–2026); note mixed type (`int` or `""` when missing). |
| `r` | Result | `string` | `positive` (332), `unreported-after-completion` (257), `pending` (188), `null` (101), `mixed` (86), `feasibility-only` (28), `withdrawn` (22), `not-assessable` (18), `negative/harm` (2). |
| `s` | Result summary | `string` | Concise outcome note (e.g., effect size, p-value, or `"No results yet"`). |
| `v` | Verified flag | `int` | `1` (548 = result verified against primary source) or `0` (486 = unverified; rendered with `*` on the site). |
| `st` | Model steps | `array<int>` | Step numbers (`1`–`8`) in the Solving ME/CFS mechanistic model (`/model#step-N`) targeted by the intervention. |

---

## 3. Upstream GitHub Source Datasets (`data/solvingmecfs.org/github/`)

Mirrored from `https://raw.githubusercontent.com/michaeljelly/solvingmecfs/main/`. These files provide unminified schemas, editorial/mechanistic models, treatment syntheses, funding calls, and cohort metadata not served as standalone endpoints on `solvingmecfs.org`.

### 3.1 Inventory

| Local path (under `data/solvingmecfs.org/github/`) | Size (bytes) | Top-level type | Record count | Primary content |
|---|---:|---|---:|---|
| [`site-src/data/graph.json`](solvingmecfs.org/github/site-src/data/graph.json) | 32,974 | `object` | 8 steps, 10 edges, 12 constraints, 10 questions, 5 experiments | Core mechanistic model & cross-site causal graph |
| [`site-src/data/treatments.json`](solvingmecfs.org/github/site-src/data/treatments.json) | 111,927 | `object` | 10 groups, 61 treatments | Curated ME/CFS treatment evaluations (evidence, risks, cost, verdicts) |
| [`site-src/data/funding.json`](solvingmecfs.org/github/site-src/data/funding.json) | 83,853 | `object` | 49 funding calls | Active/recurring ME/CFS & long COVID research funding opportunities |
| [`site-src/data/projects.json`](solvingmecfs.org/github/site-src/data/projects.json) | 1,388,740 | `object` | 1,930 projects | Full unminified source for `research-data.json` |
| [`site-src/data/project-counts.json`](solvingmecfs.org/github/site-src/data/project-counts.json) | 181 | `object` | 12 topics | Precomputed active project counts by topic |
| [`site-src/data/trials.json`](solvingmecfs.org/github/site-src/data/trials.json) | 1,629,179 | `object` | 1,034 trials | Full unminified source for `trials-data.json` (39 fields + `meta`) |
| [`site-src/data/trials-live.json`](solvingmecfs.org/github/site-src/data/trials-live.json) | 138,343 | `object` | 179 trials | Active/recruiting clinical trials keyed by registry ID |
| [`site-src/data/trials-watch.json`](solvingmecfs.org/github/site-src/data/trials-watch.json) | 12,681 | `object` | 23 watched trials, 3 tiers | Hand-curated priority trials & promising treatment tiers |
| [`kb/cohorts.json`](solvingmecfs.org/github/kb/cohorts.json) | 744,344 | `array` | 400 cohorts | Full ME/CFS cohorts knowledge base (263 curated, 137 atlas stubs) |
| [`treatme/treatme.json`](solvingmecfs.org/github/treatme/treatme.json) | 53,702 | `object` | 184 rows | Structured extraction of TREATME patient survey (Eckey 2025, PNAS) |
| [`treatme/map.json`](solvingmecfs.org/github/treatme/map.json) | 1,945 | `object` | 33 mappings | Maps `treatments.json` IDs to `treatme.json` row names |
| [`lit/library.json`](solvingmecfs.org/github/lit/library.json) | 15,489,221 | `array` | 7,623 papers | Full unminified literature metadata (**includes copyrighted `abstract` — see Section 5**) |

### 3.2 Key Schemas

- **`site-src/data/graph.json`**: Top-level keys `about`, `grades` (6 grades: `replicated`, `several`, `early`, `lc-only`, `contested`, `inferred`), `steps` (8 mechanistic model steps `n: 1..8`, each with `name`, `gloss`, `claim`, `disproof`, `found`, `found_note`, `evidence[]`, `tension[]`, `weak[]`, `hypotheses[]`), `edges` (10 causal links `{from, to, status, note}`), `constraints` (12 empirical constraints `{fact, findings[], fit, how}`), `questions` (10 open questions `{id, title, grade, steps[], test, unknown, links[]}`), `small_questions` (5 focused follow-ups), and `experiments` (5 proposed decisive experiments `e1..e5` `{id, title, body, decides, hypotheses[], questions[], steps[]}`).
- **`site-src/data/treatments.json`**: Top-level keys `updated` (`"2026-10-29"`), `groups` (10 therapeutic categories `{id, title, intro}`), and `treatments` (61 entries). Each treatment has `id`, `name`, `group`, `access` (`prescription`: 20, `specialist`: 15, `OTC`: 14, `trial`: 7, `unregulated`: 5), `evidence` (`rct-negative`: 20, `rct-mixed`: 17, `case-series`: 8, `rct-positive`: 6, `open-label`: 4, `mechanistic`: 3, `none`: 3), `evidence_caveat` (4/61), `evidence_line`, `verdict` (`trial-only`: 22, `try`: 11, `doctor`: 11, `avoid`: 9, `specialist`: 8), `cost`, `risks`, `severe_note`, `what_it_does`, `who_it_might_suit`, `model_rationale`, `links` (model steps `1..8`), `hypotheses[]`, `pending`, and `refs[]`.
- **`site-src/data/funding.json`**: Top-level keys `title`, `as_of` (`"2026-10-29"`), `scope`, `field_notes`, `blocked_sites` (7 funder sites blocked to automated checks), and `calls` (49 entries with `id`, `funder`, `call_name`, `status`, `mecfs_specificity`, `type[]`, `amount{min,max,currency,text}`, `deadline{date,text}`, `duration`, `eligibility{}`, `fit[]`, `fit_notes`, `url`, `verification{}`).
- **`site-src/data/projects.json`**: Top-level keys `meta{generated, sources, topics}` and `projects` (1,930 unminified records corresponding to `research-data.json`). Adds full ISO dates (`start`, `end`), `amount_usd`, `focus` (`primary`: 1,506 / `related`: 424), `areas[]`, `kind`, `n`, `source_label`, `years[]`, and for trial entries (`source == "Trials"`): `acronym`, `cities[]`, `iclass`, `intervention`, `last_update`, `n_sites`, `phase`, `registry_status`, `result_note`, `stage`, and `trial_url`.
- **`site-src/data/project-counts.json`**: Flat map of 12 topic slugs (`neuro`, `omics`, `muscle-exertion`, `epi`, `trials`, `infection`, `immune`, `gut`, `vascular`, `genetics`, `other`, `endocrine`) to integer counts.
- **`site-src/data/trials.json`**: Top-level keys `meta` (9 keys documenting `generated`, `count`, `result_values`, `result_value_notes`, `model_steps_key`, `exclusions_ctgov`, `registry_screening`, `forced_includes_from_publications`) and `trials` (1,034 unminified records corresponding to `trials-data.json`). Adds 25+ fields not in the minified site file: `all_ids[]`, `doi`, `pmid`, `publications[]`, `primary_outcome`, `masking`, `n_planned`, `n_actual`, `phase`, `platform`, `preprint_only`, `primary_completion`, `completion`, `start`, `registry`, `registry_design`, `has_results_posted`, `result_source`, `severity_included` (`not stated`: 1,002, `severe excluded`: 21, `severe included`: 11), `sponsor`, `country[]`, `status`, `why_stopped`, and `title`.
- **`site-src/data/trials-live.json`**: Top-level keys `meta{generated, note}` and `trials` (object mapping 179 active trial registry IDs to live registry metadata).
- **`site-src/data/trials-watch.json`**: Top-level keys `note`, `promising` (3 evidence tiers `{tier, blurb, ids[]}` referencing `treatments.json`), and `watch` (object mapping 23 priority trial IDs to hand-written watch notes).
- **`kb/cohorts.json`**: Array of 400 cohorts (`curation_level`: `curated` 263, `atlas_stub` 137) — the full source behind `cohorts-severity.json`. Key fields: `cohort_id`, `name`, `aliases[]`, `population`, `country`, `lead_group`, `setting`, `case_definitions`, `control_types`, `n_cases`, `n_controls`, `pct_female`, `age`, `illness_duration`, `onset_trigger`, `prospective_pre_illness`, `includes_severe`, `includes_early_onset_lt2y`, `sample_types`, `sampling_timing`, `data_types`, `access`, `overlap_group`, `dataset_ids[]`, `inventory_ids[]`, `pmids[]`, `dois[]`, `cites[]`, `source_urls[]`, `source_url_checks[]`, plus full severity fields (`n_mild`..`n_bedbound`, `severity_basis_type`, `severity_counts_raw`, `severity_scale`, `severity_subsets[]`).
- **`treatme/treatme.json` & `treatme/map.json`**: `treatme.json` has `source{cite, url, table}` (Eckey et al. 2025, PNAS, Suppl. Table 2) and `rows` (184 patient-rated treatment entries). `map.json` maps 33 `treatments.json` IDs (e.g., `"pacing-heart-rate"`) to arrays of exact `treatme.json` row keys (e.g., `["Pacing"]`).
- **`lit/library.json`**: Array of 7,623 unminified bibliographic records (source for `library-data.json`, slightly trailing the live build by 30 records). Adds `pmid`, `pmcid`, `doi`, `preprint_doi`, `cites` (citation count), `oa` (open-access flag: 2,811 true), `mesh[]`, `kw[]`, `lang`, `pubtypes[]`, `src` (`MED`: 6,919, `PPR`: 356, `PMC`: 153, `PAT`: 101, `ETH`: 80, etc.), and `abstract` (6,277 non-empty publisher abstracts). Note: AI screening fields (`sc`, `rv`, `r`, `f`, `at`, `im`, `n`, `ds`, `nt`) live in the compiled `library-data.json`, not in `lit/library.json`.

---

## 4. Cross-File Relationships

```text
atlas-data.json
  ├── domains[].domain  <──────────────>  library-data.json[].dm[]
  │                                       research-data.json[].tp[] / projects.json[].topics[]
  ├── domains[].findings[].id  <───────>  library-data.json[].at[]
  │                                       graph.json (steps[].evidence/tension/weak, constraints[].findings)
  └── hypotheses[].id  <───────────────>  domains[].findings[].hypotheses[]
                                          graph.json (steps[].hypotheses, experiments[].hypotheses)
                                          treatments.json[].hypotheses[]

graph.json
  └── steps[].n (1..8)  <──────────────>  trials-data.json[].st[] / trials.json[].model_steps[]
                                          treatments.json[].links[]

treatments.json
  └── treatments[].id  <───────────────>  trials-watch.json.promising[].ids[]
                                          treatme/map.json (keys) ──> treatme/treatme.json.rows

catalogue.json
  └── cohort_ids[]  <──────────────────>  cohorts-severity.json.cohorts[].id
                                          kb/cohorts.json[].cohort_id (and reverse via dataset_ids[])

trials-data.json (minified) <══ 1:1 ══>  site-src/data/trials.json (full)
  └── u / i  <─────────────────────────>  research-data.json / projects.json (where src == "Trials")
                                          trials-live.json / trials-watch.json (keys)

library-data.json (minified + screened) <-> lit/library.json (unminified + MeSH/OA/abstracts, join on id/pmid)
```

---

## 5. Practical Usage Notes & Caveats

1. **Handling minified keys:** `library-data.json`, `orgs-data.json`, `research-data.json`, and `trials-data.json` use 1–3 character keys. When ingesting into SAMI's MariaDB Library (`library.samilab.io`) or Python analysis scripts, map them to explicit column names using the tables in Section 2.
2. **Mixed types & empty sentinels:**
   - In `trials-data.json`, `y` can be an integer (`2007`) or an empty string (`""`); always coerce defensively (`int(x["y"]) if str(x["y"]).isdigit() else None`).
   - In `trials-data.json` and `research-data.json`, numeric fields (`n`, `a`) use `0` to mean "unknown/not applicable", not necessarily a literal zero.
   - In `cohorts-severity.json`, missing counts are JSON `null`.
3. **Screening & verification filters:**
   - In `library-data.json`, filter `sc == 1` to restrict to screened papers with extracted findings (`f`) and methodological notes (`nt`), and `rv == "core"` for core ME/CFS literature.
   - In `trials-data.json`, filter `v == 1` when you only want outcomes verified against a published report (486/1,034 entries have `v == 0`).
   - In `atlas-data.json`, check `verified == true` on individual `studies[]` / `contradicting[]` / `key_refs[]` entries.
4. **Copyright & Open Licensing Compliance (CRITICAL for SAMI):**
   - The 7 live site JSON files (`data/solvingmecfs.org/*.json`) and 11 of the 12 GitHub source files contain only structured metadata, citations, links, and original Solving ME/CFS summaries — no full-text articles or publisher abstracts.
   - **Exception — `github/lit/library.json`:** Contains **6,277 non-empty publisher `abstract` strings**. Under SAMI's Open Licensing rules (`AGENTS.md` §5), copyrighted abstracts must **never** be included in public CC0 metadata exports or republished verbatim. Always strip the `abstract` field before public export or keep `github/lit/library.json` strictly local/internal (and consider excluding raw JSON snapshots from Git via `.gitignore`).
5. **Quick inspection examples (Python / `jq`):**

```bash
# Count ME/CFS core papers in library-data.json
jq '[.[] | select(.p == "ME/CFS" and .rv == "core")] | length' data/solvingmecfs.org/library-data.json

# List all "replicated" findings in atlas-data.json
jq -r '.domains[] | .domain as $d | .findings[] | select(.grade == "replicated") | "\($d)\t\(.id)\t\(.finding)"' data/solvingmecfs.org/atlas-data.json

# Verified placebo-controlled RCTs in ME/CFS
jq '[.[] | select(.p == "ME/CFS" and .d == "RCT-placebo" and .v == 1)] | length' data/solvingmecfs.org/trials-data.json
```

6. **Refreshing the snapshot:** Re-download the 7 URLs listed in Section 1 from `https://solvingmecfs.org/` and update the snapshot date at the top of this file (check `atlas-data.json`'s `built` field to detect upstream updates).
