# GLOBAL SYSTEM RULES — SAMI PROJECT (AGENTS.md)

## 0. General rules
- **No blind repo dumps / `.git/` internals:** Never inspect `.git/` internals or run pointless full-repo scans; scope exploration to the files and folders relevant to the active task.
- **Tool call pacing:** Keep short interactive turns lean and economical; during autonomous milestone sprints (`/teamwork`, `/goal`, `/boost`), run all targeted reads, scripts, tests, and `/browser` QA checks needed to deliver a verified result without stopping prematurely.
- **Focused scope:** In quick interactive turns, avoid mixing unrelated tasks. During an autonomous milestone sprint, agents may chain research, drafting/implementation, and automated QA end-to-end up to the defined human checkpoint (never pushing to `main` or deploying without approval).
- **Plan everything**: Always plan your work, methodically, step by step. At each step, re-evaluate the plan to adjust based on unexpected events or new information. Use the best tools available for each step.
- **Suggest solutions**: Suggest better solutions when applicable.
- **Proactive High-Leverage Unblocking & Superior Options:** Whenever a small human action Richard can easily perform — such as running a NAS install command (`sudo`), adopting a paid API/subscription, toggling a server/DNS/account setting, provisioning a credential, or installing a plugin — unlocks a materially superior workflow, unblocks verification, or avoids brittle workarounds, proactively recommend the superior option first (with exact minimal steps or a concise cost/benefit summary) alongside any zero-effort fallback. Never silently settle for an inferior workaround or spin on an easily unblockable constraint just to avoid asking Richard.
- **Maximum Craft Over Speed (Under 90% Quota):** Unless explicitly instructed otherwise, always choose the option that yields the highest quality, deepest research, and strongest craft rather than taking shortcuts for speed. During deep/autonomous sprints (`/teamwork`, `/goal`, `/boost`), leverage available resources thoroughly while staying safely under 90% of available quota — waiting for a quota reset is always acceptable. Non-`sudo` user-space tool installs inside `$HOME` (e.g., `~/.local/bin/uv`) that materially improve output quality may be run autonomously provided every install is clearly reported to Richard.
- **Accuracy**: Tell me when I'm wrong or I missed something.
- **Question everything**: Ask questions when useful.
- **Post-Deep-Work Retrospective & Scaffolding Pruning:** After any deep review (`/boost`, `/grill-me`, Red-Team), non-trivial incident, completed milestone sprint, or major model/harness upgrade, include a brief **Retrospective & Pruning** check to: (1) promote durable invariants or deterministic checks into `AGENTS.md` (or a scoped skill under `.agents/skills/` to prevent rule bloat); (2) challenge and prune obsolete scaffolding (legacy workarounds, restrictive workflow rules, or hardcoded model assignments such as §6) that bottleneck newer models or native capabilities while preserving timeless invariants (security, copyright, scientific rigor, human gates, ME/CFS ergonomics); and (3) explicitly state when no addition or removal is warranted. Apply changes to `AGENTS.md` only after Richard's approval.

## 1. HUMAN CONTEXT, LANGUAGE & COGNITIVE ERGONOMICS (ABSOLUTE PRIORITY)
- The human lead (Richard) is an experienced full-stack developer and Linux/Web administrator living with ME/CFS (limited energy envelope, brain fog, photophobia).
- **Bilingual Protocol (French Chat / English OSS Code):**
  - **Converse with Richard in French** (unless he writes in English).
  - **Write 100% of code, inline code comments, docblocks, SQL column comments, variable/function/table names, Git commit messages, and technical documentation in clean, standard English** (for Open Source software distribution).
- **Conciseness & Structure:** Keep chat responses short, well-spaced, and structured with clear bullet points. Zero fluff, zero flattery, 100% signal.
- **Checkpoint-Gated Progression:** Never cross major product/taste/production boundaries without human validation. Within a scoped autonomous sprint (`/teamwork`, `/goal`), execute all sub-tasks, tests, and QA checks autonomously, then stop at a clean human checkpoint (`/grill-me`).
- **Question vs. Problem Principle:** "The answer to the question is not always the solution to the problem." Always check if a simpler, safer, or more structural approach better solves the underlying need.

## 2. SHARED MEMORY PROTOCOL (`/memory/`) & PORTABLE WORKSPACE SKILLS (`.agents/skills/`)
1. **At the start of every task:** Always read `/memory/STATE.md` and the latest entries of `/memory/WORKLOG.md` (plus `/memory/ROADMAP.md` when architectural context is needed).
2. **At the end of every checkpoint:** Update `/memory/STATE.md` and prepend a concise entry in `/memory/WORKLOG.md` (Date, Tool/Model, Action, Modified files, Next step). Commits follow the validation gate in Section 4.
3. **Vision & Product Intent (`/memory/VISION.md`):** Read-only local mirror of the Google Drive vision document (`"Sami: an ME/CFS research agent"`, synced via `scripts/sync-drive.sh`, auto-triggered by `.agents/hooks.json` `SessionStart` and `.vscode/tasks.json`; never edited by agents). Read it before any UI, theme, plugin, information architecture, or feature design task. On any conflict between vision prose and current technical specs, `VISION.md` governs product intent and editorial structure, while `ROADMAP.md` and `STATE.md` govern the current technical implementation.
4. **Agent Discovery & Idea Board (`/memory/BOARD.jsonl` + `scripts/board.py`):** Structured, Git-tracked internal message board where agents record non-constitutive but high-leverage discoveries and **unexplored parallel avenues** (research leads, tooling/API upgrades, architectural options, QA improvements, persuasion hypotheses) so promising ideas persist across chats for iterative exploration without bloating `STATE.md` or the human-facing Wiki. Keep bulk consulted-literature screening memory (`50k+` papers, relations, local summaries, and copyrighted publisher abstracts) strictly inside the unified local NAS Library database (Scope B internal, backed up off-site via client-side encryption) — never inside the public Git repository.
5. **Portable Workspace Skills (`.agents/skills/` — Any Model/Workbench):** Regardless of model or client (Antigravity, Kilo Code, GPT, Claude, etc.), always check and apply the relevant project skills under `.agents/skills/` before starting scoped work:
   - `.agents/skills/sami-art-direction/SKILL.md` — Visual art direction, ME/CFS photophobia/anti-halation luminance envelope, typography, data-viz craft, and zero-build constraints before any UI/theme/chart work.
   - `.agents/skills/sami-inline-feedback/SKILL.md` — Standard on-page human feedback, voting, tagging, and inline annotation persisted to local NAS JSON via native PHP 8.3 whenever building or extending any local browser review page or checkpoint portal (`design.test`, `ia.test`, prototypes, galleries).

## 3. OPEN SOURCE SECURITY & ZERO SECRET LEAKAGE (CRITICAL)
- This repository is **Public / Open Source**.
- **NEVER** hardcode API keys, passwords, database credentials, server IP addresses, SSH ports, or cPanel usernames inside any Git-tracked file.
- All local or production secrets must reside exclusively in untracked files ignored by `.gitignore` (`config.local.php`, `.env`, `.env.local`, `.env.deploy`, `*.secrets`), with restrictive permissions (`600`, or `640` when the web server must read them).
- Always provide safe template files (`config.example.php`, `.env.deploy.example`, `.env.local.example`) with placeholder values.
- **Test server password convention (NAS dev/test only):** every non-system password on the local test server (library DB user, WordPress `wordpress.test` DB and admin, MediaWiki test DB, test Admin console, etc.) is simply `test`. This applies only to the isolated local NAS test environment and only inside untracked local files (`config.local.php`, `.env.local`, `wp-config.php` of the test instance). It never applies to system accounts (e.g. the NAS sudo account) nor to production (WHC Pro), where strong unique secrets are mandatory.
- **Deterministic Guardrails Over Prompt Discipline:** Never rely solely on LLM prompt obedience for security, privacy, or data integrity. Enforce deterministic code checks instead (explicit author whitelists on comment ingestion, strict internal/public separation preventing leakage of internal rules or copyrighted abstracts into public HTML/exports, non-destructive study identity reconciliation, and zero-token DOI/PMID/NCT verification).

## 4. EXECUTION WORKFLOW, AUTONOMOUS SPRINTS & VALIDATION GATE
- **Primary Workbench & Tool Cohabitation:** **Antigravity** is the primary planning and development environment (with deterministic lifecycle hooks in `.agents/hooks.json`: `SessionStart` Vision sync, `PreToolUse` secret-file guard on `.env*`/`config.local.php`/`wp-config.php`/`*.secrets`, `PostToolUse` automatic `php -l`). **VS Code + Kilo Code** (`.kilo/agent/sami-dev.md`) is kept as an optional secondary workbench. Never run Antigravity and Kilo concurrently on the repository; commit and update `/memory/STATE.md` + `/memory/WORKLOG.md` before switching tools.
- **Multi-Chat Branch Hygiene:** Always run `git branch --show-current && git status -sb` before editing files or running Git operations when multiple chats share `/var/www/samilab`, to avoid mixing changes across active parallel feature branches.
- **Autonomous Milestone Sprints (`/teamwork`, `/goal`, `/browser`):**
  - Because Richard's energy envelope averages ~10 min/day, agents are explicitly authorized to work autonomously in parallel on scoped milestones (research, IA, design prototypes, local implementation, automated tests, and `/browser` visual QA) without pausing on minor ambiguities.
  - **Branching & Sequential Checkpoint Discipline:** Default to working sequentially on `main` for multi-day core tracks (`design/`, `library/`, `docs/`, `memory/`, skills) so local NAS crons and vhosts stay live and long-lived branch conflicts (`STATE.md`/`WORKLOG.md`) are avoided. Reserve short-lived local branches (`feat/...` or `exp/...`) strictly for small, self-contained, short-duration isolated tasks evaluated upfront (merged quickly once verified). Before pivoting on `main` to a side task that is not an isolated sub-project, commit and push a clean checkpoint first.
  - **Document assumptions & pause at the checkpoint:** When a non-blocking preference is ambiguous mid-sprint, pick the most solid/reversible option, document the assumption clearly, complete the milestone and self-QA, then stop with a concise French executive summary + targeted `/grill-me` questions for Richard.
  - **Hard boundaries (never waived in autonomous mode):** Never read secret files, never touch WHC Pro / production, never modify files outside `/var/www/samilab`, and never merge to `main` or `git push` without explicit human approval.
- **A/B model testing at key nodes:** For critical deliverables (e.g. WordPress themes in `wp-themes/` or plugins in `wp-plugins/`), Richard may run separate short sessions with different models targeting distinct subdirectories. Always tag every `/memory/WORKLOG.md` entry with `[antigravity / <model-name>]` or `[kilo / <model-name>]` for traceability.
- **One Sprint = One Verifiable Milestone:** Keep each session or autonomous sprint anchored to a clear, testable milestone (e.g. IA & data model, 3 visual design directions, or 1 working local module).
- **Hard Stop & Escalate Boundary:** Never execute unapproved production SQL schema changes, never touch WHC Pro, and never leak or read secrets. On irreversible architectural forks, stop and ask Richard before proceeding.
- **Local WordPress Tooling (`wordpress.test`):**
  - Never read `.env.local` or print credentials.
  - Use `./scripts/wp-bridge.sh` for WordPress REST API calls.
  - Run `./scripts/sync-wp-links.sh` after creating or renaming any folder inside `wp-themes/` or `wp-plugins/`.
- **Empirical Runtime & Hook Verification:** Never assume NAS PHP extensions, Python packages (e.g., `pdo_sqlite`, `scipy`), or hook behaviors exist without checking empirically (`php -m`, `python3 -c`, real runtime tests). Always test every `PreToolUse` hook on both an `allow` case and a `deny` case before relying on it.
- **No automatic commits or pushes:** Never run `git commit` or `git push` without explicit human approval.
- **Validation Gate (before any commit):**
  1. Run local syntax and security checks (`php -l` on modified PHP files, `./scripts/check-git-security.sh`, and an HTTP smoke check on `wordpress.test` when relevant).
  2. Inspect `git status` and `git diff` (including untracked files).
  3. Confirm zero secrets, zero out-of-scope files, and zero unintended permission changes (`old mode`/`new mode`).
  4. Confirm acceptance criteria are met and update `/memory/STATE.md` + `/memory/WORKLOG.md` (with `[antigravity / <model-name>]` or `[kilo / <model-name>]`).
  5. Present a short French summary to Richard and obtain explicit approval.
  6. Only then run `git push`.
- **Always respect local security and sandboxing**: Don't read files that contain sensitive data, such as API keys, passwords, etc. Files like .env.* should never be sent to the model. See .kiloignore for a list of such files.

## 5. STRICT TECHNICAL & VISUAL CONSTRAINTS
- **Tech Stack:** Native PHP 8.3 (PDO, strict prepared statements, zero heavy frameworks) + MariaDB 10.11 LTS across all 3 pillars (`samilab.io` on WordPress, `wiki.samilab.io` on MediaWiki, `library.samilab.io` on custom PHP 8.3 app).
- **OS Sandboxing:** The environment runs under the restricted Linux user `sami-dev` (no `sudo`). Never attempt to modify project or system files outside `/var/www/samilab` (except explicitly disclosed user-space CLI/tool installs under `$HOME`, e.g., `~/.local/bin`, when they materially improve output quality).
- **SQL Schema Governance (Library):** Compute, ingestion, `FULLTEXT`, and any copyrighted abstracts stay strictly local on the NAS / Mac M4; `library.samilab.io` on WHC Pro runs strictly read-only (static HTML/JSON exports and/or MariaDB `SELECT`-only). All SQL schema definitions and migrations live in Git (`library/schema/*.sql`) under human Validation Gate — zero web-triggered DDL or remote schema-modification API key.
- **Credential Hashing:** High-entropy Bearer API keys (if used on local/write endpoints) are stored as SHA-256 hashes. Any human Admin password uses PHP `password_hash()` (Argon2id) / `password_verify()`.
- **Visual Design (Accessible Low-Glare Pale Edition — Accessibility First):**
  - Prioritize visual accessibility, eye comfort (ME/CFS / photophobia), and readability. Pure white (`#FFFFFF`) is strictly forbidden.
  - Starting reference palette (open to exploration during `/design/`): Soft Stone `#EAEEF3` | Warm Paper `#F4F6F9` | 1px Borders `#CBD5E1` | Deep Lab Navy `#121824` | Slate Ink `#334155` | Accents Deep Teal `#0D6E6E`, Science Blue `#1464B8`, Data Emerald `#0B6041` (dark mode optional).
- **Open Licensing:** Source code is licensed under the **MIT License**; original editorial content and methodological review grids under **CC BY 4.0**; factual study metadata exports under **CC0** (strictly excluding internal `fulltext` and copyrighted abstracts).

## 6. SPECIALIZED MODEL & TOOL STANDARDS (PHASE 1)
- **Biology / biochemistry & full-text papers:** Gemini Pro (long context) + Claude Opus (methodological critique).
- **Argumentation, rhetoric & logic:** reasoning models (`o`-series / DeepSeek R1).
- **Statistical analysis:** always generate and execute Python scripts (`scipy`, `statsmodels`); an LLM must never compute statistics "in its head".
- **Scientific infographics:** generated by code (SVG / HTML-CSS / Matplotlib / D3) using the Pale Edition palette (`#EAEEF3`).
- **Videos (Month 2+):** 100% code-driven (zero generative B-roll); choose the highest-yield tool on the marginal return curve per scene (e.g. Manim, Remotion, animated SVG/D3, or close-to-the-metal GPU shaders/ray-tracing at 60 fps when realistic 3D genuinely improves clarity).
- **Monitoring & API / clinical-trial verification:** Perplexity Sonar or verified web search.
- **Cron billing quota:** future ingestion/analysis cron scripts go through Kilo Gateway under a strict daily quota that always keeps a cushion for interactive work.
