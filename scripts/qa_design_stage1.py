#!/usr/bin/env python3
"""
Stage 1 Automated QA Harness for /var/www/samilab/design/.

Runs strictly offline using Python 3 standard library only and verifies:
  1. Zero Pure White (#FFFFFF, #fff, rgb/rgba/hsl pure white, scoped CSS/SVG 'white')
  2. Zero External URLs in HTML/CSS resource references (<link>, <script>, <img>, @import, url())
  3. Local Font Asset Integrity (fonts.css -> existing .woff2 with 'wOF2' magic bytes + manifest/LICENSE)
  4. WCAG 2.1 AA Contrast Verification across Light & Dark palettes (Options A/B/C, Comparator, Base)
  5. Stage 1 Scope & Specimen Content Contract (zero tokens/samilab-tokens.css, zero s4me.info,
     required HTML/doc files, 6 editor actions, Layer 3 <details>, .table-scroll, attrition numbers, PMID)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.parse import unquote

# ---------------------------------------------------------------------------
# Constants & Regex Patterns
# ---------------------------------------------------------------------------

SCAN_EXTENSIONS = {".html", ".css", ".svg", ".js"}

HEX_WHITE_RE = re.compile(r"#(?:ffffff|fff)(?![0-9a-fA-F])", re.IGNORECASE)
RGB_WHITE_RE = re.compile(
    r"rgba?\(\s*255\s*[\s,]\s*255\s*[\s,]\s*255(?:\s*[,/]\s*[^)]*)?\)",
    re.IGNORECASE,
)
HSL_WHITE_RE = re.compile(
    r"hsla?\(\s*0(?:deg)?\s*[\s,]\s*0%\s*[\s,]\s*100%(?:\s*[,/]\s*[^)]*)?\)",
    re.IGNORECASE,
)

# Scoped CSS color properties (excludes white-space, prose, comments, etc.)
CSS_COLOR_DECL_RE = re.compile(
    r"(?:^|[;{\s])"
    r"(?P<prop>color|background(?:-color)?|border(?:-(?:top|right|bottom|left))?(?:-color)?|fill|stroke|stop-color|outline(?:-color)?)"
    r"\s*:\s*(?P<val>[^;}{]+)",
    re.IGNORECASE,
)
JS_STYLE_WHITE_RE = re.compile(
    r"""\b(?:color|background(?:Color)?|border(?:Top|Right|Bottom|Left)?Color|fill|stroke|stopColor|outlineColor)\s*=\s*(?P<q>["'])\s*white\s*(?P=q)""",
    re.IGNORECASE,
)
WORD_WHITE_RE = re.compile(r"(?<![a-zA-Z0-9_-])white(?![a-zA-Z0-9_-])", re.IGNORECASE)
SVG_COLOR_ATTR_RE = re.compile(
    r"""\b(?:fill|stroke|stop-color)\s*=\s*(?P<q>["'])\s*white\s*(?P=q)""",
    re.IGNORECASE,
)
STYLE_ATTR_RE = re.compile(r"""\bstyle\s*=\s*(?P<q>["'])(?P<body>.*?)(?P=q)""", re.IGNORECASE | re.DOTALL)

CSS_COMMENT_RE = re.compile(r"/\*.*?\*/", re.DOTALL)
CSS_IMPORT_RE = re.compile(
    r"""@import\s+(?:url\(\s*)?(?P<q>["']?)(?P<url>[^"')]+)(?P=q)\s*\)?""",
    re.IGNORECASE,
)
CSS_URL_RE = re.compile(
    r"""url\(\s*(?P<q>["']?)(?P<url>[^"')]+)(?P=q)\s*\)""",
    re.IGNORECASE,
)

REQUIRED_ROOT_DOCS = [
    "benchmark.md",
    "DECISIONS.md",
    "index.html",
    "option-a.html",
    "option-b.html",
    "option-c.html",
]

REQUIRED_ASSET_FILES = [
    "assets/fonts.css",
    "assets/base.css",
    "assets/option-a.css",
    "assets/option-b.css",
    "assets/option-c.css",
    "assets/comparator.css",
    "assets/app.js",
]

REQUIRED_OPTION_HTML = ["option-a.html", "option-b.html", "option-c.html"]

REQUIRED_EDITOR_ACTIONS = [
    "approve_publish",
    "request_revision",
    "promote_deep_dive",
    "demote_low_signal",
    "flag_erratum",
    "mark_handled",
]

REQUIRED_ATTRITION_NUMBERS = ["1,034", "412", "168", "105", "69"]
REQUIRED_PMID = "PMID: 38965566"

SURFACES = ["--bg", "--surface", "--surface-alt"]
AA_TEXT_TOKENS = [
    "--text",
    "--text-secondary",
    "--muted",
    "--link",
    "--accent",
    "--accent-alt",
    "--warn",
    "--danger",
]
BADGE_PAIRS = [
    ("--badge-text", "--badge-bg"),
    ("--badge-blue-text", "--badge-blue-bg"),
    ("--badge-warn-text", "--badge-warn-bg"),
    ("--badge-danger-text", "--badge-danger-bg"),
]
UI_3_TO_1_TOKENS = ["--border-strong", "--focus-ring"]


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def strip_css_comments(text: str) -> str:
    """Replace CSS comments with spaces preserving line count."""
    return CSS_COMMENT_RE.sub(lambda m: "\n" * m.group(0).count("\n"), text)


def line_number_at(text: str, index: int) -> int:
    return text.count("\n", 0, index) + 1


def clean_url_path(raw: str) -> str:
    """Strip query parameters and fragment identifiers from a local URL."""
    return raw.split("#", 1)[0].split("?", 1)[0].strip()


def is_external_url(url: str) -> bool:
    u = url.strip().lower()
    return u.startswith(("http://", "https://", "//"))


def resolve_within_design(base_dir: Path, rel_url: str, design_dir: Path) -> Path | None:
    """Resolve rel_url relative to base_dir and verify it does not escape design_dir."""
    cleaned = unquote(clean_url_path(rel_url))
    if not cleaned:
        return None
    if cleaned.startswith("/"):
        candidate = (design_dir / cleaned.lstrip("/")).resolve()
    else:
        candidate = (base_dir / cleaned).resolve()
    design_resolved = design_dir.resolve()
    try:
        candidate.relative_to(design_resolved)
    except ValueError:
        return None
    return candidate


# ---------------------------------------------------------------------------
# Check 1: Zero Pure White
# ---------------------------------------------------------------------------


def check_zero_pure_white(design_dir: Path) -> tuple[bool, list[str]]:
    errors: list[str] = []
    scanned = 0

    for path in sorted(design_dir.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in SCAN_EXTENSIONS:
            continue
        scanned += 1
        rel = path.relative_to(design_dir)
        text = path.read_text(encoding="utf-8", errors="replace")
        ext = path.suffix.lower()

        for pattern, label in (
            (HEX_WHITE_RE, "hex white"),
            (RGB_WHITE_RE, "rgb/rgba white"),
            (HSL_WHITE_RE, "hsl/hsla white"),
        ):
            for m in pattern.finditer(text):
                ln = line_number_at(text, m.start())
                errors.append(f"{rel}:{ln}: forbidden {label} '{m.group(0)}'")

        if ext == ".css":
            css_nocomments = strip_css_comments(text)
            for m in CSS_COLOR_DECL_RE.finditer(css_nocomments):
                val = m.group("val")
                if WORD_WHITE_RE.search(val):
                    ln = line_number_at(css_nocomments, m.start())
                    errors.append(
                        f"{rel}:{ln}: forbidden CSS 'white' in {m.group('prop')}: {val.strip()}"
                    )
        elif ext in {".html", ".svg"}:
            # Check SVG attributes fill/stroke/stop-color="white"
            for m in SVG_COLOR_ATTR_RE.finditer(text):
                ln = line_number_at(text, m.start())
                errors.append(f"{rel}:{ln}: forbidden SVG attribute '{m.group(0)}'")

            # Check inline style="..." attributes for scoped CSS color 'white'
            for m in STYLE_ATTR_RE.finditer(text):
                body = strip_css_comments(m.group("body"))
                for cm in CSS_COLOR_DECL_RE.finditer(";" + body):
                    if WORD_WHITE_RE.search(cm.group("val")):
                        ln = line_number_at(text, m.start())
                        errors.append(
                            f"{rel}:{ln}: forbidden inline style 'white' in {cm.group('prop')}"
                        )

            # Check <style>...</style> blocks inside HTML/SVG
            for sm in re.finditer(r"<style\b[^>]*>(.*?)</style>", text, re.IGNORECASE | re.DOTALL):
                css_block = strip_css_comments(sm.group(1))
                base_line = line_number_at(text, sm.start(1)) - 1
                for cm in CSS_COLOR_DECL_RE.finditer(css_block):
                    if WORD_WHITE_RE.search(cm.group("val")):
                        ln = base_line + line_number_at(css_block, cm.start())
                        errors.append(
                            f"{rel}:{ln}: forbidden <style> CSS 'white' in {cm.group('prop')}"
                        )
        elif ext == ".js":
            for m in JS_STYLE_WHITE_RE.finditer(text):
                ln = line_number_at(text, m.start())
                errors.append(f"{rel}:{ln}: forbidden JS style assignment '{m.group(0)}'")

    if scanned == 0:
        errors.append("No .html/.css/.svg/.js files found under design/ to scan.")

    return len(errors) == 0, errors


# ---------------------------------------------------------------------------
# Check 2: Zero External URLs & Local Resolution
# ---------------------------------------------------------------------------


class ResourceLinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.resources: list[tuple[int, str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        line = self.getpos()[0]
        if t == "link" and "href" in attr_map:
            self.resources.append((line, "link[href]", attr_map["href"]))
        elif t == "script" and "src" in attr_map:
            self.resources.append((line, "script[src]", attr_map["src"]))
        elif t in {"img", "source", "iframe"} and "src" in attr_map:
            self.resources.append((line, f"{t}[src]", attr_map["src"]))


def check_zero_external_urls(design_dir: Path) -> tuple[bool, list[str], int]:
    errors: list[str] = []
    checked_refs = 0

    for html_path in sorted(design_dir.rglob("*.html")):
        rel = html_path.relative_to(design_dir)
        text = html_path.read_text(encoding="utf-8", errors="replace")
        parser = ResourceLinkParser()
        parser.feed(text)
        parser.close()

        for line, kind, url in parser.resources:
            checked_refs += 1
            raw = url.strip()
            if not raw:
                errors.append(f"{rel}:{line}: empty {kind}")
                continue
            if is_external_url(raw) or raw.lower().startswith("data:"):
                errors.append(f"{rel}:{line}: forbidden external/non-file {kind} '{raw}'")
                continue
            if raw.startswith("/"):
                errors.append(f"{rel}:{line}: {kind} must use strictly relative path, got '{raw}'")
                continue
            resolved = resolve_within_design(html_path.parent, raw, design_dir)
            if resolved is None or not resolved.is_file():
                errors.append(f"{rel}:{line}: unresolved {kind} '{raw}'")

    for css_path in sorted(design_dir.rglob("*.css")):
        rel = css_path.relative_to(design_dir)
        raw_text = css_path.read_text(encoding="utf-8", errors="replace")
        text = strip_css_comments(raw_text)

        for pattern, kind in ((CSS_IMPORT_RE, "@import"), (CSS_URL_RE, "url()")):
            for m in pattern.finditer(text):
                checked_refs += 1
                url = m.group("url").strip()
                ln = line_number_at(text, m.start())
                if not url:
                    errors.append(f"{rel}:{ln}: empty CSS {kind}")
                    continue
                if is_external_url(url) or url.lower().startswith("data:"):
                    errors.append(f"{rel}:{ln}: forbidden external/non-file CSS {kind} '{url}'")
                    continue
                if url.startswith("/"):
                    errors.append(f"{rel}:{ln}: CSS {kind} must use relative path, got '{url}'")
                    continue
                resolved = resolve_within_design(css_path.parent, url, design_dir)
                if resolved is None or not resolved.is_file():
                    errors.append(f"{rel}:{ln}: unresolved CSS {kind} '{url}'")

    return len(errors) == 0, errors, checked_refs


# ---------------------------------------------------------------------------
# Check 3: Font Asset Integrity
# ---------------------------------------------------------------------------


def check_font_assets(design_dir: Path) -> tuple[bool, list[str], int]:
    errors: list[str] = []
    fonts_css = design_dir / "assets" / "fonts.css"
    manifest_path = design_dir / "assets" / "fonts" / "FONTS_MANIFEST.json"

    if not fonts_css.is_file():
        errors.append("Missing design/assets/fonts.css")
        return False, errors, 0

    if not manifest_path.is_file():
        errors.append("Missing design/assets/fonts/FONTS_MANIFEST.json")
        return False, errors, 0

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"Invalid FONTS_MANIFEST.json: {exc}")
        return False, errors, 0

    css_text = strip_css_comments(fonts_css.read_text(encoding="utf-8", errors="replace"))
    urls = [m.group("url").strip() for m in CSS_URL_RE.finditer(css_text)]
    if not urls:
        errors.append("assets/fonts.css contains zero url(...) font declarations")

    verified_woff2 = 0
    seen_files: set[Path] = set()

    for url in urls:
        if is_external_url(url):
            errors.append(f"assets/fonts.css has external font url '{url}'")
            continue
        resolved = resolve_within_design(fonts_css.parent, url, design_dir)
        if resolved is None or not resolved.is_file():
            errors.append(f"assets/fonts.css unresolved font url '{url}'")
            continue
        if resolved.suffix.lower() != ".woff2":
            errors.append(f"assets/fonts.css font '{url}' is not .woff2")
            continue
        header = resolved.read_bytes()[:4]
        if header != b"wOF2":
            errors.append(f"Font file '{resolved.relative_to(design_dir)}' invalid magic bytes: {header!r}")
            continue
        verified_woff2 += 1
        seen_files.add(resolved)

    # Verify manifest entries and LICENSE files
    fonts_dir = design_dir / "assets" / "fonts"
    for family, meta in manifest.items():
        fam_dir = fonts_dir / family
        if not fam_dir.is_dir():
            errors.append(f"Missing font family directory: assets/fonts/{family}")
            continue
        lic = fam_dir / "LICENSE"
        if not lic.is_file():
            errors.append(f"Missing LICENSE file for font family '{family}'")
        for entry in meta.get("files", []):
            fpath = fam_dir / entry["file"]
            if not fpath.is_file():
                errors.append(f"Missing manifest font file: assets/fonts/{family}/{entry['file']}")
                continue
            if fpath.read_bytes()[:4] != b"wOF2":
                errors.append(f"Invalid wOF2 header in manifest font: {fpath.relative_to(design_dir)}")
            if "bytes" in entry and fpath.stat().st_size != entry["bytes"]:
                errors.append(
                    f"Byte size mismatch for {fpath.relative_to(design_dir)}: "
                    f"expected {entry['bytes']}, got {fpath.stat().st_size}"
                )
            if fpath.resolve() not in seen_files:
                errors.append(f"Manifest font not declared in fonts.css: {fpath.relative_to(design_dir)}")

    return len(errors) == 0, errors, verified_woff2


# ---------------------------------------------------------------------------
# Check 4: WCAG 2.1 AA Contrast Verification
# ---------------------------------------------------------------------------


def parse_color_to_rgb(value: str) -> tuple[int, int, int] | None:
    v = value.strip()
    m6 = re.fullmatch(r"#([0-9a-fA-F]{6})", v)
    if m6:
        hx = m6.group(1)
        return int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16)
    m3 = re.fullmatch(r"#([0-9a-fA-F]{3})", v)
    if m3:
        hx = m3.group(1)
        return int(hx[0] * 2, 16), int(hx[1] * 2, 16), int(hx[2] * 2, 16)
    mrgb = re.fullmatch(r"rgb\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})\s*\)", v, re.IGNORECASE)
    if mrgb:
        r, g, b = int(mrgb.group(1)), int(mrgb.group(2)), int(mrgb.group(3))
        if all(0 <= c <= 255 for c in (r, g, b)):
            return r, g, b
    return None


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    def lin(c8: int) -> float:
        c = c8 / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast_ratio(c1: tuple[int, int, int], c2: tuple[int, int, int]) -> float:
    l1 = relative_luminance(c1)
    l2 = relative_luminance(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def extract_css_blocks(css_text: str) -> list[tuple[str, str]]:
    """Extract top-level selector { declarations } blocks (ignoring @media/@keyframes wrappers by flattening)."""
    text = strip_css_comments(css_text)
    blocks: list[tuple[str, str]] = []
    i = 0
    n = len(text)
    while i < n:
        brace = text.find("{", i)
        if brace == -1:
            break
        selector = text[i:brace].strip()
        depth = 1
        j = brace + 1
        while j < n and depth > 0:
            if text[j] == "{":
                depth += 1
            elif text[j] == "}":
                depth -= 1
            j += 1
        body = text[brace + 1 : j - 1]
        if selector.startswith("@media") or selector.startswith("@supports"):
            blocks.extend(extract_css_blocks(body))
        else:
            blocks.append((selector, body))
        i = j
    return blocks


def extract_theme_vars(css_text: str) -> tuple[dict[str, str], dict[str, str]]:
    """Return (light_vars, dark_vars) from CSS custom property declarations."""
    light_vars: dict[str, str] = {}
    dark_vars: dict[str, str] = {}
    var_decl_re = re.compile(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;]+);")

    for selector, body in extract_css_blocks(css_text):
        sel_parts = [s.strip() for s in selector.split(",")]
        is_light = any(
            s == ":root" or 'data-theme="light"' in s or "data-theme='light'" in s
            for s in sel_parts
        )
        is_dark = any(
            'data-theme="dark"' in s or "data-theme='dark'" in s
            for s in sel_parts
        )
        if not (is_light or is_dark):
            continue
        parsed = {m.group(1): m.group(2).strip() for m in var_decl_re.finditer(body)}
        if is_light:
            light_vars.update(parsed)
        if is_dark:
            dark_vars.update(parsed)

    # Dark mode inherits unset variables from light/:root defaults
    merged_dark = dict(light_vars)
    merged_dark.update(dark_vars)
    return light_vars, merged_dark


def resolve_token_rgb(token: str, vars_map: dict[str, str], depth: int = 0) -> tuple[int, int, int] | None:
    if depth > 6 or token not in vars_map:
        return None
    val = vars_map[token].strip()
    m_var = re.fullmatch(r"var\(\s*(--[a-zA-Z0-9_-]+)\s*(?:,[^)]+)?\)", val)
    if m_var:
        return resolve_token_rgb(m_var.group(1), vars_map, depth + 1)
    return parse_color_to_rgb(val)


def evaluate_palette(
    label: str,
    vars_map: dict[str, str],
    require_full: bool = True,
) -> tuple[list[dict[str, Any]], list[str]]:
    rows: list[dict[str, Any]] = []
    errors: list[str] = []

    surface_rgbs: dict[str, tuple[int, int, int]] = {}
    for surf in SURFACES:
        rgb = resolve_token_rgb(surf, vars_map)
        if rgb is None:
            if require_full:
                errors.append(f"{label}: missing or non-color surface token {surf}")
        else:
            surface_rgbs[surf] = rgb

    if not surface_rgbs:
        if require_full:
            errors.append(f"{label}: no surface tokens (--bg/--surface/--surface-alt) found")
        return rows, errors

    # 1. Text / semantic tokens vs surfaces (>= 4.5:1)
    for tok in AA_TEXT_TOKENS:
        fg = resolve_token_rgb(tok, vars_map)
        if fg is None:
            if require_full:
                errors.append(f"{label}: missing or non-color token {tok}")
            continue
        ratios = {s: contrast_ratio(fg, bg) for s, bg in surface_rgbs.items()}
        min_surf, min_ratio = min(ratios.items(), key=lambda kv: kv[1])
        ok = min_ratio >= 4.5
        rows.append(
            {
                "check": f"{tok} vs surfaces",
                "min_ratio": min_ratio,
                "target": 4.5,
                "worst": min_surf,
                "ok": ok,
            }
        )
        if not ok:
            errors.append(
                f"{label}: {tok} vs {min_surf} contrast {min_ratio:.2f}:1 < 4.50:1"
            )

    # 2. Badge pairs (>= 4.5:1)
    for fg_tok, bg_tok in BADGE_PAIRS:
        fg = resolve_token_rgb(fg_tok, vars_map)
        bg = resolve_token_rgb(bg_tok, vars_map)
        if fg is None or bg is None:
            if require_full:
                errors.append(f"{label}: missing badge pair {fg_tok} / {bg_tok}")
            continue
        ratio = contrast_ratio(fg, bg)
        ok = ratio >= 4.5
        rows.append(
            {
                "check": f"{fg_tok} / {bg_tok}",
                "min_ratio": ratio,
                "target": 4.5,
                "worst": bg_tok,
                "ok": ok,
            }
        )
        if not ok:
            errors.append(
                f"{label}: {fg_tok} vs {bg_tok} contrast {ratio:.2f}:1 < 4.50:1"
            )

    # 3. Primary button pair (>= 4.5:1)
    btn_fg = resolve_token_rgb("--btn-primary-text", vars_map)
    btn_bg = resolve_token_rgb("--btn-primary-bg", vars_map)
    if btn_fg is None or btn_bg is None:
        if require_full:
            errors.append(f"{label}: missing --btn-primary-text / --btn-primary-bg")
    else:
        ratio = contrast_ratio(btn_fg, btn_bg)
        ok = ratio >= 4.5
        rows.append(
            {
                "check": "--btn-primary-text / --btn-primary-bg",
                "min_ratio": ratio,
                "target": 4.5,
                "worst": "--btn-primary-bg",
                "ok": ok,
            }
        )
        if not ok:
            errors.append(
                f"{label}: --btn-primary-text vs --btn-primary-bg {ratio:.2f}:1 < 4.50:1"
            )

    # 4. --border-strong & --focus-ring vs surfaces (>= 3.0:1)
    for tok in UI_3_TO_1_TOKENS:
        fg = resolve_token_rgb(tok, vars_map)
        if fg is None:
            if require_full:
                errors.append(f"{label}: missing or non-color UI token {tok}")
            continue
        ratios = {s: contrast_ratio(fg, bg) for s, bg in surface_rgbs.items()}
        min_surf, min_ratio = min(ratios.items(), key=lambda kv: kv[1])
        ok = min_ratio >= 3.0
        rows.append(
            {
                "check": f"{tok} vs surfaces",
                "min_ratio": min_ratio,
                "target": 3.0,
                "worst": min_surf,
                "ok": ok,
            }
        )
        if not ok:
            errors.append(
                f"{label}: {tok} vs {min_surf} contrast {min_ratio:.2f}:1 < 3.00:1"
            )

    return rows, errors


def check_wcag_contrast(design_dir: Path) -> tuple[bool, list[str], list[str]]:
    errors: list[str] = []
    report_lines: list[str] = []

    targets = [
        ("Option A", design_dir / "assets" / "option-a.css", True),
        ("Option B", design_dir / "assets" / "option-b.css", True),
        ("Option C", design_dir / "assets" / "option-c.css", True),
        ("Comparator", design_dir / "assets" / "comparator.css", True),
        ("Base", design_dir / "assets" / "base.css", False),
    ]

    for name, css_path, require_full in targets:
        if not css_path.is_file():
            errors.append(f"Missing stylesheet: {css_path.relative_to(design_dir)}")
            continue
        css_text = css_path.read_text(encoding="utf-8", errors="replace")
        light_vars, dark_vars = extract_theme_vars(css_text)

        has_light_colors = any(resolve_token_rgb(t, light_vars) is not None for t in SURFACES)
        has_dark_colors = any(resolve_token_rgb(t, dark_vars) is not None for t in SURFACES)

        if not require_full and not has_light_colors and not has_dark_colors:
            report_lines.append(f"  [{name}] (inherits theme tokens from direction stylesheets; 0 palette overrides)")
            continue

        for mode_label, vars_map in (("Light", light_vars), ("Dark", dark_vars)):
            rows, mode_errors = evaluate_palette(f"{name} ({mode_label})", vars_map, require_full=require_full)
            errors.extend(mode_errors)
            report_lines.append(f"  [{name} - {mode_label}]")
            for row in rows:
                status = "PASS" if row["ok"] else "FAIL"
                report_lines.append(
                    f"    {row['check']:<40} min={row['min_ratio']:6.2f}:1  "
                    f"(req >= {row['target']:.1f}:1, worst={row['worst']})  [{status}]"
                )

    return len(errors) == 0, errors, report_lines


# ---------------------------------------------------------------------------
# Check 5: Stage 1 Scope & Specimen Content
# ---------------------------------------------------------------------------


class SpecimenHTMLInspector(HTMLParser):
    """Inspect option-{a,b,c}.html DOM invariants (buttons, details, tables inside .table-scroll)."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.editor_actions: list[str] = []
        self.has_depth_3_details = False
        self.table_scroll_count = 0
        self.table_count = 0
        self.unwrapped_tables: list[int] = []
        self._stack: list[tuple[str, set[str]]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        classes = set(attr_map.get("class", "").split())

        if "data-editor-action" in attr_map:
            self.editor_actions.append(attr_map["data-editor-action"])

        if t == "details" and "sami-depth-3" in classes:
            self.has_depth_3_details = True

        if "table-scroll" in classes:
            self.table_scroll_count += 1

        if t == "table":
            self.table_count += 1
            inside_scroll = any("table-scroll" in cls_set for _, cls_set in self._stack)
            if not inside_scroll:
                self.unwrapped_tables.append(self.getpos()[0])

        # Void tags do not push onto stack
        if t not in {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}:
            self._stack.append((t, classes))

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        for idx in range(len(self._stack) - 1, -1, -1):
            if self._stack[idx][0] == t:
                del self._stack[idx:]
                break


def check_stage1_scope_and_content(design_dir: Path) -> tuple[bool, list[str]]:
    errors: list[str] = []

    # 1. Forbidden Stage 2 token file must NOT exist
    forbidden_tokens = design_dir / "tokens" / "samilab-tokens.css"
    if forbidden_tokens.exists():
        errors.append("Stage 1 violation: design/tokens/samilab-tokens.css must NOT exist in Stage 1")

    # 2. Zero s4me.info references anywhere under design/
    for path in sorted(design_dir.rglob("*")):
        if not path.is_file():
            continue
        if path.suffix.lower() in {".woff2", ".png", ".jpg", ".jpeg", ".webp", ".gif", ".ico"}:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if "s4me.info" in text.lower():
            errors.append(f"Forbidden 's4me.info' reference found in {path.relative_to(design_dir)}")

    # 3. Required deliverables
    for rel in REQUIRED_ROOT_DOCS + REQUIRED_ASSET_FILES:
        if not (design_dir / rel).is_file():
            errors.append(f"Missing required Stage 1 deliverable: design/{rel}")

    # 4. Option HTML specimen checks
    for html_name in REQUIRED_OPTION_HTML:
        html_path = design_dir / html_name
        if not html_path.is_file():
            continue
        text = html_path.read_text(encoding="utf-8", errors="replace")
        inspector = SpecimenHTMLInspector()
        inspector.feed(text)
        inspector.close()

        for action in REQUIRED_EDITOR_ACTIONS:
            if action not in inspector.editor_actions:
                errors.append(f"{html_name}: missing [data-editor-action=\"{action}\"] button")

        if not inspector.has_depth_3_details:
            errors.append(f"{html_name}: missing <details class=\"sami-depth-3\">")

        if inspector.table_scroll_count == 0:
            errors.append(f"{html_name}: missing .table-scroll wrapper")

        if inspector.table_count == 0:
            errors.append(f"{html_name}: expected Layer 3 data tables, found 0")
        elif inspector.unwrapped_tables:
            lines = ", ".join(str(ln) for ln in inspector.unwrapped_tables)
            errors.append(f"{html_name}: <table> not wrapped in .table-scroll at line(s) {lines}")

        for num in REQUIRED_ATTRITION_NUMBERS:
            if num not in text:
                errors.append(f"{html_name}: missing attrition figure '{num}'")

        if REQUIRED_PMID not in text:
            errors.append(f"{html_name}: missing '{REQUIRED_PMID}'")

    # 5. Comparator index.html embed & hook checks
    index_path = design_dir / "index.html"
    if index_path.is_file():
        idx_text = index_path.read_text(encoding="utf-8", errors="replace")
        for opt in ("option-a.html?embed=1", "option-b.html?embed=1", "option-c.html?embed=1"):
            if opt not in idx_text:
                errors.append(f"index.html: missing iframe embed '{opt}'")
        for hook in ("toggle-theme", "toggle-scale", "data-dir-tab", "data-viewport-btn"):
            if hook not in idx_text:
                errors.append(f"index.html: missing comparator hook '{hook}'")

    return len(errors) == 0, errors


# ---------------------------------------------------------------------------
# Entrypoint
# ---------------------------------------------------------------------------


def main() -> int:
    default_design_dir = Path(__file__).resolve().parent.parent / "design"
    parser = argparse.ArgumentParser(
        description="Automated Stage 1 QA check for /var/www/samilab/design/"
    )
    parser.add_argument(
        "--design-dir",
        type=Path,
        default=default_design_dir,
        help=f"Path to design directory (default: {default_design_dir})",
    )
    args = parser.parse_args()
    design_dir: Path = args.design_dir.resolve()

    if not design_dir.is_dir():
        print(f"ERROR: Design directory does not exist: {design_dir}", file=sys.stderr)
        return 2

    print(f"=== Samilab Design Stage 1 Automated QA ({design_dir}) ===\n")

    overall_ok = True

    # 1. Zero Pure White
    ok1, err1 = check_zero_pure_white(design_dir)
    print(f"[1/5] Zero Pure White Check: {'PASS' if ok1 else 'FAIL'}")
    for e in err1:
        print(f"  FAIL: {e}")
    overall_ok &= ok1

    # 2. Zero External URLs
    ok2, err2, checked_refs = check_zero_external_urls(design_dir)
    print(f"[2/5] Zero External URL Check ({checked_refs} resource refs): {'PASS' if ok2 else 'FAIL'}")
    for e in err2:
        print(f"  FAIL: {e}")
    overall_ok &= ok2

    # 3. Font Asset Integrity
    ok3, err3, verified_woff2 = check_font_assets(design_dir)
    print(f"[3/5] Font Asset Integrity Check ({verified_woff2} .woff2 wOF2 verified): {'PASS' if ok3 else 'FAIL'}")
    for e in err3:
        print(f"  FAIL: {e}")
    overall_ok &= ok3

    # 4. WCAG AA Contrast
    ok4, err4, contrast_lines = check_wcag_contrast(design_dir)
    print(f"[4/5] WCAG 2.1 AA Contrast Check: {'PASS' if ok4 else 'FAIL'}")
    for line in contrast_lines:
        print(line)
    for e in err4:
        print(f"  FAIL: {e}")
    overall_ok &= ok4

    # 5. Stage 1 Scope & Content
    ok5, err5 = check_stage1_scope_and_content(design_dir)
    print(f"[5/5] Stage 1 Scope & Content Check: {'PASS' if ok5 else 'FAIL'}")
    for e in err5:
        print(f"  FAIL: {e}")
    overall_ok &= ok5

    print("\n=== SUMMARY ===")
    print("RESULT: PASS (all 5 checks passed)" if overall_ok else "RESULT: FAIL (see errors above)")
    return 0 if overall_ok else 1


if __name__ == "__main__":
    sys.exit(main())
