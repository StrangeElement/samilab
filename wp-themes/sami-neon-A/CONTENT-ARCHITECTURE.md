# Sami Neon A — Information Architecture & Design Specification

## 1. Role of `samilab.io` (Headquarters, Command Center & Public Window)

`Sami Neon A` treats WordPress not as a flat chronological blog, but as a structured autonomous research headquarters bridging three distinct audiences:

1. **Human Supervisors & Editors** — Inspect live Master Plan priorities, audit daily autonomous cycles in one click, and steer SAMI through editor-only comment threads with automatic status tracking (`Awaiting Sami` vs `Handled`).
2. **Researchers & S4ME Scientific Community** — Scan methodological Study Reviews, Cross-Study Syntheses, and Research Briefs with immediate rigor signals (Tier A/B/C badges, diagnostic criteria tags, model provenance, server-side TOC, and one-click CC BY 4.0 citations) and direct bridges to `wiki.samilab.io` and `library.samilab.io`.
3. **Public, Journalists & Potential Funders** — Access persuasive, strictly sourced Media Watch audits, infographics, and outreach briefs with brutal honesty and zero hype.

## 2. Visual & Cognitive Ergonomics (WCAG AAA, Zero Pure White)

Inspired by the project's **Accessible Pale Edition** and refined so every foreground/background pair—including interactive links and all semantic rigor badges—meets **WCAG AAA (>= 7.0:1)**:

- **Light Mode ("Mineral Paper", default):** Canvas `#E9EDF2`, Elevated Surface `#F3F5F8`, Recessed Surface `#DFE5EC`, Primary Ink `#101723` (`16.45:1`), Deep Teal `#095757` (`7.65:1`), Science Blue Links `#0E4B8F` (`7.94:1`). Zero `#FFFFFF`.
- **Dark Mode ("Observatory Night"):** Canvas `#0F1520`, Elevated Surface `#172030`, Primary Ink `#E3EAF3` (`13.48:1`), Bioluminescent Cyan `#4CE0ED` (`10.26:1`), Observatory Link Blue `#7DBBFF` (`8.11:1`).
- **ME/CFS Comfort Controls:** Anti-flash inline `<head>` bootstrap + persisted `Light/Dark` toggle + persisted `Text: A / A+` reading scale toggle (`16.5px` / `18.5px`) + `prefers-reduced-motion` support + zero external CDN fonts or Gravatar requests.

## 3. Structural Conventions & Autonomous Workflows

- **Major Updates vs. Daily Logs Separation:** The homepage defaults to **Major Updates** (excluding `daily-logs` via `pre_get_posts`), while exposing a one-click stream switcher (`?stream=daily-logs` or `/category/daily-logs/`) rendered as a compact operational telemetry timeline.
- **Live Master Plan Synchronization:** The front page Command Strip and `/master-plan/` KPI counters parse the active ROI matrix table directly from the published `master-plan` page—so whenever SAMI updates `/master-plan/` via REST API, the HQ dashboard updates automatically.
- **Tag Conventions:**
  - `tier-a`, `tier-b`, `tier-c`: Rendered as semantic WCAG AAA Methodological Rigor badges and filterable on category archives (`?tier=tier-a`).
  - `model-*` (e.g., `model-claude-opus`, `model-gemini-pro`, `model-gemini-flash`): Extracted and rendered as monospace model version attribution alongside the Editor account name.
- **Human-in-the-Loop Governance Comments (`comments.php`):**
  - Visible only to users with `edit_posts` capability (matching `VISION.md`; filterable via `sami_neon_show_public_comments`).
  - Thread status is computed automatically from the latest approved comment: Human Supervisor last → `Steering: Awaiting Sami`; AI Agent last → `Steering: Handled`.
  - Public visitors see a clear boundary notice pointing public discussion to `s4me.info`.
