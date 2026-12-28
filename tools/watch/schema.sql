-- Sami Daily Strategic Watch — SQLite 3 Schema
-- Open Source (MIT License). All comments and identifiers in English.
-- Designed for SQLite 3.40+ with WAL mode, foreign keys, and FTS5 full-text search.

PRAGMA foreign_keys = ON;
PRAGMA journal_mode = WAL;

-- 1. Curated & discovered information sources (Layer 1 cache stores HTTP ETag / Last-Modified)
CREATE TABLE IF NOT EXISTS sources (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    name                TEXT NOT NULL,
    url                 TEXT NOT NULL UNIQUE,
    canonical_domain    TEXT NOT NULL,
    source_type         TEXT NOT NULL CHECK (
                            source_type IN (
                                'rss', 'atom', 'api_epmc', 'api_ctgov',
                                'api_arxiv', 'api_hf_papers', 'api_github',
                                'web', 'newsletter', 'journal', 'registry'
                            )
                        ),
    axis                TEXT NOT NULL CHECK (
                            axis IN (
                                'biomedical', 'ai_methods', 'ai_science',
                                'datasets_tools', 'funding_org', 'general'
                            )
                        ),
    status              TEXT NOT NULL DEFAULT 'active' CHECK (
                            status IN ('active', 'candidate', 'paused', 'ignored')
                        ),
    priority            TEXT NOT NULL DEFAULT 'rotation' CHECK (
                            priority IN ('core', 'rotation', 'low')
                        ),
    trust_score         INTEGER NOT NULL DEFAULT 3 CHECK (trust_score BETWEEN 1 AND 5),
    signal_score        INTEGER NOT NULL DEFAULT 3 CHECK (signal_score BETWEEN 1 AND 5),
    check_interval_days INTEGER NOT NULL DEFAULT 3 CHECK (check_interval_days >= 1),
    etag                TEXT,
    last_modified       TEXT,
    last_checked_at     TEXT,
    next_check_at       TEXT,
    consecutive_errors  INTEGER NOT NULL DEFAULT 0,
    last_error          TEXT,
    notes               TEXT,
    reason              TEXT,
    created_at          TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    updated_at          TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE INDEX IF NOT EXISTS idx_sources_status_next_check
    ON sources (status, next_check_at);
CREATE INDEX IF NOT EXISTS idx_sources_axis_status
    ON sources (axis, status);
CREATE INDEX IF NOT EXISTS idx_sources_domain
    ON sources (canonical_domain);

-- 2. All observed items across deterministic feeds and active web searches (deduplicated)
CREATE TABLE IF NOT EXISTS items (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    source_id           INTEGER REFERENCES sources(id) ON DELETE SET NULL,
    url                 TEXT NOT NULL UNIQUE,
    url_hash            TEXT NOT NULL UNIQUE,
    title               TEXT NOT NULL,
    published_at        TEXT,
    first_seen_at       TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    axis                TEXT NOT NULL DEFAULT 'general' CHECK (
                            axis IN (
                                'biomedical', 'ai_methods', 'ai_science',
                                'datasets_tools', 'funding_org', 'general'
                            )
                        ),
    summary_factual     TEXT,
    why_it_matters      TEXT,
    impact_score        INTEGER CHECK (impact_score IS NULL OR impact_score BETWEEN 1 AND 5),
    effort_score        INTEGER CHECK (effort_score IS NULL OR effort_score BETWEEN 1 AND 5),
    actionability       TEXT NOT NULL DEFAULT 'none' CHECK (
                            actionability IN ('now', 'soon', 'upgrade', 'watch', 'none')
                        ),
    status              TEXT NOT NULL DEFAULT 'seen' CHECK (
                            status IN ('seen', 'shortlisted', 'published', 'skipped', 'bookmarked')
                        ),
    wp_post_id          INTEGER,
    wp_post_type        TEXT CHECK (wp_post_type IS NULL OR wp_post_type IN ('digest', 'dedicated')),
    skip_reason         TEXT,
    rejection_category  TEXT CHECK (
                            rejection_category IS NULL OR rejection_category IN (
                                'incremental', 'wrong_ecosystem', 'low_rigor',
                                'duplicate_angle', 'not_actionable_yet',
                                'low_source_trust', 'other'
                            )
                        ),
    calibration_status  TEXT NOT NULL DEFAULT 'none' CHECK (
                            calibration_status IN ('none', 'missed_signal', 'confirmed_noise')
                        ),
    metadata_json       TEXT,
    updated_at          TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE INDEX IF NOT EXISTS idx_items_status_seen
    ON items (status, first_seen_at DESC);
CREATE INDEX IF NOT EXISTS idx_items_axis_actionability
    ON items (axis, actionability, impact_score DESC);
CREATE INDEX IF NOT EXISTS idx_items_source
    ON items (source_id);
CREATE INDEX IF NOT EXISTS idx_items_calibration
    ON items (status, rejection_category, calibration_status);

-- Full-text search index over seen items to prevent topical repetition and find prior leads
CREATE VIRTUAL TABLE IF NOT EXISTS items_fts USING fts5(
    title,
    summary_factual,
    why_it_matters,
    content='items',
    content_rowid='id'
);

CREATE TRIGGER IF NOT EXISTS items_ai AFTER INSERT ON items BEGIN
    INSERT INTO items_fts(rowid, title, summary_factual, why_it_matters)
    VALUES (new.id, new.title, COALESCE(new.summary_factual, ''), COALESCE(new.why_it_matters, ''));
END;

CREATE TRIGGER IF NOT EXISTS items_ad AFTER DELETE ON items BEGIN
    INSERT INTO items_fts(items_fts, rowid, title, summary_factual, why_it_matters)
    VALUES ('delete', old.id, old.title, COALESCE(old.summary_factual, ''), COALESCE(old.why_it_matters, ''));
END;

CREATE TRIGGER IF NOT EXISTS items_au AFTER UPDATE ON items BEGIN
    INSERT INTO items_fts(items_fts, rowid, title, summary_factual, why_it_matters)
    VALUES ('delete', old.id, old.title, COALESCE(old.summary_factual, ''), COALESCE(old.why_it_matters, ''));
    INSERT INTO items_fts(rowid, title, summary_factual, why_it_matters)
    VALUES (new.id, new.title, COALESCE(new.summary_factual, ''), COALESCE(new.why_it_matters, ''));
END;

-- 3. Lightweight knowledge graph: entities, item-entity mentions, and typed relations
CREATE TABLE IF NOT EXISTS entities (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    slug                TEXT NOT NULL UNIQUE,
    name                TEXT NOT NULL,
    entity_type         TEXT NOT NULL CHECK (
                            entity_type IN (
                                'researcher', 'org', 'trial', 'biomarker', 'drug',
                                'model', 'tool', 'skill', 'dataset', 'concept', 'paper'
                            )
                        ),
    description         TEXT,
    url                 TEXT,
    metadata_json       TEXT,
    created_at          TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    updated_at          TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE INDEX IF NOT EXISTS idx_entities_type
    ON entities (entity_type);

CREATE TABLE IF NOT EXISTS item_entities (
    item_id             INTEGER NOT NULL REFERENCES items(id) ON DELETE CASCADE,
    entity_id           INTEGER NOT NULL REFERENCES entities(id) ON DELETE CASCADE,
    role                TEXT NOT NULL DEFAULT 'mentions',
    PRIMARY KEY (item_id, entity_id, role)
);

CREATE TABLE IF NOT EXISTS entity_relations (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    from_entity_id      INTEGER NOT NULL REFERENCES entities(id) ON DELETE CASCADE,
    relation_type       TEXT NOT NULL CHECK (
                            relation_type IN (
                                'authored_by', 'funded_by', 'supersedes', 'uses',
                                'contradicts', 'replicates', 'integrates_with', 'relates_to'
                            )
                        ),
    to_entity_id        INTEGER NOT NULL REFERENCES entities(id) ON DELETE CASCADE,
    evidence_item_id    INTEGER REFERENCES items(id) ON DELETE SET NULL,
    notes               TEXT,
    created_at          TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    UNIQUE (from_entity_id, relation_type, to_entity_id)
);

-- 4. Human feedback comments ingested from WordPress
CREATE TABLE IF NOT EXISTS feedback (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    wp_comment_id       INTEGER NOT NULL UNIQUE,
    wp_post_id          INTEGER NOT NULL,
    wp_post_title       TEXT,
    author_id           INTEGER NOT NULL,
    author_name         TEXT NOT NULL,
    comment_date        TEXT NOT NULL,
    content_raw         TEXT NOT NULL,
    detected_lang       TEXT NOT NULL DEFAULT 'fr' CHECK (detected_lang IN ('fr', 'en')),
    status              TEXT NOT NULL DEFAULT 'pending' CHECK (
                            status IN ('pending', 'processed', 'ignored')
                        ),
    actions_taken_json  TEXT,
    wp_reply_id         INTEGER,
    processed_at        TEXT,
    created_at          TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE INDEX IF NOT EXISTS idx_feedback_status
    ON feedback (status, wp_comment_id);

-- 5. Living editorial rules, exclusions, and permanent mandates
CREATE TABLE IF NOT EXISTS rules (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    slug                TEXT NOT NULL UNIQUE,
    category            TEXT NOT NULL CHECK (
                            category IN (
                                'mandate', 'editorial', 'exclusion',
                                'source_policy', 'formatting', 'upgrade'
                            )
                        ),
    priority            INTEGER NOT NULL DEFAULT 50 CHECK (priority BETWEEN 1 AND 100),
    rule_text           TEXT NOT NULL,
    active              INTEGER NOT NULL DEFAULT 1 CHECK (active IN (0, 1)),
    origin              TEXT NOT NULL DEFAULT 'seed' CHECK (origin IN ('seed', 'feedback', 'chat')),
    source_feedback_id  INTEGER REFERENCES feedback(id) ON DELETE SET NULL,
    created_at          TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    updated_at          TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE INDEX IF NOT EXISTS idx_rules_active_priority
    ON rules (active, priority DESC);

-- 6. Prioritized deep-dive research queue (human requests take top priority)
CREATE TABLE IF NOT EXISTS queue (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    topic               TEXT NOT NULL,
    axis                TEXT NOT NULL DEFAULT 'general' CHECK (
                            axis IN (
                                'biomedical', 'ai_methods', 'ai_science',
                                'datasets_tools', 'funding_org', 'general'
                            )
                        ),
    rationale           TEXT,
    priority            INTEGER NOT NULL DEFAULT 3 CHECK (priority BETWEEN 1 AND 5),
    status              TEXT NOT NULL DEFAULT 'open' CHECK (
                            status IN ('open', 'in_progress', 'done', 'dropped')
                        ),
    origin              TEXT NOT NULL DEFAULT 'agent' CHECK (origin IN ('feedback', 'agent', 'seed')),
    source_feedback_id  INTEGER REFERENCES feedback(id) ON DELETE SET NULL,
    result_item_id      INTEGER REFERENCES items(id) ON DELETE SET NULL,
    created_at          TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    updated_at          TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE INDEX IF NOT EXISTS idx_queue_status_priority
    ON queue (status, priority DESC, created_at ASC);

-- 7. Daily run telemetry & rotation tracking
CREATE TABLE IF NOT EXISTS runs (
    id                      INTEGER PRIMARY KEY AUTOINCREMENT,
    run_date                TEXT NOT NULL,
    started_at              TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    finished_at             TEXT,
    rotation_axis           TEXT NOT NULL,
    status                  TEXT NOT NULL DEFAULT 'running' CHECK (
                                status IN ('running', 'completed', 'quiet', 'failed')
                            ),
    sources_checked         INTEGER NOT NULL DEFAULT 0,
    cache_hits              INTEGER NOT NULL DEFAULT 0,
    items_discovered        INTEGER NOT NULL DEFAULT 0,
    items_published         INTEGER NOT NULL DEFAULT 0,
    new_sources_added       INTEGER NOT NULL DEFAULT 0,
    feedback_processed      INTEGER NOT NULL DEFAULT 0,
    wp_digest_post_id       INTEGER,
    wp_dedicated_post_ids_json TEXT,
    model_tag               TEXT,
    notes                   TEXT
);

CREATE INDEX IF NOT EXISTS idx_runs_date
    ON runs (run_date DESC, id DESC);

-- 8. Layer 3 pre-computed incremental state (WP IDs, hashes, rotation index, watermarks)
CREATE TABLE IF NOT EXISTS kv_state (
    key                 TEXT PRIMARY KEY,
    value               TEXT NOT NULL,
    updated_at          TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);
