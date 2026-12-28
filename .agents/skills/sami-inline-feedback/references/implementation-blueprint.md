# Implementation Blueprint — `sami-inline-feedback`

Reference production implementation on this repository:
- Endpoint: `design/api/curation.php`
- Client JS: `design/assets/stage2-curation.js`
- Styles: `design/assets/stage2.css`
- Live pages: `design/index.html`, `design/inspirations-style.html`, `design/inspirations-content.html`

---

## 1. Directory Setup & `.gitignore`

```bash
mkdir -p <portal>/api <portal>/data
touch <portal>/data/.gitkeep
chmod 775 <portal>/data
```

Add to repository `.gitignore`:

```gitignore
# Local interactive review state (per-user clicks on NAS, never committed)
<portal>/data/*-state.json
<portal>/data/*-state.json.tmp.*
```

---

## 2. Canonical JSON State Schema (`v1.0.0`)

```json
{
  "schema_version": "1.0.0",
  "updated_at": "2026-12-27T01:04:15+00:00",
  "selections": {
    "item-slug-id": {
      "status": "borrow",
      "tags": ["Airy Whitespace", "Typography"],
      "note": "Short human note on what to borrow",
      "updated_at": "2026-12-27T01:04:15+00:00"
    }
  },
  "custom_items": [
    {
      "id": "custom-20261227010500-a1b2c3",
      "board": "style",
      "title": "Reference Name",
      "url": "https://example.org/best-interior-page",
      "page_label": "Interior scorecard",
      "tags": [],
      "note": "Why it stands out",
      "added_at": "2026-12-27T01:05:00+00:00"
    }
  ],
  "mockup_feedback": {
    "mockup-slug-id": {
      "status": "iterate",
      "note": "Simplify screen 1 for cold readers",
      "updated_at": "2026-12-27T01:06:00+00:00"
    }
  }
}
```

---

## 3. Native PHP 8.3 Endpoint Contract (`<portal>/api/<name>.php`)

- **`GET`:** Loads `<portal>/data/<name>-state.json` (returning clean defaults if absent) and responds `200` with `{"ok": true, "storage": "nas-php-json", "state": ...}`.
- **`POST` (`application/json`, `<= 65536` bytes):** Dispatches strictly on whitelisted `action`:
  1. `set_vote`: `id` (`^[a-z0-9][a-z0-9_-]{1,79}$`), `status` (`adopt | borrow | reject | unreviewed`), `tags` (max 16 unique strings, `<= 48` chars each), `note` (`<= 2000` chars, normalizing `\r\n`/`\r` to `\n`). Deletes key when `status === 'unreviewed' && tags === [] && note === ''`.
  2. `add_item`: `board` (`style | content | both` or domain-specific enum), `title` (`<= 120`), `url` (`<= 400`, strictly `http`/`https` + non-empty host), `page_label` (`<= 80`), `note` (`<= 2000`), `tags`. Auto-creates `selections[id]` as `adopt`.
  3. `delete_custom`: removes matching `custom_items` entry and its `selections[id]`.
  4. `set_mockup_feedback`: `id`, `status` (`approve | iterate | rethink | unreviewed`), `note` (`<= 2000`). Deletes key when `unreviewed` and empty note.
- **Atomic Write:** Encode with `JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE`, write to `$stateFile . '.tmp.' . getmypid() . '.' . bin2hex(random_bytes(4))` with `LOCK_EX`, `chmod($tmp, 0664)`, then `rename($tmp, $stateFile)`.

---

## 4. HTML `data-*` Wiring Contract

### Header Status Pill
```html
<span id="sync-pill" class="sync-pill" aria-live="polite">Connecting...</span>
```

### Curatable Card (`selections` table)
```html
<article class="insp-card" data-item-id="my-reference-slug" data-overlap="0">
  ...
  <div class="curation-controls">
    <div class="vote-row">
      <button type="button" class="vote-btn" data-vote-action="adopt">Adopt</button>
      <button type="button" class="vote-btn" data-vote-action="borrow">Borrow</button>
      <button type="button" class="vote-btn" data-vote-action="reject">Reject</button>
    </div>
    <div class="tag-chips">
      <button type="button" class="tag-chip" data-tag-chip="Typography">Typography</button>
      <button type="button" class="tag-chip" data-tag-chip="Airy Whitespace">Airy Whitespace</button>
    </div>
    <div class="note-row">
      <textarea class="note-input" rows="1" data-note-input placeholder="Your quick take... (Ctrl+Enter to save)" aria-label="Note for item"></textarea>
      <button type="button" class="ctrl-btn" data-note-save>Save</button>
    </div>
  </div>
</article>
```

### Deliverable / Mockup Card (`mockup_feedback` table)
```html
<article class="insp-card" data-mockup-id="mockup-observatory">
  ...
  <div class="curation-controls">
    <div class="vote-row">
      <button type="button" class="vote-btn" data-mockup-action="approve" data-vote-action="adopt">Approve</button>
      <button type="button" class="vote-btn" data-mockup-action="iterate" data-vote-action="borrow">Needs Style Pass</button>
      <button type="button" class="vote-btn" data-mockup-action="rethink" data-vote-action="reject">Rethink</button>
    </div>
    <div class="note-row">
      <textarea class="note-input" rows="1" data-mockup-note placeholder="Direct note... (Ctrl+Enter to save)" aria-label="Note for mockup"></textarea>
      <button type="button" class="ctrl-btn" data-mockup-save>Save</button>
    </div>
  </div>
</article>
```

### Required Toast & CSS Invariants
```html
<div id="s2-toast" class="s2-toast" role="status" aria-live="polite" hidden></div>
```
```css
[hidden] { display: none !important; }
```

---

## 5. Non-Destructive Smoke Test Snippet

Always use a synthetic item ID so real user votes in `*-state.json` are never disturbed:

```bash
curl -sS --resolve design.test:80:127.0.0.1 -X POST http://design.test/api/curation.php \
  -H 'Content-Type: application/json' \
  -d '{"action":"set_vote","id":"qa-smoke-test-only","status":"borrow","tags":["QA"],"note":"ok"}' && \
curl -sS --resolve design.test:80:127.0.0.1 -X POST http://design.test/api/curation.php \
  -H 'Content-Type: application/json' \
  -d '{"action":"set_vote","id":"qa-smoke-test-only","status":"unreviewed","tags":[],"note":""}'
```
