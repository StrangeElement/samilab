---
name: sami-inline-feedback
description: >-
  Standardizes embedded on-page human feedback, voting, dimension tagging, and
  inline annotation persisted directly to local NAS JSON via native PHP 8.3 for
  samilab review portals (design.test, ia.test, prototypes, visual boards,
  comparators, and human checkpoints). Use whenever creating or extending any
  local browser review page or checkpoint portal so Richard can record decisions
  directly on the page instead of copying feedback into chat, and whenever
  reading back or verifying his persisted selections from disk.
---

# samilab Inline Feedback & Local NAS Curation Standard

> **Purpose:** Protect Richard's cognitive energy envelope (~10 min/day) by turning every local review portal (`http://design.test`, `http://ia.test`, future Library/Wiki prototypes, and `/grill-me` boards) into an interactive decision surface where every click saves straight to the NAS and is read directly on disk by any agent — eliminating tedious chat copy-paste.

---

## 1. When to Apply This Skill

Activate this standard automatically whenever building or upgrading a local human-review web surface in `/var/www/samilab`:
- Design mockups, responsive logo scales, infographic galleries, or Stitch exploration boards
- Style, content, or architecture inspiration boards
- Information architecture (`ia/`), taxonomy, or rubric comparators
- Any future local staging/admin review queue that does not already write to WordPress/MariaDB

Do **not** deploy local JSON-file feedback endpoints to public production (`WHC Pro`, which stays strictly read-only for `library.samilab.io` and authenticated WordPress REST for `samilab.io`).

---

## 2. Core UX & Accessibility Contract

Every inline-feedback surface must satisfy all 7 ergonomic rules (alongside `.agents/skills/sami-art-direction/SKILL.md`):

1. **Clear Action Semantics + 1-Line Legend:** Always place a compact 1-line legend immediately below the filter toolbar so every verb is unambiguous on first glance:
   - *Inspirations / Directions:* **`Adopt`** (master direction) · **`Borrow`** (cherry-pick specific tagged elements) · **`Reject`** (avoid this pattern/aesthetic)
   - *Deliverables / Mockups:* **`Approve`** · **`Needs Pass`** (`iterate`) · **`Rethink`** (`rethink`)
   - Clicking an already-selected vote toggles it cleanly back to `unreviewed`.
2. **Dimension Tag Chips with Auto-Promote:** Include 3–4 clickable tags per card (e.g., `Airy Whitespace`, `Quiet > Rows`, `Scorecard Table`). Clicking a tag on an `unreviewed` card automatically promotes status to `borrow` (saving a click).
3. **Zero-Friction Auto-Growing Multi-Line Notes:** Each card MUST use an auto-growing `<textarea rows="1">` (NEVER a single-line `<input type="text">`) that starts compact and expands progressively as lines are added (up to `max-height: 260px` before scrolling), paired with a `Save` button. `Enter` inserts a natural newline; `blur`, `Ctrl+Enter`/`Cmd+Enter`, or `Save` commits immediately to NAS (supporting up to `2000` chars with preserved `\n` newlines). Always run `autoResize()` when populating persisted notes on load so multi-line comments remain completely visible.
4. **Live Status Pill & Non-Blocking Toast:** Show a compact `#sync-pill` in the sticky header (`NAS Synced` / `Saving...` / `Local Browser` offline fallback) and a quiet bottom-right toast (`role="status" aria-live="polite"`) confirming every save.
5. **Shortlist Filters, `+ Add` Drawer & Exports:** Provide live count filter buttons (`All`, `Adopt`, `Borrow`, `Reject`, `Unreviewed`, plus any domain filter), a collapsible `<details>` form to submit new URLs/items straight onto the board, and `Copy Picks (MD)` + `Export JSON` buttons.
6. **CSS `[hidden]` Safety Invariant:** Always include `[hidden] { display: none !important; }` in the portal stylesheet so `display: flex` or `display: grid` containers (such as an empty "Your added references" section) never render visible when `[hidden]` is set.
7. **ME/CFS Accessibility First:** Zero pure white (`#FFFFFF`), strict Mineral-Eucalyptus Light/Dark luminance bounds, `min-height: 34–36px` click targets, visible `2px` `:focus-visible` ring, and graceful `localStorage` fallback when opened via `file://`.

---

## 3. Architecture & Reference Implementation

Follow the proven zero-build, zero-DB native PHP 8.3 pattern already running live on `http://design.test/`:
- **Backend endpoint:** `<portal>/api/<name>.php` — reference: `design/api/curation.php`
- **Frontend controller:** `<portal>/assets/<name>.js` — reference: `design/assets/stage2-curation.js`
- **Stylesheet components:** `<portal>/assets/<name>.css` — reference: `design/assets/stage2.css`
- **Persisted state file (git-ignored):** `<portal>/data/<name>-state.json` (plus tracked `<portal>/data/.gitkeep`, directory mode `775` writable by group `www-data`).

Read [Implementation Blueprint](./references/implementation-blueprint.md) for the exact PHP whitelist/locking rules, JSON schema, `.gitignore` entries, and HTML `data-*` attribute contract before wiring a new portal.

---

## 4. Mandatory Security & Data-Integrity Guardrails

1. **Git Ignore Personal State:** Always add `<portal>/data/*-state.json` and `<portal>/data/*-state.json.tmp.*` to `.gitignore` before writing any state file, so Richard's interactive clicks never dirty `git status` or leak into public commits.
2. **Strict Deterministic Validation (PHP 8.3):**
   - Enforce `declare(strict_types=1);` and `Content-Type: application/json; charset=utf-8`, `Cache-Control: no-store`, `X-Content-Type-Options: nosniff`.
   - Cap POST body (`<= 65536` bytes), validate IDs with `^[a-z0-9][a-z0-9_-]{1,79}$`, enforce explicit action and status whitelists, sanitize control characters and field lengths, and restrict submitted URLs to `http://` or `https://` with a valid host.
   - Persist atomically via unique temp file + `LOCK_EX` + `chmod 0664` + `rename()`.
3. **1:1 Frontend/Backend Enum Parity:** Verify that EVERY `data-vote-action` and `data-mockup-action` string emitted in HTML/JS is explicitly accepted by the PHP endpoint whitelist (never let a UI button trigger HTTP 400).

---

## 5. Agent Read-Back & Non-Destructive Verification Protocol

1. **Reading Richard's Feedback:** When Richard says he has voted or left notes on a portal, read `<portal>/data/<name>-state.json` directly via `read_file`, group items cleanly by `adopt` / `borrow` (with selected tags + notes) / `reject` / `custom_items` / `mockup_feedback`, and feed that structured summary straight into the next design, Stitch, or implementation pass.
2. **Never Wipe Live User Votes During QA:**
   - Before running any automated Chrome/curl POST test against an active portal, check whether `<portal>/data/<name>-state.json` already contains Richard's selections.
   - Test roundtrip persistence using **only** a synthetic test ID (e.g., `qa-smoke-test-only`), verify reload persistence, and then clean up **only** that synthetic test ID (setting it back to `unreviewed` with empty tags/note so PHP removes the key).
   - Never overwrite or truncate the state file during testing.
3. **Pre-Ship Validation Steps:**
   - Run `php -l <portal>/api/<name>.php`.
   - Verify HTTP `GET` returns `{"ok":true,"storage":"nas-php-json",...}` and a synthetic `POST` -> reload -> cleanup roundtrip persists cleanly in real Chrome (using `--host-resolver-rules=MAP <vhost> 127.0.0.1` when testing on the NAS).
   - Confirm `#sync-pill` displays `NAS Synced`, zero console errors, zero broken images, and `./scripts/check-git-security.sh` passes with zero state JSON tracked in Git.
