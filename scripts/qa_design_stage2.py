#!/usr/bin/env python3
"""
Stage 2 Phase A Automated & Browser QA Harness for /var/www/samilab/design/brand-book/.

Modes (--mode all|static|images|browser, default: all):
  static   - Offline hygiene, zero pure-white tokens, zero external URLs, relative link resolution,
             local OFL .woff2 font integrity, Phase A boundary (no samilab-tokens.css),
             excluded Stage-1 strings, and Light/Dark HSL luminance + WCAG AAA/AA/3:1 checks.
  images   - PIL pixel luminance audit on all 11 expected PNG plates in design/brand-book/assets/
             (RGBA alpha compositing onto declared ground hex, perceived sRGB luma Y%,
             pure-white glare < 0.05%, Light median 62-86%, Dark median 12-35% & black void < 2.0%).
  browser  - Headless Google Chrome CDP audit at 1440x900 (Light/Dark) and 390x844 (Light/Dark A+)
             against http://design.test/brand-book/ (with ephemeral http.server fallback),
             console/network/external-URL audit, 0px horizontal overflow, all 11 plates loaded,
             interactive Light/Dark, A/A+, Observatory mockup switcher, <dialog> lightbox + Escape
             focus return, and BRD-2026-004 SVG <text> clipping/collision check.
"""

from __future__ import annotations

import argparse
import base64
import functools
import hashlib
import http.server
import json
import os
import re
import shutil
import socket
import socketserver
import struct
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlparse

from PIL import Image

# Ensure sibling qa_design_stage1 module is importable regardless of cwd.
SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import qa_design_stage1 as s1  # noqa: E402

# ---------------------------------------------------------------------------
# Stage 2 Constants & Manifests
# ---------------------------------------------------------------------------

BRAND_BOOK_SCAN_EXTENSIONS = {".html", ".css", ".svg", ".js", ".md"}
TEXT_SCAN_EXTENSIONS = {".html", ".css", ".svg", ".js", ".md", ".txt", ".json"}
EXCLUDED_STAGE1_STRINGS = ("s4me.info",)

REQUIRED_BRAND_BOOK_FILES = [
    "BRAND-BOOK.md",
    "IMAGE_BRIEFS.md",
    "RESEARCH-SOURCES.json",
    "index.html",
    "assets/portal.css",
    "assets/portal.js",
    "assets/samilab-mark-16.svg",
    "assets/samilab-mark-32.svg",
    "assets/samilab-favicon.svg",
]

# (filename, mode_kind, ground_hex)
EXPECTED_PNG_PLATES: list[tuple[str, str, str]] = [
    ("brand-board-master.png", "light", "#C2CBC8"),
    ("logo-core-light.png", "light", "#CFD8D5"),
    ("logo-core-dark.png", "dark", "#273136"),
    ("infographic-burden-leverage.png", "light", "#CFD8D5"),
    ("infographic-trial-rigor-gate.png", "light", "#CFD8D5"),
    ("infographic-biological-constraints.png", "light", "#CFD8D5"),
    ("infographic-three-scenarios.png", "light", "#CFD8D5"),
    ("infographic-negative-return-loop.png", "light", "#CFD8D5"),
    ("infographic-funding-disability-quadrant.png", "light", "#CFD8D5"),
    ("infographic-cold-reader-60s.png", "light", "#CFD8D5"),
    ("mockup-observatory-light.png", "light", "#C2CBC8"),
    ("mockup-observatory-dark.png", "dark", "#273136"),
    ("mockup-dossier-3depth.png", "light", "#C2CBC8"),
    ("mockup-library-cockpit.png", "light", "#C2CBC8"),
    ("mockup-wiki-constraint.png", "light", "#C2CBC8"),
]

CHROME_BIN = "/usr/bin/google-chrome"
DEFAULT_STAGE2_URL = "http://design.test/brand-book/"
TEAMWORK_TMP_ROOT = Path("/home/sami-dev/.gemini/antigravity/scratch/teamwork_tmp")

ROOT_THEME_SELECTOR_RE = re.compile(
    r"""^(?:(?::root|html))?(?:\[data-theme=["'](?:light|dark)["']\])?$"""
)


# ---------------------------------------------------------------------------
# Mode 1: Static & Token/Font Hygiene
# ---------------------------------------------------------------------------


class BrandBookLinkParser(HTMLParser):
    """Collect asset and navigation links in HTML without flagging plain prose."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.asset_refs: list[tuple[int, str, str]] = []
        self.anchor_refs: list[tuple[int, str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        line = self.getpos()[0]
        if t == "link" and "href" in attr_map:
            self.asset_refs.append((line, "link[href]", attr_map["href"]))
        elif t == "script" and "src" in attr_map:
            self.asset_refs.append((line, "script[src]", attr_map["src"]))
        elif t in {"img", "source", "iframe"} and "src" in attr_map:
            self.asset_refs.append((line, f"{t}[src]", attr_map["src"]))
        elif t == "a" and "href" in attr_map:
            self.anchor_refs.append((line, "a[href]", attr_map["href"]))


def extract_root_theme_vars(css_text: str) -> tuple[dict[str, str], dict[str, str]]:
    """Extract Light/Dark custom properties only from root/html theme selectors."""
    light_vars: dict[str, str] = {}
    dark_vars: dict[str, str] = {}
    var_decl_re = re.compile(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;]+);")

    for selector, body in s1.extract_css_blocks(css_text):
        sel_parts = [re.sub(r"\s+", " ", p.strip()) for p in selector.split(",")]
        matched_light = False
        matched_dark = False
        for part in sel_parts:
            if not ROOT_THEME_SELECTOR_RE.fullmatch(part):
                continue
            if part in {":root", "html"} or 'data-theme="light"' in part or "data-theme='light'" in part:
                matched_light = True
            if 'data-theme="dark"' in part or "data-theme='dark'" in part:
                matched_dark = True
        if not (matched_light or matched_dark):
            continue
        parsed = {m.group(1): m.group(2).strip() for m in var_decl_re.finditer(body)}
        if matched_light:
            light_vars.update(parsed)
        if matched_dark:
            dark_vars.update(parsed)

    merged_dark = dict(light_vars)
    merged_dark.update(dark_vars)
    return light_vars, merged_dark


def check_brand_book_pure_white(brand_book_dir: Path) -> tuple[bool, list[str], int]:
    errors: list[str] = []
    scanned = 0

    for path in sorted(brand_book_dir.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in BRAND_BOOK_SCAN_EXTENSIONS:
            continue
        scanned += 1
        rel = path.relative_to(brand_book_dir)
        text = path.read_text(encoding="utf-8", errors="replace")
        ext = path.suffix.lower()

        for pattern, label in (
            (s1.HEX_WHITE_RE, "hex white"),
            (s1.RGB_WHITE_RE, "rgb/rgba white"),
            (s1.HSL_WHITE_RE, "hsl/hsla white"),
        ):
            for m in pattern.finditer(text):
                ln = s1.line_number_at(text, m.start())
                errors.append(f"{rel}:{ln}: forbidden {label} '{m.group(0)}'")

        if ext == ".css":
            css_nocomments = s1.strip_css_comments(text)
            for m in s1.CSS_COLOR_DECL_RE.finditer(css_nocomments):
                val = m.group("val")
                if s1.WORD_WHITE_RE.search(val):
                    ln = s1.line_number_at(css_nocomments, m.start())
                    errors.append(
                        f"{rel}:{ln}: forbidden CSS 'white' in {m.group('prop')}: {val.strip()}"
                    )
        elif ext in {".html", ".svg"}:
            for m in s1.SVG_COLOR_ATTR_RE.finditer(text):
                ln = s1.line_number_at(text, m.start())
                errors.append(f"{rel}:{ln}: forbidden SVG attribute '{m.group(0)}'")

            for m in s1.STYLE_ATTR_RE.finditer(text):
                body = s1.strip_css_comments(m.group("body"))
                for cm in s1.CSS_COLOR_DECL_RE.finditer(";" + body):
                    if s1.WORD_WHITE_RE.search(cm.group("val")):
                        ln = s1.line_number_at(text, m.start())
                        errors.append(
                            f"{rel}:{ln}: forbidden inline style 'white' in {cm.group('prop')}"
                        )

            for sm in re.finditer(r"<style\b[^>]*>(.*?)</style>", text, re.IGNORECASE | re.DOTALL):
                css_block = s1.strip_css_comments(sm.group(1))
                base_line = s1.line_number_at(text, sm.start(1)) - 1
                for cm in s1.CSS_COLOR_DECL_RE.finditer(css_block):
                    if s1.WORD_WHITE_RE.search(cm.group("val")):
                        ln = base_line + s1.line_number_at(css_block, cm.start())
                        errors.append(
                            f"{rel}:{ln}: forbidden <style> CSS 'white' in {cm.group('prop')}"
                        )
        elif ext == ".js":
            for m in s1.JS_STYLE_WHITE_RE.finditer(text):
                ln = s1.line_number_at(text, m.start())
                errors.append(f"{rel}:{ln}: forbidden JS style assignment '{m.group(0)}'")

    if scanned == 0:
        errors.append("No .html/.css/.svg/.js/.md files found under design/brand-book/ to scan.")

    return len(errors) == 0, errors, scanned


def check_brand_book_urls_and_links(design_dir: Path, brand_book_dir: Path) -> tuple[bool, list[str], int]:
    errors: list[str] = []
    checked_refs = 0

    for html_path in sorted(brand_book_dir.rglob("*.html")):
        rel = html_path.relative_to(design_dir)
        text = html_path.read_text(encoding="utf-8", errors="replace")
        parser = BrandBookLinkParser()
        parser.feed(text)
        parser.close()

        for line, kind, url in parser.asset_refs:
            checked_refs += 1
            raw = url.strip()
            if not raw:
                errors.append(f"{rel}:{line}: empty {kind}")
                continue
            if s1.is_external_url(raw) or raw.lower().startswith("data:"):
                errors.append(f"{rel}:{line}: forbidden external/non-file {kind} '{raw}'")
                continue
            if raw.startswith("/"):
                errors.append(f"{rel}:{line}: {kind} must use relative path, got '{raw}'")
                continue
            resolved = s1.resolve_within_design(html_path.parent, raw, design_dir)
            if resolved is None or not resolved.is_file():
                errors.append(f"{rel}:{line}: unresolved {kind} '{raw}'")

        for line, kind, url in parser.anchor_refs:
            raw = url.strip()
            if not raw or raw.startswith("#"):
                continue
            checked_refs += 1
            if s1.is_external_url(raw) or raw.lower().startswith(("data:", "javascript:")):
                errors.append(f"{rel}:{line}: forbidden external/non-local {kind} '{raw}'")
                continue
            if raw.startswith("/"):
                errors.append(f"{rel}:{line}: {kind} must use relative path, got '{raw}'")
                continue
            resolved = s1.resolve_within_design(html_path.parent, raw, design_dir)
            if resolved is None or not resolved.exists():
                errors.append(f"{rel}:{line}: unresolved relative {kind} '{raw}'")

    for css_path in sorted(brand_book_dir.rglob("*.css")):
        rel = css_path.relative_to(design_dir)
        raw_text = css_path.read_text(encoding="utf-8", errors="replace")
        text = s1.strip_css_comments(raw_text)

        for pattern, kind in ((s1.CSS_IMPORT_RE, "@import"), (s1.CSS_URL_RE, "url()")):
            for m in pattern.finditer(text):
                checked_refs += 1
                url = m.group("url").strip()
                ln = s1.line_number_at(text, m.start())
                if not url:
                    errors.append(f"{rel}:{ln}: empty CSS {kind}")
                    continue
                if s1.is_external_url(url) or url.lower().startswith("data:"):
                    errors.append(f"{rel}:{ln}: forbidden external/non-file CSS {kind} '{url}'")
                    continue
                if url.startswith("/"):
                    errors.append(f"{rel}:{ln}: CSS {kind} must use relative path, got '{url}'")
                    continue
                resolved = s1.resolve_within_design(css_path.parent, url, design_dir)
                if resolved is None or not resolved.is_file():
                    errors.append(f"{rel}:{ln}: unresolved CSS {kind} '{url}'")

    return len(errors) == 0, errors, checked_refs


def check_stage2_scope_and_files(design_dir: Path, brand_book_dir: Path) -> tuple[bool, list[str]]:
    errors: list[str] = []

    forbidden_tokens = design_dir / "tokens" / "samilab-tokens.css"
    if forbidden_tokens.exists():
        errors.append("Phase A boundary violation: design/tokens/samilab-tokens.css must NOT exist in Phase A")

    for rel in REQUIRED_BRAND_BOOK_FILES:
        fpath = brand_book_dir / rel
        if not fpath.is_file() or fpath.stat().st_size == 0:
            errors.append(f"Missing or empty Phase A deliverable: design/brand-book/{rel}")

    for path in sorted(brand_book_dir.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in TEXT_SCAN_EXTENSIONS:
            continue
        text = path.read_text(encoding="utf-8", errors="replace").lower()
        for bad in EXCLUDED_STAGE1_STRINGS:
            if bad in text:
                errors.append(
                    f"Excluded Stage-1 string '{bad}' found in design/brand-book/{path.relative_to(brand_book_dir)}"
                )

    return len(errors) == 0, errors


def check_portal_palette(brand_book_dir: Path) -> tuple[bool, list[str], list[str]]:
    portal_css = brand_book_dir / "assets" / "portal.css"
    if not portal_css.is_file():
        return False, ["Missing design/brand-book/assets/portal.css"], []

    css_text = portal_css.read_text(encoding="utf-8", errors="replace")
    light_vars, dark_vars = extract_root_theme_vars(css_text)

    errors: list[str] = []
    report_lines: list[str] = []

    for mode_label, vars_map in (("Light", light_vars), ("Dark", dark_vars)):
        rows, mode_errors = s1.evaluate_palette(
            f"portal.css ({mode_label})", mode_label, vars_map, require_full=True
        )
        errors.extend(mode_errors)
        bg_rgb = s1.resolve_token_rgb("--bg", vars_map)
        surf_rgb = s1.resolve_token_rgb("--surface", vars_map)
        alt_rgb = s1.resolve_token_rgb("--surface-alt", vars_map)
        txt_rgb = s1.resolve_token_rgb("--text", vars_map)
        lum_str = ""
        if bg_rgb and surf_rgb and alt_rgb and txt_rgb:
            lum_str = (
                f"bgL={s1.hsl_lightness_pct(bg_rgb):.1f}% "
                f"surfL={s1.hsl_lightness_pct(surf_rgb):.1f}% "
                f"altL={s1.hsl_lightness_pct(alt_rgb):.1f}% "
                f"txtL={s1.hsl_lightness_pct(txt_rgb):.1f}%"
            )
        report_lines.append(f"  [portal.css - {mode_label}] ({lum_str})")
        for row in rows:
            status = "PASS" if row["ok"] else "FAIL"
            report_lines.append(
                f"    {row['check']:<42} min={row['min_ratio']:6.2f}:1  "
                f"(req >= {row['target']:.1f}:1, worst={row['worst']})  [{status}]"
            )

    return len(errors) == 0, errors, report_lines


def run_static_mode(design_dir: Path) -> bool:
    brand_book_dir = design_dir / "brand-book"
    if not brand_book_dir.is_dir():
        print(f"FAIL: Missing directory: {brand_book_dir}")
        return False

    overall_ok = True

    ok_white, err_white, scanned = check_brand_book_pure_white(brand_book_dir)
    print(f"[Static 1/5] Zero Pure White Check ({scanned} files): {'PASS' if ok_white else 'FAIL'}")
    for e in err_white:
        print(f"  FAIL: {e}")
    overall_ok &= ok_white

    ok_urls, err_urls, checked_refs = check_brand_book_urls_and_links(design_dir, brand_book_dir)
    print(f"[Static 2/5] Zero External URLs & Relative Link Check ({checked_refs} refs): {'PASS' if ok_urls else 'FAIL'}")
    for e in err_urls:
        print(f"  FAIL: {e}")
    overall_ok &= ok_urls

    ok_fonts, err_fonts, verified_woff2 = s1.check_font_assets(design_dir)
    print(f"[Static 3/5] Local OFL .woff2 Font Integrity ({verified_woff2} wOF2 verified): {'PASS' if ok_fonts else 'FAIL'}")
    for e in err_fonts:
        print(f"  FAIL: {e}")
    overall_ok &= ok_fonts

    ok_scope, err_scope = check_stage2_scope_and_files(design_dir, brand_book_dir)
    print(f"[Static 4/5] Phase A Boundary & Required Deliverables Check: {'PASS' if ok_scope else 'FAIL'}")
    for e in err_scope:
        print(f"  FAIL: {e}")
    overall_ok &= ok_scope

    ok_pal, err_pal, pal_lines = check_portal_palette(brand_book_dir)
    print(f"[Static 5/5] portal.css Luminance Envelope & WCAG AAA/AA Contrast: {'PASS' if ok_pal else 'FAIL'}")
    for line in pal_lines:
        print(line)
    for e in err_pal:
        print(f"  FAIL: {e}")
    overall_ok &= ok_pal

    return overall_ok


# ---------------------------------------------------------------------------
# Mode 2: PIL Pixel Luminance Audit
# ---------------------------------------------------------------------------


def composite_to_rgb(img: Image.Image, ground_hex: str) -> tuple[Image.Image, str]:
    orig_mode = img.mode
    has_alpha = orig_mode in ("RGBA", "LA") or (orig_mode == "P" and "transparency" in img.info)
    if has_alpha:
        ground_rgb = s1.parse_color_to_rgb(ground_hex)
        if ground_rgb is None:
            raise ValueError(f"Invalid ground hex: {ground_hex}")
        rgba = img.convert("RGBA")
        backdrop = Image.new("RGBA", rgba.size, ground_rgb + (255,))
        composited = Image.alpha_composite(backdrop, rgba).convert("RGB")
        return composited, orig_mode
    if orig_mode != "RGB":
        return img.convert("RGB"), orig_mode
    return img, orig_mode


def audit_png_plate(path: Path, mode_kind: str, ground_hex: str) -> dict[str, Any]:
    result: dict[str, Any] = {
        "file": path.name,
        "mode_kind": mode_kind,
        "ground": ground_hex,
        "ok": False,
        "errors": [],
    }
    if not path.is_file() or path.stat().st_size == 0:
        result["errors"].append("missing or 0-byte file")
        return result

    try:
        with Image.open(path) as raw_img:
            if raw_img.format != "PNG":
                result["errors"].append(f"expected PNG format, got {raw_img.format}")
                return result
            width, height = raw_img.size
            result["width"] = width
            result["height"] = height
            if width < 800 or height < 500:
                result["errors"].append(f"dimensions {width}x{height} below 800x500 minimum")

            rgb_img, orig_mode = composite_to_rgb(raw_img, ground_hex)
            result["mode"] = orig_mode

            flat_fn = getattr(rgb_img, "get_flattened_data", rgb_img.getdata)
            counts: Counter[tuple[int, int, int]] = Counter(flat_fn())
    except Exception as exc:
        result["errors"].append(f"failed to decode PNG: {exc}")
        return result

    total_px = sum(counts.values())
    if total_px == 0:
        result["errors"].append("image has 0 pixels")
        return result

    white_px = 0
    black_px = 0
    luma_hist: Counter[float] = Counter()

    for (r, g, b), cnt in counts.items():
        if r >= 253 and g >= 253 and b >= 253:
            white_px += cnt
        if r <= 10 and g <= 10 and b <= 10:
            black_px += cnt
        y_pct = ((0.299 * r) + (0.587 * g) + (0.114 * b)) / 255.0 * 100.0
        luma_hist[y_pct] += cnt

    white_pct = (white_px / total_px) * 100.0
    black_pct = (black_px / total_px) * 100.0

    # Exact median from sorted luma histogram
    target_idx = (total_px - 1) // 2
    cumulative = 0
    median_luma = 0.0
    for y_val, cnt in sorted(luma_hist.items()):
        cumulative += cnt
        if cumulative > target_idx:
            median_luma = y_val
            break

    result["median_luma"] = median_luma
    result["white_glare_pct"] = white_pct
    result["black_void_pct"] = black_pct

    if white_pct >= 0.05:
        result["errors"].append(f"white_glare {white_pct:.4f}% >= 0.05% ceiling")

    if mode_kind == "light":
        if not (62.0 <= median_luma <= 86.0):
            result["errors"].append(f"Light median_luma {median_luma:.2f}% outside [62.0%, 86.0%]")
    elif mode_kind == "dark":
        if not (12.0 <= median_luma <= 35.0):
            result["errors"].append(f"Dark median_luma {median_luma:.2f}% outside [12.0%, 35.0%]")
        if black_pct >= 2.0:
            result["errors"].append(f"Dark black_void {black_pct:.4f}% >= 2.0% ceiling")

    result["ok"] = len(result["errors"]) == 0
    return result


def run_images_mode(design_dir: Path) -> bool:
    assets_dir = design_dir / "brand-book" / "assets"
    print(f"[Images] Auditing {len(EXPECTED_PNG_PLATES)} PNG plates in {assets_dir}:")
    overall_ok = True

    for fname, mode_kind, ground_hex in EXPECTED_PNG_PLATES:
        res = audit_png_plate(assets_dir / fname, mode_kind, ground_hex)
        status = "PASS" if res["ok"] else "FAIL"
        if "width" in res:
            print(
                f"  {fname:<40} {res['width']}x{res['height']}  mode={res.get('mode', '?'):<4}  "
                f"median_luma={res['median_luma']:5.2f}%  white_glare={res['white_glare_pct']:6.4f}%  "
                f"black_void={res['black_void_pct']:6.3f}%  [{status}]"
            )
        else:
            print(f"  {fname:<40} [FAIL]")
        for err in res["errors"]:
            print(f"    FAIL: {err}")
        overall_ok &= res["ok"]

    return overall_ok


# ---------------------------------------------------------------------------
# Mode 3: Headless Chrome CDP Visual & Interactive Audit
# ---------------------------------------------------------------------------


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        return


class ReusableThreadingTCPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    allow_reuse_address = True
    daemon_threads = True


class CDPClient:
    """Minimal pure-stdlib RFC 6455 WebSocket client for Chrome DevTools Protocol."""

    def __init__(self, ws_url: str, timeout: float = 30.0) -> None:
        parsed = urlparse(ws_url)
        host = parsed.hostname or "127.0.0.1"
        port = parsed.port or 80
        path = parsed.path + (f"?{parsed.query}" if parsed.query else "")

        self.sock = socket.create_connection((host, port), timeout=timeout)
        self.sock.settimeout(timeout)

        key = base64.b64encode(os.urandom(16)).decode("ascii")
        req = (
            f"GET {path} HTTP/1.1\r\n"
            f"Host: {host}:{port}\r\n"
            "Upgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            "Sec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(req.encode("ascii"))

        buf = b""
        while b"\r\n\r\n" not in buf:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise RuntimeError("EOF during WebSocket handshake")
            buf += chunk

        header_raw, remainder = buf.split(b"\r\n\r\n", 1)
        header_text = header_raw.decode("iso-8859-1")
        status_line = header_text.splitlines()[0] if header_text else ""
        if " 101 " not in status_line:
            raise RuntimeError(f"WebSocket handshake failed: {status_line}")

        expected_accept = base64.b64encode(
            hashlib.sha1((key + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11").encode("ascii")).digest()
        ).decode("ascii")
        if expected_accept not in header_text:
            raise RuntimeError("Invalid Sec-WebSocket-Accept from Chrome CDP")

        self._rx_buf = bytearray(remainder)
        self._next_id = 0
        self.events: list[dict[str, Any]] = []

    def close(self) -> None:
        try:
            self._send_frame(0x8, b"")
        except OSError:
            pass
        try:
            self.sock.close()
        except OSError:
            pass

    def _read_exact(self, n: int) -> bytes:
        while len(self._rx_buf) < n:
            chunk = self.sock.recv(max(4096, n - len(self._rx_buf)))
            if not chunk:
                raise EOFError("Chrome CDP WebSocket closed unexpectedly")
            self._rx_buf.extend(chunk)
        out = bytes(self._rx_buf[:n])
        del self._rx_buf[:n]
        return out

    def _send_frame(self, opcode: int, payload: bytes) -> None:
        mask = os.urandom(4)
        length = len(payload)
        header = bytearray([0x80 | opcode])
        if length < 126:
            header.append(0x80 | length)
        elif length < 65536:
            header.append(0x80 | 126)
            header.extend(struct.pack("!H", length))
        else:
            header.append(0x80 | 127)
            header.extend(struct.pack("!Q", length))
        header.extend(mask)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        self.sock.sendall(bytes(header) + masked)

    def _recv_message(self) -> str:
        fragments: list[bytes] = []
        while True:
            b1, b2 = self._read_exact(2)
            fin = bool(b1 & 0x80)
            opcode = b1 & 0x0F
            masked = bool(b2 & 0x80)
            length = b2 & 0x7F
            if length == 126:
                (length,) = struct.unpack("!H", self._read_exact(2))
            elif length == 127:
                (length,) = struct.unpack("!Q", self._read_exact(8))
            mask_key = self._read_exact(4) if masked else b""
            payload = self._read_exact(length)
            if masked:
                payload = bytes(b ^ mask_key[i % 4] for i, b in enumerate(payload))

            if opcode == 0x8:
                raise EOFError("WebSocket close frame received")
            if opcode == 0x9:
                self._send_frame(0xA, payload)
                continue
            if opcode == 0xA:
                continue
            fragments.append(payload)
            if fin:
                return b"".join(fragments).decode("utf-8", errors="replace")

    def call(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        self._next_id += 1
        cmd_id = self._next_id
        msg = {"id": cmd_id, "method": method}
        if params:
            msg["params"] = params
        self._send_frame(0x1, json.dumps(msg).encode("utf-8"))

        while True:
            raw = self._recv_message()
            data = json.loads(raw)
            if data.get("id") == cmd_id:
                if "error" in data:
                    raise RuntimeError(f"CDP {method} failed: {data['error']}")
                return data.get("result", {})
            if "method" in data:
                self.events.append(data)

    def drain_events(self, wait_seconds: float = 0.15) -> list[dict[str, Any]]:
        if wait_seconds > 0:
            prev_timeout = self.sock.gettimeout()
            deadline = time.monotonic() + wait_seconds
            try:
                while True:
                    rem = deadline - time.monotonic()
                    if rem <= 0:
                        break
                    self.sock.settimeout(rem)
                    try:
                        raw = self._recv_message()
                    except TimeoutError:
                        break
                    data = json.loads(raw)
                    if "method" in data:
                        self.events.append(data)
            finally:
                self.sock.settimeout(prev_timeout)

        out = list(self.events)
        self.events.clear()
        return out

    def evaluate(self, expr: str) -> Any:
        res = self.call(
            "Runtime.evaluate",
            {
                "expression": expr,
                "returnByValue": True,
                "awaitPromise": True,
            },
        )
        if "exceptionDetails" in res:
            raise RuntimeError(f"JS exception in evaluate: {res['exceptionDetails']}")
        return res.get("result", {}).get("value")


def probe_design_test_vhost(target_url: str, timeout: float = 3.0) -> bool:
    parsed = urlparse(target_url)
    if parsed.hostname != "design.test":
        return False
    port = parsed.port or 80
    path = parsed.path or "/brand-book/"
    try:
        sock = socket.create_connection(("127.0.0.1", port), timeout=timeout)
        with sock:
            req = f"GET {path} HTTP/1.1\r\nHost: design.test\r\nConnection: close\r\n\r\n"
            sock.sendall(req.encode("ascii"))
            resp = sock.recv(512).decode("iso-8859-1", errors="replace")
            first_line = resp.splitlines()[0] if resp else ""
            return " 200 " in first_line or " 304 " in first_line
    except OSError:
        return False


def make_temp_dir(prefix: str) -> Path:
    if TEAMWORK_TMP_ROOT.is_dir():
        return Path(tempfile.mkdtemp(prefix=prefix, dir=str(TEAMWORK_TMP_ROOT)))
    return Path(tempfile.mkdtemp(prefix=prefix))


def launch_chrome(profile_dir: Path, timeout: float) -> tuple[subprocess.Popen[bytes], str]:
    stderr_log = profile_dir / "chrome-stderr.log"
    cmd = [
        CHROME_BIN,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--incognito",
        "--disable-extensions",
        "--disable-component-update",
        "--disable-background-networking",
        "--no-proxy-server",
        "--remote-debugging-port=0",
        f"--user-data-dir={profile_dir}",
        "--host-resolver-rules=MAP design.test 127.0.0.1",
        "--window-size=1440,900",
        "--no-first-run",
        "--no-default-browser-check",
        "about:blank",
    ]
    stderr_fh = stderr_log.open("wb")
    proc = subprocess.Popen(
        cmd,
        stdout=subprocess.DEVNULL,
        stderr=stderr_fh,
    )
    stderr_fh.close()

    port_file = profile_dir / "DevToolsActivePort"
    deadline = time.monotonic() + timeout
    debug_port: int | None = None
    while time.monotonic() < deadline:
        if proc.poll() is not None:
            stderr_tail = stderr_log.read_text(encoding="utf-8", errors="replace") if stderr_log.is_file() else ""
            raise RuntimeError(f"Chrome exited prematurely ({proc.returncode}): {stderr_tail[:400]}")
        if port_file.is_file():
            lines = port_file.read_text(encoding="utf-8", errors="replace").splitlines()
            if lines and lines[0].strip().isdigit():
                debug_port = int(lines[0].strip())
                break
        time.sleep(0.1)

    if debug_port is None:
        proc.terminate()
        raise RuntimeError("Timed out waiting for Chrome DevToolsActivePort")

    # Fetch page target WebSocket URL
    list_url = f"http://127.0.0.1:{debug_port}/json/list"
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(list_url, timeout=2.0) as resp:
                targets = json.loads(resp.read().decode("utf-8"))
                for t in targets:
                    if t.get("type") == "page" and t.get("webSocketDebuggerUrl"):
                        return proc, t["webSocketDebuggerUrl"]
        except (urllib.error.URLError, json.JSONDecodeError):
            pass
        time.sleep(0.1)

    proc.terminate()
    raise RuntimeError("Timed out waiting for Chrome page target")


SVG_TEXT_AUDIT_JS = r"""
(() => {
  const issues = [];
  const svgs = [...document.querySelectorAll('svg')];
  let checkedSvgs = 0;
  let checkedTexts = 0;
  for (let i = 0; i < svgs.length; i++) {
    const svg = svgs[i];
    const cs = getComputedStyle(svg);
    const sRect = svg.getBoundingClientRect();
    if (cs.display === 'none' || cs.visibility === 'hidden' || sRect.width <= 0 || sRect.height <= 0) {
      continue;
    }
    checkedSvgs++;
    const label = svg.id || svg.getAttribute('aria-label') || `svg#${i}`;
    const texts = [...svg.querySelectorAll('text')].filter(t => {
      const tc = getComputedStyle(t);
      const r = t.getBoundingClientRect();
      return t.textContent.trim().length > 0 && tc.display !== 'none' && tc.visibility !== 'hidden' && r.width > 0 && r.height > 0;
    });
    const boxes = [];
    for (const t of texts) {
      checkedTexts++;
      const r = t.getBoundingClientRect();
      const txt = t.textContent.trim().slice(0, 40);
      if (r.left < sRect.left - 1.5 || r.right > sRect.right + 1.5 || r.top < sRect.top - 1.5 || r.bottom > sRect.bottom + 1.5) {
        issues.push(`${label}: <text> "${txt}" clipped outside SVG bounds`);
      }
      boxes.push({ txt, r });
    }
    for (let a = 0; a < boxes.length; a++) {
      for (let b = a + 1; b < boxes.length; b++) {
        const A = boxes[a].r;
        const B = boxes[b].r;
        const ox = Math.min(A.right, B.right) - Math.max(A.left, B.left);
        const oy = Math.min(A.bottom, B.bottom) - Math.max(A.top, B.top);
        if (ox > 1.0 && oy > 1.0) {
          issues.push(`${label}: <text> overlap between "${boxes[a].txt}" and "${boxes[b].txt}" (${ox.toFixed(1)}x${oy.toFixed(1)}px)`);
        }
      }
    }
  }
  return { checkedSvgs, checkedTexts, issues };
})()
"""


def set_viewport_and_mode(
    cdp: CDPClient,
    width: int,
    height: int,
    target_theme: str,
    target_scale: str,
) -> dict[str, Any]:
    cdp.call(
        "Emulation.setDeviceMetricsOverride",
        {
            "width": width,
            "height": height,
            "deviceScaleFactor": 1,
            "mobile": width <= 480,
        },
    )

    state = cdp.evaluate(
        f"""
        (async () => {{
          const root = document.documentElement;
          const themeBtn = document.querySelector('#theme-toggle, [data-theme-toggle], [data-action="toggle-theme"], button[aria-controls*="theme"]')
            || [...document.querySelectorAll('button')].find(b => /\\b(light|dark)\\b/i.test(b.textContent || b.getAttribute('aria-label') || '') && !b.closest('[data-mockup-switcher], #mockups, .mockup-switcher'));
          const scaleBtn = document.querySelector('#scale-toggle, [data-scale-toggle], [data-action="toggle-scale"], button[aria-controls*="scale"]')
            || [...document.querySelectorAll('button')].find(b => /a\\+|text size|scale/i.test(b.textContent || b.getAttribute('aria-label') || ''));

          const curTheme = root.getAttribute('data-theme') || 'light';
          if (curTheme !== {json.dumps(target_theme)} && themeBtn) {{
            themeBtn.click();
          }}
          const curScale = root.getAttribute('data-scale') === 'large' ? 'large' : 'normal';
          if (curScale !== {json.dumps(target_scale)} && scaleBtn) {{
            scaleBtn.click();
          }}
          if (document.fonts && document.fonts.ready) {{
            await document.fonts.ready;
          }}
          await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
          return {{
            theme: root.getAttribute('data-theme') || 'light',
            scale: root.getAttribute('data-scale') === 'large' ? 'large' : 'normal',
            scrollWidth: root.scrollWidth,
            innerWidth: window.innerWidth,
          }};
        }})()
        """
    )
    return state


def run_browser_mode(
    design_dir: Path,
    base_url: str,
    screenshot_dir: Path | None,
    timeout: float,
) -> bool:
    if not Path(CHROME_BIN).is_file():
        print(f"FAIL: Google Chrome not found at {CHROME_BIN}")
        return False

    server: ReusableThreadingTCPServer | None = None
    target_url = base_url
    if not probe_design_test_vhost(base_url):
        handler = functools.partial(QuietHandler, directory=str(design_dir))
        server = ReusableThreadingTCPServer(("127.0.0.1", 0), handler)
        port = server.server_address[1]
        t = threading.Thread(target=server.serve_forever, daemon=True)
        t.start()
        target_url = f"http://127.0.0.1:{port}/brand-book/"
        print(f"[Browser] design.test vhost inactive; using fallback HTTP server at {target_url}")
    else:
        print(f"[Browser] Using Apache vhost {target_url}")

    profile_dir = make_temp_dir("sami_stage2_chrome_")
    own_shot_dir = screenshot_dir is None
    shot_dir = make_temp_dir("sami_stage2_shots_") if own_shot_dir else screenshot_dir
    shot_dir.mkdir(parents=True, exist_ok=True)

    proc: subprocess.Popen[bytes] | None = None
    cdp: CDPClient | None = None
    overall_ok = True
    errors: list[str] = []

    try:
        proc, ws_url = launch_chrome(profile_dir, timeout)
        cdp = CDPClient(ws_url, timeout=timeout)

        for domain in ("Page", "Runtime", "Log", "Network"):
            cdp.call(f"{domain}.enable")

        request_urls: dict[str, str] = {}
        console_errors: list[str] = []
        page_errors: list[str] = []
        failed_requests: list[str] = []
        external_requests: list[str] = []

        allowed_hosts = {"design.test", "127.0.0.1", "localhost"}

        def collect_events(wait_s: float = 0.2) -> None:
            for ev in cdp.drain_events(wait_s):
                m = ev.get("method", "")
                p = ev.get("params", {})
                if m == "Runtime.consoleAPICalled" and p.get("type") == "error":
                    args_txt = " ".join(
                        str(a.get("value") or a.get("description") or "")
                        for a in p.get("args", [])
                    )
                    console_errors.append(args_txt.strip() or "console.error")
                elif m == "Runtime.exceptionThrown":
                    det = p.get("exceptionDetails", {})
                    page_errors.append(det.get("text", "uncaught exception"))
                elif m == "Log.entryAdded" and p.get("entry", {}).get("level") == "error":
                    entry = p["entry"]
                    console_errors.append(f"{entry.get('source', 'log')}: {entry.get('text', '')}")
                elif m == "Network.requestWillBeSent":
                    req_id = p.get("requestId", "")
                    req_url = p.get("request", {}).get("url", "")
                    request_urls[req_id] = req_url
                    parsed = urlparse(req_url)
                    if parsed.scheme in ("http", "https") and parsed.hostname not in allowed_hosts:
                        external_requests.append(req_url)
                elif m == "Network.loadingFailed":
                    req_id = p.get("requestId", "")
                    if not p.get("canceled"):
                        failed_requests.append(
                            f"{request_urls.get(req_id, req_id)} ({p.get('errorText', 'failed')})"
                        )
                elif m == "Network.responseReceived":
                    resp = p.get("response", {})
                    status = int(resp.get("status", 200))
                    if status >= 400:
                        failed_requests.append(f"HTTP {status}: {resp.get('url', '')}")

        cdp.call("Page.navigate", {"url": target_url})
        # Wait for document readyState === 'complete'
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            collect_events(0.15)
            ready = cdp.evaluate("document.readyState")
            if ready == "complete":
                break
        cdp.evaluate("document.fonts ? document.fonts.ready.then(() => true) : true")
        collect_events(0.3)

        # 1. Verify all currently rendered <img> elements and track loaded plate names
        img_report = cdp.evaluate(
            """
            (() => {
              const imgs = [...document.querySelectorAll('img')];
              return imgs.map(img => ({
                src: img.getAttribute('src') || '',
                currentSrc: img.currentSrc || '',
                complete: img.complete,
                naturalWidth: img.naturalWidth,
                naturalHeight: img.naturalHeight,
              }));
            })()
            """
        )
        loaded_plate_names: set[str] = set()
        broken_imgs: list[str] = []
        for item in img_report:
            if not (item["complete"] and item["naturalWidth"] > 0):
                broken_imgs.append(item["src"] or item["currentSrc"])
            else:
                name = Path(urlparse(item["currentSrc"] or item["src"]).path).name
                if name:
                    loaded_plate_names.add(name)

        if broken_imgs:
            errors.append(f"Broken <img> elements on initial load: {broken_imgs}")

        # 2. Capture & check 4 viewport/theme/scale cells + BRD-2026-004 SVG audit
        matrix = [
            ("desktop-1440x900-light.png", 1440, 900, "light", "normal"),
            ("desktop-1440x900-dark.png", 1440, 900, "dark", "normal"),
            ("mobile-390x844-light-aplus.png", 390, 844, "light", "large"),
            ("mobile-390x844-dark-aplus.png", 390, 844, "dark", "large"),
        ]

        for shot_name, vw, vh, theme, scale in matrix:
            st = set_viewport_and_mode(cdp, vw, vh, theme, scale)
            collect_events(0.15)
            overflow = int(st["scrollWidth"]) - int(st["innerWidth"])
            cell_ok = True
            if st["theme"] != theme:
                cell_ok = False
                errors.append(f"{shot_name}: expected data-theme='{theme}', got '{st['theme']}'")
            if st["scale"] != scale:
                cell_ok = False
                errors.append(f"{shot_name}: expected scale='{scale}', got '{st['scale']}'")
            if overflow > 0:
                cell_ok = False
                errors.append(f"{shot_name}: horizontal overflow {overflow}px (scrollWidth={st['scrollWidth']} > innerWidth={st['innerWidth']})")

            svg_res = cdp.evaluate(SVG_TEXT_AUDIT_JS)
            if svg_res["issues"]:
                cell_ok = False
                for iss in svg_res["issues"]:
                    errors.append(f"{shot_name} [BRD-2026-004]: {iss}")

            shot_data = cdp.call("Page.captureScreenshot", {"format": "png"})
            shot_path = shot_dir / shot_name
            shot_path.write_bytes(base64.b64decode(shot_data["data"]))
            print(
                f"  [Viewport {vw}x{vh} {theme}/{scale}] overflow={max(0, overflow)}px "
                f"svgs={svg_res['checkedSvgs']} svg_texts={svg_res['checkedTexts']} "
                f"-> {shot_name} [{'PASS' if cell_ok else 'FAIL'}]"
            )
            overall_ok &= cell_ok

        # Reset back to desktop light normal for scrolled extra captures & interactive suite
        set_viewport_and_mode(cdp, 1440, 900, "light", "normal")

        if screenshot_dir is not None:
            for extra_name, selector in (
                ("desktop-1440x900-logos-infographics.png", "#logos"),
                ("desktop-1440x900-mockups.png", "#mockups"),
            ):
                scroll_res = cdp.evaluate(
                    f"""
                    (async () => {{
                      const el = document.querySelector({json.dumps(selector)});
                      if (!el) return {{ ok: false, reason: 'section not found' }};
                      el.scrollIntoView({{ block: 'start', behavior: 'instant' }});
                      await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
                      return {{ ok: true, scrollY: window.scrollY }};
                    }})()
                    """
                )
                if not scroll_res.get("ok"):
                    errors.append(f"{extra_name}: could not scroll to {selector}: {scroll_res}")
                else:
                    shot_data = cdp.call("Page.captureScreenshot", {"format": "png"})
                    shot_path = shot_dir / extra_name
                    shot_path.write_bytes(base64.b64decode(shot_data["data"]))
                    print(f"  [Viewport 1440x900 light/normal @ {selector}] -> {extra_name} [CAPTURED]")
            cdp.evaluate("window.scrollTo({ top: 0, behavior: 'instant' })")

        # 3a. Light/Dark toggle round-trip test
        theme_res = cdp.evaluate(
            """
            (() => {
              const root = document.documentElement;
              const btn = document.querySelector('#theme-toggle, [data-theme-toggle], [data-action="toggle-theme"], button[aria-controls*="theme"]');
              if (!btn) return { ok: false, reason: 'theme toggle button not found' };
              const t0 = root.getAttribute('data-theme') || 'light';
              btn.click();
              const t1 = root.getAttribute('data-theme') || '';
              btn.click();
              const t2 = root.getAttribute('data-theme') || '';
              return { ok: t0 !== t1 && t2 === t0, t0, t1, t2 };
            })()
            """
        )
        if not theme_res.get("ok"):
            errors.append(f"Interactive Light/Dark toggle failed: {theme_res}")
        print(f"  [Interactive 1/4] Light/Dark toggle ({theme_res}): {'PASS' if theme_res.get('ok') else 'FAIL'}")

        # 3b. A/A+ scale toggle round-trip test
        scale_res = cdp.evaluate(
            """
            (() => {
              const root = document.documentElement;
              const btn = document.querySelector('#scale-toggle, [data-scale-toggle], [data-action="toggle-scale"], button[aria-controls*="scale"]');
              if (!btn) return { ok: false, reason: 'A/A+ scale toggle button not found' };
              const s0 = root.getAttribute('data-scale') || 'normal';
              btn.click();
              const s1 = root.getAttribute('data-scale') || '';
              btn.click();
              const s2 = root.getAttribute('data-scale') || 'normal';
              return { ok: s1 === 'large' && s2 !== 'large', s0, s1, s2 };
            })()
            """
        )
        if not scale_res.get("ok"):
            errors.append(f"Interactive A/A+ toggle failed: {scale_res}")
        print(f"  [Interactive 2/4] A/A+ scale toggle ({scale_res}): {'PASS' if scale_res.get('ok') else 'FAIL'}")

        # 3c. Observatory Light/Dark mockup switcher test
        obs_res = cdp.evaluate(
            """
            (async () => {
              const btns = [...document.querySelectorAll('[data-observatory-theme], [data-observatory-mode], [data-mockup-theme], [data-mockup-variant], [data-obs-variant]')];
              const darkBtn = btns.find(b => /dark/i.test(b.dataset.observatoryTheme || b.dataset.observatoryMode || b.dataset.mockupTheme || b.dataset.mockupVariant || b.dataset.obsVariant || b.textContent || ''));
              const lightBtn = btns.find(b => /light/i.test(b.dataset.observatoryTheme || b.dataset.observatoryMode || b.dataset.mockupTheme || b.dataset.mockupVariant || b.dataset.obsVariant || b.textContent || ''));
              if (!darkBtn || !lightBtn) {
                return { ok: false, reason: 'Observatory Light/Dark switcher buttons not found' };
              }
              const getActiveObsSrc = () => {
                const imgs = [...document.querySelectorAll('img')].filter(img => {
                  const s = img.getAttribute('src') || '';
                  if (!s.includes('mockup-observatory')) return false;
                  const cs = getComputedStyle(img);
                  return cs.display !== 'none' && cs.visibility !== 'hidden' && !img.hidden;
                });
                return imgs.map(i => ({ src: i.getAttribute('src') || '', complete: i.complete, nw: i.naturalWidth }));
              };
              darkBtn.click();
              await new Promise(r => setTimeout(r, 150));
              const darkImgs = getActiveObsSrc();
              lightBtn.click();
              await new Promise(r => setTimeout(r, 150));
              const lightImgs = getActiveObsSrc();
              const darkOk = darkImgs.some(i => i.src.includes('mockup-observatory-dark.png') && i.complete && i.nw > 0);
              const lightOk = lightImgs.some(i => i.src.includes('mockup-observatory-light.png') && i.complete && i.nw > 0);
              return { ok: darkOk && lightOk, darkImgs, lightImgs };
            })()
            """
        )
        if not obs_res.get("ok"):
            errors.append(f"Interactive Observatory Light/Dark mockup switcher failed: {obs_res}")
        else:
            loaded_plate_names.add("mockup-observatory-dark.png")
            loaded_plate_names.add("mockup-observatory-light.png")
        print(f"  [Interactive 3/4] Observatory Light/Dark switcher: {'PASS' if obs_res.get('ok') else 'FAIL'}")

        # 3d. Lightbox <dialog id="plate-lightbox"> + Escape + focus return test
        open_res = cdp.evaluate(
            """
            (async () => {
              const trigger = document.querySelector('.plate-zoom-trigger');
              const dlg = document.getElementById('plate-lightbox');
              if (!trigger) return { ok: false, reason: 'no .plate-zoom-trigger found' };
              if (!dlg) return { ok: false, reason: '#plate-lightbox not found' };
              trigger.scrollIntoView({ block: 'center' });
              trigger.focus();
              trigger.dataset.qaMarker = 'lightbox-origin';
              trigger.click();
              const dlgImg = dlg.querySelector('img');
              const deadline = Date.now() + 1000;
              while (dlgImg && !(dlgImg.complete && dlgImg.naturalWidth > 0) && Date.now() < deadline) {
                await new Promise(r => setTimeout(r, 25));
              }
              return {
                ok: dlg.tagName === 'DIALOG' && dlg.open === true,
                tagName: dlg.tagName,
                open: dlg.open,
                imgComplete: dlgImg ? (dlgImg.complete && dlgImg.naturalWidth > 0) : false,
              };
            })()
            """
        )
        collect_events(0.15)
        # Send real Escape key via CDP Input.dispatchKeyEvent
        cdp.call(
            "Input.dispatchKeyEvent",
            {"type": "keyDown", "key": "Escape", "code": "Escape", "windowsVirtualKeyCode": 27},
        )
        cdp.call(
            "Input.dispatchKeyEvent",
            {"type": "keyUp", "key": "Escape", "code": "Escape", "windowsVirtualKeyCode": 27},
        )
        close_res = cdp.evaluate(
            """
            (async () => {
              await new Promise(r => setTimeout(r, 80));
              const dlg = document.getElementById('plate-lightbox');
              const active = document.activeElement;
              const trigger = document.querySelector('[data-qa-marker="lightbox-origin"]');
              return {
                closed: Boolean(dlg && dlg.open === false),
                focusReturned: Boolean(trigger && active === trigger),
                activeTag: active ? active.tagName + '.' + active.className : null,
              };
            })()
            """
        )
        lb_ok = bool(
            open_res.get("ok")
            and open_res.get("imgComplete")
            and close_res.get("closed")
            and close_res.get("focusReturned")
        )
        if not lb_ok:
            errors.append(f"Lightbox Escape/focus-return test failed: open={open_res}, close={close_res}")
        print(f"  [Interactive 4/4] Lightbox <dialog> + Escape + focus return: {'PASS' if lb_ok else 'FAIL'}")

        # 4. Verify all 11 expected plates were actually loaded cleanly in Chrome
        expected_names = {fname for fname, _, _ in EXPECTED_PNG_PLATES}
        missing_loaded = sorted(expected_names - loaded_plate_names)
        if missing_loaded:
            errors.append(f"Plates not loaded with naturalWidth > 0 in browser: {missing_loaded}")
        print(
            f"  [Plates Loaded] {len(expected_names) - len(missing_loaded)}/{len(expected_names)} "
            f"expected PNG plates verified in DOM: {'PASS' if not missing_loaded else 'FAIL'}"
        )

        # 5. Console, page error, failed network, external URL audit
        collect_events(0.25)
        if console_errors:
            errors.append(f"Console errors ({len(console_errors)}): {console_errors[:5]}")
        if page_errors:
            errors.append(f"Uncaught page errors ({len(page_errors)}): {page_errors[:5]}")
        if failed_requests:
            errors.append(f"Failed network requests ({len(failed_requests)}): {failed_requests[:5]}")
        if external_requests:
            errors.append(f"External URLs requested ({len(external_requests)}): {external_requests[:5]}")

        print(
            f"  [Network/Console] console_err={len(console_errors)} page_err={len(page_errors)} "
            f"failed_net={len(failed_requests)} external_urls={len(external_requests)}"
        )

        for err in errors:
            print(f"  FAIL: {err}")
        overall_ok &= len(errors) == 0
        return overall_ok

    finally:
        if cdp is not None:
            cdp.close()
        if proc is not None and proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                proc.kill()
        if server is not None:
            server.shutdown()
            server.server_close()
        shutil.rmtree(profile_dir, ignore_errors=True)
        if own_shot_dir:
            shutil.rmtree(shot_dir, ignore_errors=True)


# ---------------------------------------------------------------------------
# Entrypoint
# ---------------------------------------------------------------------------


def main() -> int:
    default_design_dir = Path(__file__).resolve().parent.parent / "design"
    parser = argparse.ArgumentParser(
        description="Stage 2 Phase A Automated & Browser QA Harness for /var/www/samilab/design/brand-book/"
    )
    parser.add_argument(
        "--mode",
        choices=("all", "static", "images", "browser"),
        default="all",
        help="QA suite to run (default: all)",
    )
    parser.add_argument(
        "--design-dir",
        type=Path,
        default=default_design_dir,
        help=f"Path to design directory (default: {default_design_dir})",
    )
    parser.add_argument(
        "--screenshot-dir",
        type=Path,
        default=None,
        help="Optional directory to keep Chrome CDP viewport PNG screenshots for visual inspection.",
    )
    parser.add_argument(
        "--url",
        default=DEFAULT_STAGE2_URL,
        help=f"Target URL for browser mode (default: {DEFAULT_STAGE2_URL})",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=30.0,
        help="CDP / browser timeout in seconds (default: 30.0)",
    )
    args = parser.parse_args()
    design_dir: Path = args.design_dir.resolve()

    if not design_dir.is_dir():
        print(f"ERROR: Design directory does not exist: {design_dir}", file=sys.stderr)
        return 2

    print(f"=== Samilab Stage 2 Phase A QA (mode={args.mode}, design={design_dir}) ===\n")

    overall_ok = True
    if args.mode in ("all", "static"):
        overall_ok &= run_static_mode(design_dir)
        print()

    if args.mode in ("all", "images"):
        overall_ok &= run_images_mode(design_dir)
        print()

    if args.mode in ("all", "browser"):
        overall_ok &= run_browser_mode(design_dir, args.url, args.screenshot_dir, args.timeout)
        print()

    print("=== SUMMARY ===")
    print("RESULT: PASS" if overall_ok else "RESULT: FAIL")
    return 0 if overall_ok else 1


if __name__ == "__main__":
    sys.exit(main())
