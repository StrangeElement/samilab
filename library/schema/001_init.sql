-- ============================================================================
-- samilab.io — Scientific Library Initial Schema (MariaDB 10.11 LTS)
-- File: library/schema/001_init.sql
-- License: MIT License (Source Code & DDL)
-- Language: 100% Standard English
--
-- Architecture & Deployment Scope Partitioning:
--   SCOPE A — Public Read-Only Replica (NAS -> WHC Pro SELECT-only sync)
--     Items 1-11b + Item 15 (`v_public_studies_cc0` view).
--     Contains strictly factual metadata (CC0), clean SAMI editorial
--     summaries/review grids (CC BY 4.0), and the semantic entity graph.
--     NEVER stores copyrighted publisher abstracts or FULLTEXT bodies.
--
--   SCOPE B — Local NAS-Only Operational Tables
--     Items 12-14 (`open_access_assets`, `ingestion_jobs`, `agent_messages`,
--     `agent_logs`).
--     NEVER dumped, synced to WHC Pro, or granted to the public SELECT user.
--
-- InnoDB utf8mb4 Index Key Guardrail:
--   MariaDB 10.11 InnoDB limits unprefixed index keys to 3072 bytes
--   (<= 768 characters under utf8mb4). All URL uniqueness constraints use
--   CHAR(64) SHA-256 hash columns, and all indexed VARCHAR columns remain
--   strictly bounded so no index exceeds 768 characters.
-- ============================================================================

SET NAMES utf8mb4;
SET time_zone = '+00:00';

-- ============================================================================
-- SCOPE A — PUBLIC READ-ONLY REPLICA TABLES (NAS -> WHC Pro SELECT-only)
-- ============================================================================

-- 5. Organizations (funders, biobanks, research groups, clinics, networks)
CREATE TABLE IF NOT EXISTS organizations (
    id              INT UNSIGNED NOT NULL AUTO_INCREMENT,
    org_slug        VARCHAR(128) NOT NULL,
    name            VARCHAR(255) NOT NULL,
    org_type        VARCHAR(64) NOT NULL,
    country         VARCHAR(128) NULL,
    status          ENUM('active', 'ended', 'unknown', 'planned') NOT NULL DEFAULT 'active',
    description     TEXT NULL,
    url             VARCHAR(1024) NULL,
    url_hash        CHAR(64) NULL COMMENT 'SHA-256 lowercase hex of canonical url',
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_organizations_slug (org_slug),
    KEY idx_organizations_type_status (org_type, status),
    KEY idx_organizations_country (country),
    KEY idx_organizations_url_hash (url_hash)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 7a. Authors (normalized researcher directory)
CREATE TABLE IF NOT EXISTS authors (
    id              BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    author_slug     VARCHAR(191) NOT NULL,
    full_name       VARCHAR(255) NOT NULL,
    orcid           VARCHAR(32) NULL,
    affiliation     VARCHAR(255) NULL,
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_authors_slug (author_slug),
    UNIQUE KEY uq_authors_orcid (orcid),
    KEY idx_authors_name (full_name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 3. Cohorts (400+ ME/CFS & Long COVID cohort knowledge base)
CREATE TABLE IF NOT EXISTS cohorts (
    id                          INT UNSIGNED NOT NULL AUTO_INCREMENT,
    cohort_slug                 VARCHAR(128) NOT NULL,
    name                        VARCHAR(255) NOT NULL,
    overlap_group               VARCHAR(128) NULL COMMENT 'Shared participant pool key to prevent naive sample-size inflation',
    curation_level              ENUM('curated', 'atlas_stub') NOT NULL DEFAULT 'curated',
    population                  VARCHAR(255) NOT NULL,
    country                     VARCHAR(128) NULL,
    lead_group                  VARCHAR(255) NULL,
    setting                     VARCHAR(128) NULL,
    case_definitions            VARCHAR(255) NULL,
    control_types               VARCHAR(255) NULL,
    n_cases                     INT UNSIGNED NULL,
    n_controls                  INT UNSIGNED NULL,
    pct_female                  DECIMAL(5,2) NULL,
    includes_severe             TINYINT(1) NULL,
    includes_early_onset_lt2y   TINYINT(1) NULL,
    severity_basis_type         ENUM('clinician_or_inclusion', 'self_report', 'mixed', 'unspecified') NOT NULL DEFAULT 'unspecified',
    severity_scale              VARCHAR(255) NULL,
    n_mild                      INT UNSIGNED NULL,
    n_moderate                  INT UNSIGNED NULL,
    n_severe                    INT UNSIGNED NULL,
    n_very_severe               INT UNSIGNED NULL,
    n_housebound                INT UNSIGNED NULL,
    n_bedbound                  INT UNSIGNED NULL,
    sample_types                VARCHAR(255) NULL,
    access_tier                 VARCHAR(128) NULL,
    notes                       TEXT NULL,
    created_at                  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at                  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_cohorts_slug (cohort_slug),
    KEY idx_cohorts_overlap_group (overlap_group),
    KEY idx_cohorts_curation_severe (curation_level, includes_severe),
    KEY idx_cohorts_severity_basis (severity_basis_type)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 4. Datasets (public ME/CFS & Long COVID data catalogue)
CREATE TABLE IF NOT EXISTS datasets (
    id                  INT UNSIGNED NOT NULL AUTO_INCREMENT,
    dataset_slug        VARCHAR(128) NOT NULL,
    name                VARCHAR(255) NOT NULL,
    doi                 VARCHAR(191) NULL,
    source_url          VARCHAR(1024) NOT NULL,
    source_url_hash     CHAR(64) NOT NULL COMMENT 'SHA-256 lowercase hex of source_url',
    data_type           VARCHAR(255) NULL,
    sample_size_text    VARCHAR(255) NULL,
    licence             VARCHAR(128) NOT NULL,
    licence_url         VARCHAR(1024) NULL,
    hosting_status      ENUM('rehosted', 'link_only') NOT NULL DEFAULT 'link_only',
    total_bytes         BIGINT UNSIGNED NOT NULL DEFAULT 0,
    notes               TEXT NULL,
    created_at          TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at          TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_datasets_slug (dataset_slug),
    KEY idx_datasets_source_url_hash (source_url_hash),
    KEY idx_datasets_doi (doi),
    KEY idx_datasets_hosting_status (hosting_status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 1. Studies (canonical literature & preprints — strictly zero copyrighted abstracts)
CREATE TABLE IF NOT EXISTS studies (
    id                      BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    solvingmecfs_id         VARCHAR(64) NULL COMMENT 'Optional upstream solvingmecfs.org stable ID (PMID or PPR ID); NULL if discovered independently by SAMI',
    discovery_origin        ENUM('solvingmecfs', 'sami_watch', 'sami_research', 'epmc', 'pubmed', 'preprint', 'manual') NOT NULL DEFAULT 'solvingmecfs' COMMENT 'First source that introduced this study into SAMI',
    solvingmecfs_synced_at  TIMESTAMP NULL COMMENT 'Last non-destructive sync timestamp from solvingmecfs.org',
    pmid                    VARCHAR(16) NULL,
    pmcid                   VARCHAR(24) NULL,
    doi                     VARCHAR(191) NULL,
    preprint_doi            VARCHAR(191) NULL,
    canonical_url           VARCHAR(1024) NOT NULL,
    canonical_url_hash      CHAR(64) NOT NULL COMMENT 'SHA-256 lowercase hex of canonical_url',
    title                   VARCHAR(1024) NOT NULL,
    authors_short           VARCHAR(512) NULL,
    journal                 VARCHAR(255) NULL,
    pub_year                SMALLINT UNSIGNED NULL,
    pub_date                DATE NULL,
    source_type             VARCHAR(32) NOT NULL DEFAULT 'MED' COMMENT 'MED, PPR, PMC, PAT, ETH, AGR, HIR, CBA',
    population              ENUM('ME/CFS', 'long COVID', 'both', 'other') NOT NULL DEFAULT 'ME/CFS',
    study_kind              ENUM('primary', 'review', 'commentary', 'trial', 'no-abstract', 'meta', 'case', 'protocol', 'other') NOT NULL DEFAULT 'primary',
    is_preprint             TINYINT(1) NOT NULL DEFAULT 0,
    is_open_access          TINYINT(1) NOT NULL DEFAULT 0,
    oa_license              VARCHAR(64) NULL,
    study_design            VARCHAR(128) NULL,
    diagnostic_criteria     VARCHAR(128) NULL,
    requires_pem            TINYINT(1) NULL,
    endpoint_objectivity    ENUM('objective', 'mixed', 'subjective', 'unspecified') NOT NULL DEFAULT 'unspecified',
    is_blinded              TINYINT(1) NULL,
    n_cases                 INT UNSIGNED NULL,
    n_controls              INT UNSIGNED NULL,
    sample_size_text        VARCHAR(128) NULL,
    screening_status        ENUM('unscreened', 'screened', 'excluded') NOT NULL DEFAULT 'unscreened',
    relevance_tier          ENUM('core', 'related', 'not', 'unscreened') NOT NULL DEFAULT 'unscreened',
    importance_score        TINYINT UNSIGNED NOT NULL DEFAULT 0,
    method_tier             ENUM('tier_a', 'tier_b', 'tier_c', 'unrated') NOT NULL DEFAULT 'unrated',
    finding_summary_clean   TEXT NULL COMMENT 'Original SAMI / CC BY 4.0 summary only; never publisher abstract',
    methodological_notes    TEXT NULL COMMENT 'Original SAMI / CC BY 4.0 methodological critique only',
    created_at              TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at              TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_studies_solvingmecfs_id (solvingmecfs_id),
    KEY idx_studies_discovery_origin (discovery_origin),
    KEY idx_studies_canonical_url_hash (canonical_url_hash),
    KEY idx_studies_pmid (pmid),
    KEY idx_studies_pmcid (pmcid),
    KEY idx_studies_doi (doi),
    KEY idx_studies_preprint_doi (preprint_doi),
    KEY idx_studies_filter_gate (population, is_preprint, screening_status, relevance_tier, method_tier, endpoint_objectivity),
    KEY idx_studies_year_importance (pub_year, importance_score)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 2. Trials (clinical treatment trial register across NCT, ISRCTN, EU CTIS, etc.)
CREATE TABLE IF NOT EXISTS trials (
    id                          BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    registry_id                 VARCHAR(64) NOT NULL COMMENT 'Primary NCT/ISRCTN/EUCT/ChiCTR or PMID/DOI fallback ID',
    registry_name               VARCHAR(64) NOT NULL,
    all_ids_json                LONGTEXT NULL COMMENT 'JSON array of all known registry and publication aliases',
    title                       VARCHAR(512) NULL,
    acronym                     VARCHAR(128) NULL,
    url                         VARCHAR(1024) NULL,
    url_hash                    CHAR(64) NULL COMMENT 'SHA-256 lowercase hex of url',
    population                  ENUM('ME/CFS', 'long COVID', 'both', 'other') NOT NULL DEFAULT 'ME/CFS',
    intervention_name           VARCHAR(255) NOT NULL,
    intervention_category       VARCHAR(64) NOT NULL,
    design                      VARCHAR(64) NOT NULL,
    masking                     VARCHAR(128) NULL,
    is_blinded                  TINYINT(1) NOT NULL DEFAULT 0,
    phase                       VARCHAR(64) NULL,
    n_planned                   INT UNSIGNED NULL,
    n_actual                    INT UNSIGNED NULL,
    start_year                  SMALLINT UNSIGNED NULL,
    primary_completion_date     DATE NULL,
    completion_date             DATE NULL,
    registry_status             VARCHAR(64) NULL,
    result_status               ENUM(
                                    'positive',
                                    'unreported-after-completion',
                                    'pending',
                                    'null',
                                    'mixed',
                                    'feasibility-only',
                                    'withdrawn',
                                    'not-assessable',
                                    'negative/harm'
                                ) NOT NULL DEFAULT 'pending',
    result_summary              TEXT NULL,
    has_results_posted          TINYINT(1) NOT NULL DEFAULT 0,
    is_verified                 TINYINT(1) NOT NULL DEFAULT 0,
    severity_included           ENUM('not stated', 'severe excluded', 'severe included') NOT NULL DEFAULT 'not stated',
    primary_outcome             TEXT NULL,
    sponsor_org_id              INT UNSIGNED NULL,
    why_stopped                 TEXT NULL,
    created_at                  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at                  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_trials_registry_id (registry_id),
    KEY idx_trials_url_hash (url_hash),
    KEY idx_trials_filter_gate (population, is_blinded, is_verified, result_status, severity_included),
    KEY idx_trials_category_year (intervention_category, start_year),
    KEY idx_trials_sponsor (sponsor_org_id),
    CONSTRAINT fk_trials_sponsor_org
        FOREIGN KEY (sponsor_org_id) REFERENCES organizations (id)
        ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 6. Grants (funded research projects & registered grants)
CREATE TABLE IF NOT EXISTS grants (
    id                  BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    external_key        VARCHAR(191) NOT NULL,
    title               VARCHAR(512) NOT NULL,
    url                 VARCHAR(1024) NOT NULL,
    url_hash            CHAR(64) NOT NULL COMMENT 'SHA-256 lowercase hex of url',
    source_name         VARCHAR(64) NOT NULL COMMENT 'Trials, NIH, CIHR, MRR, UKRI, PolyBio, CORDIS, ISRCTN',
    population          ENUM('ME/CFS', 'long COVID', 'both', 'other') NOT NULL DEFAULT 'ME/CFS',
    is_primary_focus    TINYINT(1) NOT NULL DEFAULT 1,
    funder_org_id       INT UNSIGNED NULL,
    host_org_id         INT UNSIGNED NULL,
    pi_name             VARCHAR(255) NULL,
    country             VARCHAR(128) NULL,
    start_year          SMALLINT UNSIGNED NULL,
    end_year            SMALLINT UNSIGNED NULL,
    status              ENUM('active', 'completed', 'unknown') NOT NULL DEFAULT 'unknown',
    amount_usd          BIGINT UNSIGNED NULL,
    trial_id            BIGINT UNSIGNED NULL,
    created_at          TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at          TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_grants_external_key (external_key),
    KEY idx_grants_url_hash (url_hash),
    KEY idx_grants_source_status (source_name, status, is_primary_focus),
    KEY idx_grants_funder (funder_org_id),
    KEY idx_grants_host (host_org_id),
    KEY idx_grants_trial (trial_id),
    CONSTRAINT fk_grants_funder_org
        FOREIGN KEY (funder_org_id) REFERENCES organizations (id)
        ON DELETE SET NULL,
    CONSTRAINT fk_grants_host_org
        FOREIGN KEY (host_org_id) REFERENCES organizations (id)
        ON DELETE SET NULL,
    CONSTRAINT fk_grants_trial
        FOREIGN KEY (trial_id) REFERENCES trials (id)
        ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 7b. Study-Author join table (ordered authorship)
CREATE TABLE IF NOT EXISTS study_authors (
    study_id            BIGINT UNSIGNED NOT NULL,
    author_id           BIGINT UNSIGNED NOT NULL,
    author_position     SMALLINT UNSIGNED NOT NULL DEFAULT 1,
    is_corresponding    TINYINT(1) NOT NULL DEFAULT 0,
    PRIMARY KEY (study_id, author_id, author_position),
    KEY idx_study_authors_author (author_id),
    CONSTRAINT fk_study_authors_study
        FOREIGN KEY (study_id) REFERENCES studies (id)
        ON DELETE CASCADE,
    CONSTRAINT fk_study_authors_author
        FOREIGN KEY (author_id) REFERENCES authors (id)
        ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 8. Entities (unified typed semantic graph nodes — 10 types)
-- NOTE: `constraint` nodes mirror `graph.json` baseline constraints and
-- `wiki.samilab.io` formal theory boundary conditions (epistemic strength in
-- `status`: hard_constraint | strong_regularity | provisional; zero Wiki prose).
CREATE TABLE IF NOT EXISTS entities (
    id              BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    entity_slug     VARCHAR(160) NOT NULL,
    entity_type     ENUM(
                        'domain',
                        'modality',
                        'organ',
                        'molecule',
                        'biomarker',
                        'hypothesis',
                        'treatment',
                        'pathway',
                        'finding',
                        'constraint'
                    ) NOT NULL,
    name            VARCHAR(255) NOT NULL,
    description     TEXT NULL,
    evidence_grade  ENUM('replicated', 'several', 'early', 'lc-only', 'contested', 'inferred', 'refuted', 'unrated') NOT NULL DEFAULT 'unrated',
    status          VARCHAR(64) NOT NULL DEFAULT 'active',
    metadata_json   LONGTEXT NULL,
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_entities_slug (entity_slug),
    KEY idx_entities_type_grade (entity_type, evidence_grade),
    KEY idx_entities_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 9. Entity Relations (directed typed edges with provenance — 14 edge types)
CREATE TABLE IF NOT EXISTS entity_relations (
    id                      BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    from_entity_id          BIGINT UNSIGNED NOT NULL,
    relation_type           ENUM(
                                'supports',
                                'contradicts',
                                'replicates',
                                'extends',
                                'tests_hypothesis',
                                'targets_step',
                                'measures_biomarker',
                                'involving_organ',
                                'uses_modality',
                                'funded_by',
                                'derived_from_cohort',
                                'overlaps_with',
                                'constrains',
                                'falsifies'
                            ) NOT NULL,
    to_entity_id            BIGINT UNSIGNED NOT NULL,
    polarity                ENUM('positive', 'negative', 'neutral', 'mixed') NOT NULL DEFAULT 'neutral',
    evidence_grade          ENUM('replicated', 'several', 'early', 'lc-only', 'contested', 'inferred', 'refuted', 'unrated') NOT NULL DEFAULT 'unrated',
    provenance_study_id     BIGINT UNSIGNED NULL,
    provenance_trial_id     BIGINT UNSIGNED NULL,
    notes                   TEXT NULL,
    is_verified             TINYINT(1) NOT NULL DEFAULT 0,
    created_at              TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    KEY idx_er_from_rel_to (from_entity_id, relation_type, to_entity_id),
    KEY idx_er_to_rel (to_entity_id, relation_type),
    KEY idx_er_provenance_study (provenance_study_id),
    KEY idx_er_provenance_trial (provenance_trial_id),
    CONSTRAINT fk_er_from_entity
        FOREIGN KEY (from_entity_id) REFERENCES entities (id)
        ON DELETE CASCADE,
    CONSTRAINT fk_er_to_entity
        FOREIGN KEY (to_entity_id) REFERENCES entities (id)
        ON DELETE CASCADE,
    CONSTRAINT fk_er_provenance_study
        FOREIGN KEY (provenance_study_id) REFERENCES studies (id)
        ON DELETE SET NULL,
    CONSTRAINT fk_er_provenance_trial
        FOREIGN KEY (provenance_trial_id) REFERENCES trials (id)
        ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 10a. Study-Entity Links
CREATE TABLE IF NOT EXISTS study_entity_links (
    study_id            BIGINT UNSIGNED NOT NULL,
    entity_id           BIGINT UNSIGNED NOT NULL,
    role                VARCHAR(64) NOT NULL DEFAULT 'mentions',
    relation_to_entity  ENUM('extends', 'replicates', 'contradicts', 'new', 'none', 'unspecified') NOT NULL DEFAULT 'unspecified',
    provenance          ENUM('sami', 'solvingmecfs', 'imported') NOT NULL DEFAULT 'sami' COMMENT 'Source that created this study-entity link',
    is_verified         TINYINT(1) NOT NULL DEFAULT 0,
    PRIMARY KEY (study_id, entity_id, role),
    KEY idx_sel_entity_rel (entity_id, relation_to_entity),
    KEY idx_sel_provenance (provenance),
    CONSTRAINT fk_sel_study
        FOREIGN KEY (study_id) REFERENCES studies (id)
        ON DELETE CASCADE,
    CONSTRAINT fk_sel_entity
        FOREIGN KEY (entity_id) REFERENCES entities (id)
        ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 10b. Trial-Study Links
CREATE TABLE IF NOT EXISTS trial_study_links (
    trial_id            BIGINT UNSIGNED NOT NULL,
    study_id            BIGINT UNSIGNED NOT NULL,
    link_role           ENUM('primary_result', 'protocol', 'secondary_analysis', 'erratum') NOT NULL DEFAULT 'primary_result',
    is_verified         TINYINT(1) NOT NULL DEFAULT 0,
    PRIMARY KEY (trial_id, study_id, link_role),
    KEY idx_tsl_study (study_id),
    CONSTRAINT fk_tsl_trial
        FOREIGN KEY (trial_id) REFERENCES trials (id)
        ON DELETE CASCADE,
    CONSTRAINT fk_tsl_study
        FOREIGN KEY (study_id) REFERENCES studies (id)
        ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 10c. Trial-Entity Links
CREATE TABLE IF NOT EXISTS trial_entity_links (
    trial_id            BIGINT UNSIGNED NOT NULL,
    entity_id           BIGINT UNSIGNED NOT NULL,
    role                VARCHAR(64) NOT NULL DEFAULT 'targets_step',
    PRIMARY KEY (trial_id, entity_id, role),
    KEY idx_tel_entity (entity_id),
    CONSTRAINT fk_tel_trial
        FOREIGN KEY (trial_id) REFERENCES trials (id)
        ON DELETE CASCADE,
    CONSTRAINT fk_tel_entity
        FOREIGN KEY (entity_id) REFERENCES entities (id)
        ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 10d. Cohort-Dataset Links
CREATE TABLE IF NOT EXISTS cohort_dataset_links (
    cohort_id           INT UNSIGNED NOT NULL,
    dataset_id          INT UNSIGNED NOT NULL,
    PRIMARY KEY (cohort_id, dataset_id),
    KEY idx_cdl_dataset (dataset_id),
    CONSTRAINT fk_cdl_cohort
        FOREIGN KEY (cohort_id) REFERENCES cohorts (id)
        ON DELETE CASCADE,
    CONSTRAINT fk_cdl_dataset
        FOREIGN KEY (dataset_id) REFERENCES datasets (id)
        ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 11. Study Reviews (Step 2 universal methodological peer-review grid — CC BY 4.0)
CREATE TABLE IF NOT EXISTS study_reviews (
    id                          BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    study_id                    BIGINT UNSIGNED NOT NULL,
    reviewer_account            VARCHAR(128) NOT NULL,
    model_tag                   VARCHAR(64) NOT NULL,
    review_status               ENUM('autonomous', 'human_reviewed') NOT NULL DEFAULT 'autonomous',
    blinding_score              TINYINT UNSIGNED NULL COMMENT '0-3 scale; NULL if N/A',
    control_validity_score      TINYINT UNSIGNED NULL COMMENT '0-3 scale; NULL if N/A',
    endpoint_objectivity_score  TINYINT UNSIGNED NULL COMMENT '0-3 scale; NULL if N/A',
    statistical_power_score     TINYINT UNSIGNED NULL COMMENT '0-3 scale; NULL if N/A',
    outcome_switching_flag      ENUM('none', 'suspected', 'confirmed', 'unverifiable') NOT NULL DEFAULT 'unverifiable',
    bias_notes                  TEXT NULL COMMENT 'CC BY 4.0 methodological critique',
    computed_tier               ENUM('tier_a', 'tier_b', 'tier_c', 'unrated') NOT NULL DEFAULT 'unrated',
    reviewed_at                 TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    KEY idx_study_reviews_study (study_id, computed_tier),
    KEY idx_study_reviews_status (review_status, reviewed_at),
    CONSTRAINT fk_study_reviews_study
        FOREIGN KEY (study_id) REFERENCES studies (id)
        ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 11b. External Study Assessments (non-destructive upstream analyses, e.g. solvingmecfs.org — CC BY 4.0)
-- Preserves upstream assessments side-by-side with SAMI's own reviews so late-arriving
-- solvingmecfs.org entries never overwrite SAMI analyses and flag updates for reconciliation.
CREATE TABLE IF NOT EXISTS study_external_assessments (
    id                          BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    study_id                    BIGINT UNSIGNED NOT NULL,
    source_name                 VARCHAR(64) NOT NULL COMMENT 'Upstream catalog identifier (e.g. solvingmecfs)',
    upstream_record_id          VARCHAR(64) NOT NULL COMMENT 'Stable upstream ID in the external source',
    relevance_tier              ENUM('core', 'related', 'not', 'unscreened') NOT NULL DEFAULT 'unscreened',
    importance_score            TINYINT UNSIGNED NOT NULL DEFAULT 0,
    relation_flag               ENUM('none', 'extends', 'replicates', 'contradicts', 'new') NOT NULL DEFAULT 'none',
    finding_summary_ccby        TEXT NULL COMMENT 'Upstream CC BY 4.0 summary (never publisher abstract)',
    methodological_notes_ccby   TEXT NULL COMMENT 'Upstream CC BY 4.0 methodological notes',
    atlas_finding_refs_json     LONGTEXT NULL COMMENT 'JSON array of upstream finding/atlas slugs for additive graph linking',
    upstream_hash_sha256        CHAR(64) NOT NULL COMMENT 'SHA-256 of normalized upstream assessment payload for change detection',
    needs_reconciliation        TINYINT(1) NOT NULL DEFAULT 0 COMMENT 'Set to 1 when upstream changes on a study already reviewed by SAMI',
    reconciled_at               TIMESTAMP NULL,
    last_synced_at              TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    created_at                  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at                  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_sea_study_source (study_id, source_name),
    KEY idx_sea_source_upstream (source_name, upstream_record_id),
    KEY idx_sea_reconciliation (needs_reconciliation, source_name),
    CONSTRAINT fk_sea_study
        FOREIGN KEY (study_id) REFERENCES studies (id)
        ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 15. Public CC0 Factual Metadata View (Scope A)
-- Explicitly omits CC BY 4.0 editorial prose (`finding_summary_clean`,
-- `methodological_notes`) and all Scope B NAS-only internals.
CREATE OR REPLACE VIEW v_public_studies_cc0 AS
SELECT
    id,
    solvingmecfs_id,
    discovery_origin,
    pmid,
    pmcid,
    doi,
    preprint_doi,
    canonical_url,
    canonical_url_hash,
    title,
    authors_short,
    journal,
    pub_year,
    pub_date,
    source_type,
    population,
    study_kind,
    is_preprint,
    is_open_access,
    oa_license,
    study_design,
    diagnostic_criteria,
    requires_pem,
    endpoint_objectivity,
    is_blinded,
    n_cases,
    n_controls,
    sample_size_text,
    screening_status,
    relevance_tier,
    importance_score,
    method_tier,
    created_at,
    updated_at
FROM studies;

-- ============================================================================
-- SCOPE B — LOCAL NAS-ONLY OPERATIONAL TABLES
-- CRITICAL: NEVER dump, sync, or GRANT SELECT on these tables to WHC Pro.
-- ============================================================================

-- 12. Open Access Assets (Scope B — local NAS polite drip-ingestion manifest)
-- Metadata-only pointers (`local_relpath`, `sha256_hex`); never stores raw abstracts or fulltext bodies.
CREATE TABLE IF NOT EXISTS open_access_assets (
    id              BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    study_id        BIGINT UNSIGNED NOT NULL,
    source_api      ENUM('epmc_oa', 'pmc_oai', 'unpaywall', 'biorxiv', 'medrxiv', 'ctgov_v2', 'other') NOT NULL,
    oa_url          VARCHAR(1024) NOT NULL,
    oa_url_hash     CHAR(64) NOT NULL COMMENT 'SHA-256 lowercase hex of oa_url',
    oa_license      VARCHAR(64) NULL,
    local_relpath   VARCHAR(512) NULL COMMENT 'Relative path inside NAS local-only OA vault',
    mime_type       VARCHAR(128) NULL,
    byte_size       BIGINT UNSIGNED NOT NULL DEFAULT 0,
    sha256_hex      CHAR(64) NULL,
    fetch_status    ENUM('queued', 'fetched', 'not_oa', 'blocked', 'failed') NOT NULL DEFAULT 'queued',
    http_etag       VARCHAR(255) NULL,
    fetched_at      TIMESTAMP NULL,
    created_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_oa_assets_study_url (study_id, oa_url_hash),
    KEY idx_oa_assets_status (fetch_status, source_api),
    KEY idx_oa_assets_sha256 (sha256_hex),
    CONSTRAINT fk_oa_assets_study
        FOREIGN KEY (study_id) REFERENCES studies (id)
        ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 13. Ingestion Jobs (Scope B — daily polite drip cron quotas & backoff state)
CREATE TABLE IF NOT EXISTS ingestion_jobs (
    id                  INT UNSIGNED NOT NULL AUTO_INCREMENT,
    source_api          VARCHAR(64) NOT NULL,
    daily_quota         INT UNSIGNED NOT NULL DEFAULT 25,
    items_fetched_today INT UNSIGNED NOT NULL DEFAULT 0,
    cursor_token        VARCHAR(255) NULL,
    last_etag           VARCHAR(255) NULL,
    last_modified_hdr   VARCHAR(128) NULL,
    backoff_until       TIMESTAMP NULL,
    consecutive_errors  SMALLINT UNSIGNED NOT NULL DEFAULT 0,
    status              ENUM('idle', 'running', 'paused', 'backoff', 'error') NOT NULL DEFAULT 'idle',
    last_run_at         TIMESTAMP NULL,
    created_at          TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at          TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_ingestion_jobs_source (source_api),
    KEY idx_ingestion_jobs_status (status, backoff_until)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 14a. Agent Messages (Scope B — async inter-agent handoffs & briefing artifacts)
CREATE TABLE IF NOT EXISTS agent_messages (
    id                  BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    sender_agent        VARCHAR(64) NOT NULL,
    recipient_agent     VARCHAR(64) NOT NULL,
    thread_key          VARCHAR(128) NOT NULL,
    status              ENUM('unread', 'read', 'archived') NOT NULL DEFAULT 'unread',
    payload_json        LONGTEXT NOT NULL,
    created_at          TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    read_at             TIMESTAMP NULL,
    PRIMARY KEY (id),
    KEY idx_agent_messages_recipient (recipient_agent, status, created_at),
    KEY idx_agent_messages_thread (thread_key, created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 14b. Agent Logs (Scope B — chronological execution telemetry)
CREATE TABLE IF NOT EXISTS agent_logs (
    id                  BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    agent_name          VARCHAR(64) NOT NULL,
    model_tag           VARCHAR(64) NOT NULL,
    job_type            VARCHAR(64) NOT NULL,
    level               ENUM('debug', 'info', 'warn', 'error') NOT NULL DEFAULT 'info',
    message             TEXT NOT NULL,
    metadata_json       LONGTEXT NULL,
    created_at          TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    KEY idx_agent_logs_agent_time (agent_name, created_at),
    KEY idx_agent_logs_level_time (level, created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
