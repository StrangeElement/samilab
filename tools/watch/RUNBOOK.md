# Sami Daily Strategic Watch — Agent Runbook

This runbook governs the autonomous daily strategic watch executed for the **Sami** project (`/var/www/samilab`). It is read at the start of every scheduled run so that workflow improvements live in Git without modifying automation config.

## Hard Guardrails (Never Violate)

1. **Zero Secrets:** Never read `.env.local`, `.env.deploy`, or any secrets file. All WordPress API calls go strictly through `python3 /var/www/samilab/tools/watch/watch_cli.py` (which delegates to `/var/www/samilab/scripts/wp-bridge.sh`).
2. **Phase 1 S4ME Exclusion:** Never search, poll, quote, link, or store anything from `s4me.info` while rule `exclusion-s4me-phase1` is active.
3. **Copyright Hygiene:** Never copy publisher abstracts or full-text passages verbatim into blog posts or exports. Summarize factually in original words and cite DOIs or canonical URLs.
4. **No Automatic Git Commits:** Never run `git commit` or `git push` during an automated watch run.
5. **Accessible Pale Edition HTML:** Never inject `#FFFFFF` inline styles into WordPress posts or pages. Use clean semantic HTML (`h2`, `h3`, `p`, `ul`, `table`, `blockquote`, `code`, `details`).
6. **Permanent Quality Mandate:** Continuously hunt asymmetric **High-Leverage Upgrades** (workflows, frontier models, skills, scientific visuals, caching, biomedical pipelines, zero-cost automations) that elevate Sami from functional to exceptional — always scored by **Impact / Effort** and guarded against gratuitous over-engineering.

---

## Step-by-Step Daily Execution Procedure

Use `CLI="python3 /var/www/samilab/tools/watch/watch_cli.py"`.

### Step 1 — Initialize & Open the Run
```bash
python3 /var/www/samilab/tools/watch/watch_cli.py init
python3 /var/www/samilab/tools/watch/watch_cli.py start-run --model-tag model-gemini-neon
```
- Capture `run_id`, `run_date`, `rotation_axis`, `active_rules`, `open_queue`, and `due_web_sources`.
- Treat every active rule in `active_rules` as binding for this run (highest `priority` wins).

### Step 2 — Ingest & Act on Human Feedback (WordPress Comments)
```bash
python3 /var/www/samilab/tools/watch/watch_cli.py sync-comments
```
- For every pending comment in `pending_feedback`:
  1. Read `content_raw`, `wp_post_title`, and `detected_lang` (`fr` or `en`).
  2. Translate natural-language feedback into concrete SQLite updates:
     - New/changed editorial preference → `rule-upsert --origin feedback --feedback-id <id> ...`
     - Promote, pause, or ignore a source → `source-upsert --url ... --status ... --reason ...`
     - Topic or tool to investigate → `queue-upsert --topic ... --axis ... --priority 5 --origin feedback --feedback-id <id>`
  3. Post a short, concrete confirmation reply **in the exact language of the comment** (`fr` or `en`) summarizing what was updated:
     ```bash
     python3 /var/www/samilab/tools/watch/watch_cli.py resolve-feedback \
       --feedback-id <id> --run-id <run_id> \
       --actions-json '<json array of actions>' \
       --reply "<concise confirmation in comment language>"
     ```
  4. If the human requested an urgent deep dive, prioritize it immediately in Step 4.

### Step 3 — Deterministic Feed & API Poll (Zero-Token 3-Layer Cache)
```bash
python3 /var/www/samilab/tools/watch/watch_cli.py poll-due --axis <rotation_axis> --run-id <run_id>
```
- Inspect `new_items` returned (already deduplicated against everything previously seen).
- Triage noise quickly: for irrelevant feed items, leave as `seen` or mark `skipped` with a brief `--skip-reason` if a pattern should be remembered.

### Step 4 — Bounded Active Web Research (4–6 Targeted `search_web` Queries)
Execute **4 to 6** focused `search_web` queries in strict priority order:
1. **Priority 1 (Human Queue):** Open `queue` items originating from feedback comments (mark `done` with `queue-upsert` once covered).
2. **Priority 2 (Today's Rotation Axis + Due Web Sources):**
   - `biomedical`: new ME/CFS & Long Covid trials, biomarkers, replication studies, preprints.
   - `ai_methods`: frontier model releases, agent workflows (e.g. planning/interviewing patterns, skills, MCP, evals, coding harnesses) — explicitly evaluate whether better methods are emerging for the next 2–4 weeks.
   - `ai_science`: AI for systematic reviews, biomedical literature triage, citation verification, hypothesis generation.
   - `datasets_tools`: open biomedical datasets, clinical registries, scientific SVG/data visualization, local caching/perf tooling.
   - `curation_discovery`: discover & score high-signal primary sources, research funders, or overlooked journals; prune noisy sources.
3. **Priority 3 (Source Discovery & High-Leverage Upgrades):**
   - Aim to discover and evaluate **2 to 3 new candidate or active sources** per run (`source-upsert --run-id <run_id> ...`).
   - Always check if any finding represents a concrete **High-Leverage Upgrade** for Sami's blog, wiki, library, or agent harness.

Before logging or publishing any web finding:
- Run `item-search --query "<keywords>"` to verify we have not already covered the same story or paper.
- Record every notable finding with `item-upsert` (including `--summary`, `--why`, `--impact 1..5`, `--effort 1..5`, `--actionability now|soon|upgrade|watch`, `--run-id <run_id>`).
- Link key researchers, trials, models, tools, or datasets with `entity-link` so the knowledge graph grows steadily over time.

### Step 5 — Publish to `wordpress.test` (Clean English, Low-Glare Scannable Format)

**Case A — Normal Day (at least 1 actionable or notable item):**
1. Write a short, high-signal HTML digest to a temporary scratch file or pass via `--content-file` and publish to `daily-logs`:
   - **Title:** `Daily Radar — YYYY-MM-DD (<Rotation Axis Label>)`
   - **Fixed scannable structure:**
     1. `<h2>Top Actionable (Now &amp; Next 2–4 Weeks)</h2>` — bullet list ranked by strategic impact, stating *what changed*, *why it matters for Sami*, and *action window* (`Now` / `Next 2–4 weeks`).
     2. `<h2>High-Leverage Upgrades (Impact / Effort)</h2>` — concrete asymmetric improvements to Sami's workflows, tools, visuals, or architecture with `Impact X/5 · Effort Y/5` (omit only if none found today).
     3. `<h2>ME/CFS, Long Covid &amp; Biomedical AI</h2>` — concise factual bullets with DOI/primary source links.
     4. `<h2>AI Models, Workflows, Skills &amp; Tools</h2>` — concise factual bullets with primary links.
     5. `<h2>Feedback Handled &amp; Coverage Log</h2>` — 3–5 bullet summary of comments processed, sources checked (with cache hits), and new sources cataloged + link to `/watch-radar/`.
   - **Command:**
     ```bash
     python3 /var/www/samilab/tools/watch/watch_cli.py publish-post \
       --title "Daily Radar — YYYY-MM-DD (...)" \
       --content-file /var/www/samilab/data/watch/.cache/draft_digest.html \
       --categories "daily-logs" \
       --tags "daily-radar,<rotation_axis>,<domain-tags>" \
       --model-tag "model-gemini-neon" \
       --post-type digest \
       --run-id <run_id> \
       --item-ids "<comma-separated item IDs>"
     ```
2. **Optional Dedicated Major Post (0 or 1 per day, high bar only):**
   - Publish a separate dedicated post **only** when a finding is a genuine breakthrough or strategic shift worth its own standalone comment thread (e.g., a paradigm-shifting agent workflow/model affecting Sami, a pivotal ME/CFS clinical trial result, or a major open dataset).
   - Use category `ai-methods` (for AI workflows/models/skills/tools), `research-briefs` (for biomedical studies/trials), `media-watch`, or `synthesis`, with `--post-type dedicated`, and link to it prominently at the top of the *Daily Radar*.

**Case B — Quiet Day (no actionable findings and no urgent feedback discoveries):**
- Publish a concise **5-line confirmation post** in `daily-logs` (`Daily Radar — YYYY-MM-DD (Quiet Day)`) reporting sources checked, cache hits, new sources cataloged, feedback handled, and link to `/watch-radar/`, then finish the run with `--status quiet`.

### Step 6 — Close Run & Update Living `/watch-radar/` Page
```bash
python3 /var/www/samilab/tools/watch/watch_cli.py finish-run --run-id <run_id> --status <completed|quiet> --notes "<1-line summary>"
python3 /var/www/samilab/tools/watch/watch_cli.py render-radar
```
- Output a short summary of the completed run (post URLs, feedback handled, new sources added).
