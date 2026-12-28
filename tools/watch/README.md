# Sami Daily Strategic Watch (`tools/watch/`)

Zero-dependency Python 3 local memory engine, 3-layer cache, and WordPress publishing CLI powering Sami's autonomous daily strategic research radar.

- **License:** MIT License (code & schema); editorial blog outputs under CC BY 4.0; factual metadata under CC0 (strictly excluding copyrighted publisher abstracts).
- **Dependencies:** Python 3 standard library only (`sqlite3`, `urllib`, `xml.etree.ElementTree`, `json`, `hashlib`, `subprocess`).
- **WordPress Auth:** Zero credentials inside `tools/watch/`. Every WordPress REST API call is delegated to `scripts/wp-bridge.sh`.

## Architecture

```text
tools/watch/                   # Tracked in Git (100% English OSS)
├── schema.sql                 # SQLite 3.40+ schema (WAL + FTS5 + lightweight entity graph)
├── seed_sources.json          # Initial open feeds/APIs, permanent mandates, 5-day rotation
├── watch_cli.py               # Zero-dependency CLI & 3-layer cache engine
├── RUNBOOK.md                 # Daily agent operating procedure
├── README.md                  # This documentation
└── tests/
    └── test_watch_cli.py      # Offline stdlib unittest suite

data/watch/                    # Ignored by .gitignore (local runtime state only)
├── sami_watch.db              # SQLite database (WAL mode)
└── .cache/                    # Layer 2 disk TTL cache (*.json, auto-pruned)
```

## 3-Layer Local Cache

1. **Layer 1 (SQLite `sources` & `items`):** Stores HTTP `ETag` and `Last-Modified` headers for conditional requests (`304 Not Modified`), enforces per-source `check_interval_days`, and deduplicates every observed URL via canonicalization (stripping tracking query parameters such as `utm_*`) + SHA-256 `url_hash`.
2. **Layer 2 (`data/watch/.cache/` Disk TTL):** Caches raw feed/API payloads on disk with TTL (12 hours for RSS/Atom feeds, 24 hours for JSON/Atom APIs) so retries or same-day checks avoid redundant network calls. Expired files are pruned automatically on `finish-run` or manually via `cache-prune`.
3. **Layer 3 (`kv_state` Pre-Computed State):** Stores taxonomy term IDs, comment ingestion watermark (`last_wp_comment_id`), rotation pointer, and the SHA-256 hash of `/watch-radar/` so WordPress is updated only when the dashboard content actually changes.

## Quick Start

```bash
# 1. Initialize database and load seed rules/sources (idempotent)
python3 tools/watch/watch_cli.py init

# 2. Check database summary
python3 tools/watch/watch_cli.py status

# 3. Run unit tests
python3 -m unittest discover -s tools/watch/tests -v
```

## Key CLI Subcommands

| Command | Purpose |
| --- | --- |
| `init` | Create SQLite tables (`schema.sql`) and seed initial rules and open sources. |
| `status` | Output database counts, next rotation axis, and last run telemetry. |
| `start-run` | Open a new `runs` record and return active rules, open queue, and due source counts. |
| `sync-comments` | Pull new human comments from WordPress (excluding agent user IDs `3` and `4`) into `feedback`. |
| `resolve-feedback` | Record actions taken, post a reply under the WP comment, and mark feedback `processed`. |
| `poll-due` | Deterministically poll due RSS/Atom/API sources using Layers 1 & 2 cache and return unseen items. |
| `source-upsert` / `source-list` | Add, score, pause, or ignore sources (hard-blocks `s4me.info` while Phase 1 exclusion is active). |
| `item-upsert` / `item-search` / `item-list` | Store discoveries, score Impact/Effort, and run FTS5 full-text search across all seen items. |
| `entity-link` | Upsert researchers, trials, models, tools, or datasets and link typed graph relations. |
| `rule-upsert` / `queue-upsert` | Maintain living editorial rules and prioritized deep-dive queue items. |
| `publish-post` | Publish a protected `watch-alerts` post (auto-tagging `watch-protected`) or dedicated brief to WordPress. |
| `render-radar` | Incrementally create or update the living `/watch-radar/` dashboard page on WordPress. |
| `calibration-audit` | Inspect rejected items (`skip_reason`, `rejection_category`) or flag missed signals to recalibrate the relevance bar. |
| `source-audit` | Compute per-source signal-to-noise ratio and error health to promote reliable sources or pause noisy ones. |
| `backup-db` | Perform a WAL-safe online SQLite hot backup (`sqlite3.Connection.backup()`) used by `scripts/backup-watch-whc.sh`. |
| `finish-run` | Close the run (`completed` or silent `quiet`) and prune expired Layer 2 cache files. |

## Porting to `samilab.io` (Production)

When ready to port from local `wordpress.test` to production `samilab.io`:
1. Point a dedicated production bridge script (`--wp-bridge`) at `samilab.io` using strong Application Passwords stored exclusively in an untracked `600` secrets file.
2. Review `rules` and `sources` via `/watch-radar/` before switching live.
3. Keep `data/watch/` out of Git; export only curated CC0 source metadata if publishing the source registry openly.
