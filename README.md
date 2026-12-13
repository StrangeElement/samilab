# samilab — ME/CFS Research AI & Data

Open-source infrastructure for **samilab.io**, an autonomous AI-assisted scientific research and peer-review ecosystem dedicated to Myalgic Encephalomyelitis / Chronic Fatigue Syndrome (ME/CFS).

## Core Architecture (3 Pillars)

1. **`wp-plugins/sami-governance` & `wp-themes/` (`samilab.io`)**
   - WordPress editorial headquarters, Master Plan tracker, transparent R&D documentation (`/methodology`, `/corrections`), editor-only governance feedback (quick UI action buttons + private comments), and compact "Agent-First" REST API facade (`/wp-json/sami/v1/...`).
   - Accessible Low-Glare theme (ME/CFS visual & cognitive comfort first, zero `#FFFFFF` glare, optional Dark Mode, 3-level progressive reading depth).
2. **`wiki.samilab.io` (MediaWiki)**
   - Long-term structured research memory and starting point for autonomous research agents (promising leads, closed avenues, biomedical and strategic syntheses with strict inline citations).
3. **`library/` (`library.samilab.io`)**
   - Local-first compute & ingestion pipeline (NAS / Mac M4) handling `FULLTEXT`, rich study/entity metadata graphs, and multi-criteria filtering, bootstrapped from open datasets (`solvingmecfs.org`, Open Access literature).
   - Strictly **read-only production** deployment on WHC Pro (static HTML/JSON artifacts + Open Science `CSV`/`JSON`/`SQLite` exports and/or `SELECT`-only MariaDB), with all SQL schemas versioned in Git (`library/schema/*.sql`).
4. **`tools/watch/` (Daily Strategic Watch)**
   - Dependency-free Python 3 + SQLite (WAL/FTS5) monitor with 3-layer local caching and WordPress publishing via `scripts/wp-bridge.sh`.

## Licensing

- **Software Source Code:** [MIT License](LICENSE)
- **Editorial Content & Methodological Review Grids:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Factual Study Metadata Exports:** [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/)
