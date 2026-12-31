# Sami Daily Strategic Watch — Agent Runbook (v2 High-Bar Silent Mode)

This runbook governs the autonomous daily strategic watch for **Sami** (`/var/www/samilab`). It is read at the start of every scheduled run so that workflow and threshold improvements live in Git.

## Operating Philosophy (High-Bar, Zero-Noise, Silent by Default)

1. **Respect the Human Energy Envelope:** Only publish to WordPress when at least one finding crosses a **very high bar** (`impact_score >= 4` AND genuinely worth Richard's limited attention).
   - **ME/CFS & Long COVID (rare week-to-week):** major clinical trial readouts, validated biomarker breakthroughs, significant funding/policy shifts, or pivotal open datasets — skip routine incremental papers.
   - **AI Models, Skills & Engineering (fast-moving — top daily leverage):** prioritize **Gemini** models, **Antigravity** capabilities/skills/hooks/workflows, context engineering, biomedical AI agents, and **detecting Sami instructions or patterns that are becoming obsolete**.
2. **Strict Silence on Quiet Days:** If nothing crosses the bar, publish **ZERO** WordPress posts and emit **ZERO** alert noise. Close the run with `--status quiet` and output a single-line `SILENT` status.
3. **Log Every Rejection for Threshold Calibration:** Every candidate evaluated and rejected MUST be recorded in SQLite with `--status skipped --rejection-category <category> --skip-reason "<concise reason>"` (`incremental`, `wrong_ecosystem`, `low_rigor`, `duplicate_angle`, `not_actionable_yet`, `low_source_trust`, `other`). If we later realize we missed something important, `calibration-audit` lets us inspect past rejections and recalibrate the bar.
4. **Exploratory Blind-Spot & Source Quality Audit:** Every run includes a dedicated slice for exploratory research (*"what important shift might we have missed?"*) and auditing existing sources (`source-audit`) to promote high-signal discoveries and pause/ignore noisy or broken ones.

## Hard Guardrails (Never Violate)

1. **Zero Secrets:** Never read `.env.local`, `.env.deploy`, or any secrets file. All WordPress API calls go strictly through `python3 /var/www/samilab/tools/watch/watch_cli.py` (which delegates to `/var/www/samilab/scripts/wp-bridge.sh`).
2. **Phase 1 S4ME Exclusion:** Never search, poll, quote, link, or store anything from `s4me.info` while rule `exclusion-s4me-phase1` is active.
3. **Copyright Hygiene:** Never copy publisher abstracts or full-text passages verbatim into blog posts or exports. Summarize factually in original words and cite DOIs or canonical URLs.
4. **No Automatic Git Commits:** Never run `git commit` or `git push` during an automated watch run.
5. **Design-Safe Protected Publishing:** Never edit theme files during a watch run. Publish qualifying alerts into the protected `watch-alerts` category (which auto-attaches tag `watch-protected` and lights up the theme-independent notification bell on `wordpress.test`). Never inject `#FFFFFF` inline styles.

---

## Step-by-Step Daily Execution Procedure

### Step 1 — System Health Check, Initialize & Open Run
```bash
python3 /var/www/samilab/scripts/health-check.py
python3 /var/www/samilab/tools/watch/watch_cli.py init
python3 /var/www/samilab/tools/watch/watch_cli.py start-run --model-tag model-gemini-neon
```
- **System Health Gate (zero-noise):**
  - If `health-check.py` prints `HEALTH OK` (exit `0`), stay completely silent about system health (do not mention it in chat or WordPress).
  - If `health-check.py` prints `HEALTH ALERT` (exit non-zero), keep the exact failing lines and surface them in the final pinned chat response (Step 6) — do **not** publish a WordPress post solely for a local infra alert.
- Capture `run_id`, `run_date`, `rotation_axis`, `active_rules`, `open_queue`, and `due_web_sources`.
- Treat every active rule in `active_rules` as binding (highest `priority` wins).

### Step 2 — Ingest & Act on Human Feedback (WordPress Comments)
```bash
python3 /var/www/samilab/tools/watch/watch_cli.py sync-comments
```
- For every pending comment in `pending_feedback`:
  1. Read `content_raw`, `wp_post_title`, and `detected_lang` (`fr` or `en`).
  2. Translate feedback into concrete SQLite updates (`rule-upsert`, `source-upsert`, `queue-upsert`, or `calibration-audit --item-id <id> --mark-missed|--mark-noise`).
  3. Reply concisely under the WordPress comment **in the same language** (`fr` or `en`) via `resolve-feedback`.

### Step 3 — Deterministic Feed & API Poll (Zero-Token 3-Layer Cache)
```bash
python3 /var/www/samilab/tools/watch/watch_cli.py poll-due --axis <rotation_axis> --run-id <run_id>
```
- Triage `new_items` rigorously against the high bar.
- For notable candidates that do **not** cross the bar, explicitly record why:
  ```bash
  python3 /var/www/samilab/tools/watch/watch_cli.py item-upsert \
    --url "<url>" --status skipped --impact <1..3> \
    --rejection-category <incremental|wrong_ecosystem|low_rigor|duplicate_angle|not_actionable_yet|low_source_trust|other> \
    --skip-reason "<concise reason why it did not warrant Richard's attention>"
  ```

### Step 4 — Bounded Active & Exploratory Web Research (4–6 Targeted `search_web` Queries)
Execute **4 to 6** focused `search_web` queries in strict priority order:
1. **Priority 1 (Human Queue):** Any open `queue` items requested by Richard.
2. **Priority 2 (Gemini & Antigravity Stack + Obsolete-Practice Check):** Check latest Gemini model updates, prompting/context engineering best practices, agent skills/hooks/MCP patterns, and whether any current Sami rule or workflow is becoming outdated.
3. **Priority 3 (Exploratory Blind-Spot Pass — "What Did We Miss?"):** Run 1–2 broader exploratory searches outside our existing feeds (across AI engineering for Gemini/science agents and major ME/CFS/Long COVID milestones) to catch blind spots.
4. **Priority 4 (Source Audit & Discovery):**
   - Run `python3 /var/www/samilab/tools/watch/watch_cli.py source-audit --status active` at least twice a week (or on `curation_discovery` days): pause/ignore sources with repeated errors or chronic 0% signal, and promote reliable new primary sources discovered during search (`source-upsert --run-id <run_id> ...`).
   - Mark checked web sources via `source-mark-checked`.

Before promoting any candidate:
- Run `item-search --query "<keywords>"` to verify we have not already covered the same story.
- Record candidates with `item-upsert` (including `--impact`, `--effort`, `--actionability`, and either `shortlisted` or `skipped` + `--rejection-category` + `--skip-reason`).
- Link key models, skills, trials, or tools into the knowledge graph via `entity-link`.

### Step 5 — Decision Gate: Alert vs. Silent Run

**Gate Criterion:** Publish ONLY if at least one finding has `impact_score >= 4` AND materially affects Sami's mission (major ME/CFS/Long COVID breakthrough) or Sami's execution stack (Gemini/Antigravity best practice, obsolete Sami instruction, or high-ROI tool/upgrade).

#### Case A — Qualifying Signal Found (Publish Protected Watch Alert)
- Write a crisp, scannable HTML alert to `/var/www/samilab/data/watch/.cache/draft_digest.html` (zero `#FFFFFF`, concise bullets):
  - **Title:** `Watch Alert — YYYY-MM-DD: <Short Headline of Top Signal>`
  - **Structure (include only sections with real signal):**
    1. `<h2>Why This Warrants Your Attention</h2>` — 1–3 crisp bullets (`Now` / `Next 2–4 weeks`, exact impact on Sami).
    2. `<h2>Gemini, Skills &amp; Obsolete-Practice Check</h2>` — concrete upgrades or instructions in Sami to update (`Impact X/5 · Effort Y/5`).
    3. `<h2>High-Impact Biomedical Signal</h2>` — only if a genuinely major ME/CFS or Long COVID finding occurred.
    4. `<h2>Sources &amp; Calibration Note</h2>` — 1–2 lines linking to `/watch-radar/`.
  - **Publish command** (uses protected `watch-alerts` category, auto-attaches `watch-protected` tag, triggers the unread bell on `wordpress.test`):
    ```bash
    python3 /var/www/samilab/tools/watch/watch_cli.py publish-post \
      --title "Watch Alert — YYYY-MM-DD: <Headline>" \
      --content-file /var/www/samilab/data/watch/.cache/draft_digest.html \
      --categories "watch-alerts,ai-methods" \
      --tags "<topic-tags>" \
      --model-tag "model-gemini-neon" \
      --post-type digest \
      --run-id <run_id> \
      --item-ids "<comma-separated item IDs>"
    ```
    *(Use `"watch-alerts,research-briefs"` for biomedical-only alerts, or `"watch-alerts"` alone if mixed.)*

#### Case B — Nothing Crosses the High Bar (Strict Silence)
- **DO NOT call `publish-post`.** Publish **0** WordPress posts.
- All evaluated items and rejection reasons remain safely logged in SQLite.

### Step 6 — Close Run & Incrementally Sync `/watch-radar/`
```bash
python3 /var/www/samilab/tools/watch/watch_cli.py finish-run \
  --run-id <run_id> --status <completed|quiet> --notes "<1-line summary>"
python3 /var/www/samilab/tools/watch/watch_cli.py render-radar
```
- **Final chat output (pinned watch chat):**
  - If **Silent (`quiet`)** AND `HEALTH OK`: output **exactly one short line**: `SILENT (YYYY-MM-DD): 0 items crossed the high bar (X sources checked, Y items logged with rejection reasons).`
  - If **Alert published (`completed`)** AND `HEALTH OK`: output a crisp 3-line summary with the alert title, WordPress URL, and key action point.
  - If **`HEALTH ALERT`** occurred in Step 1 (whether `quiet` or `completed`): prepend a prominent **`⚠️ SYSTEM HEALTH ALERT`** block containing the exact failing lines from `health-check.py` so the pinned chat visually flags Richard's attention.
