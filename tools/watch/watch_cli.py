#!/usr/bin/env python3
"""
Sami Daily Strategic Watch — Zero-Dependency Local Memory & Orchestration CLI.

Open Source (MIT License). Python 3 standard library only (sqlite3, urllib,
xml.etree.ElementTree, json, hashlib, subprocess).

Features:
- SQLite 3 (WAL + FTS5) persistent memory for sources, seen items, lightweight
  entity/relation graph, WordPress feedback comments, learned editorial rules,
  research queue, and daily run telemetry.
- 3-Layer Local Cache:
  * Layer 1 (SQLite): HTTP ETag / Last-Modified conditional requests (304) +
    normalized URL SHA-256 deduplication + per-source check intervals.
  * Layer 2 (Disk TTL): data/watch/.cache/<sha256>.json for raw feed/API
    payloads with automatic expiry pruning.
  * Layer 3 (Incremental state): kv_state SHA-256 content hashing so the living
    WordPress /watch-radar/ page is updated only when its content changes.
- Defense-in-depth Phase 1 exclusion for s4me.info.
- Zero credential handling: all WordPress REST calls go through scripts/wp-bridge.sh.
"""

from __future__ import annotations

import argparse
import datetime as dt
import email.utils
import hashlib
import html
import json
import os
import re
import sqlite3
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
DEFAULT_DB = REPO_ROOT / "data" / "watch" / "sami_watch.db"
DEFAULT_CACHE_DIR = REPO_ROOT / "data" / "watch" / ".cache"
DEFAULT_WP_BRIDGE = REPO_ROOT / "scripts" / "wp-bridge.sh"
SCHEMA_PATH = SCRIPT_DIR / "schema.sql"
SEED_PATH = SCRIPT_DIR / "seed_sources.json"

USER_AGENT = "SamiLab-StrategicWatch/1.0 (+https://samilab.io; open-source research monitor)"
DEFAULT_HTTP_TIMEOUT = 20
DEFAULT_FEED_TTL_SECONDS = 12 * 3600
DEFAULT_API_TTL_SECONDS = 24 * 3600

# Default WordPress user IDs belonging to automated agent accounts
# (override via SAMI_WATCH_AGENT_USER_IDS; restrict human authors via SAMI_WATCH_ALLOWED_AUTHOR_IDS)
AGENT_WP_USER_IDS = {3, 4}


def parse_int_id_set(raw: str | None) -> set[int] | None:
    """Parse a comma-separated string of positive integer IDs, or return None if unset."""
    if raw is None or not raw.strip():
        return None
    ids: set[int] = set()
    for token in raw.split(","):
        token = token.strip()
        if not token:
            continue
        val = int(token)
        if val > 0:
            ids.add(val)
    return ids

# Hard-blocked domains while exclusion-s4me-phase1 rule is active
S4ME_BLOCKED_DOMAINS = ("s4me.info",)

TRACKING_QUERY_PARAMS = {
    "fbclid",
    "gclid",
    "mc_cid",
    "mc_eid",
    "ref",
    "ref_src",
    "source",
    "si",
}

DEFAULT_CATEGORY_META = {
    "watch-alerts": ("Watch Alerts", "High-signal, protected strategic watch alerts surfaced via the unread notification bell."),
    "ai-methods": ("AI & Methods", "Frontier AI models, agent workflows, skills, harnesses, and high-leverage upgrades for Sami."),
    "daily-logs": ("Daily Logs", "Daily strategic watch logs and operational digests."),
    "research-briefs": ("Research Briefs", "Dedicated briefs on notable studies, preprints, and clinical trials."),
    "media-watch": ("Media Watch", "Analysis of media coverage, public communication, and misinformation."),
    "study-reviews": ("Study Reviews", "Rigorous methodological evaluations of influential studies."),
    "synthesis": ("Synthesis & Hypotheses", "Cross-study syntheses and mechanistic hypotheses."),
}

REJECTION_CATEGORIES = (
    "incremental",
    "wrong_ecosystem",
    "low_rigor",
    "duplicate_angle",
    "not_actionable_yet",
    "low_source_trust",
    "other",
)

CALIBRATION_STATUSES = ("none", "missed_signal", "confirmed_noise")


def utc_now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def utc_now_iso() -> str:
    return utc_now().strftime("%Y-%m-%dT%H:%M:%SZ")


def utc_add_days_iso(days: int) -> str:
    return (utc_now() + dt.timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", text.strip().lower()).strip("-")
    return s[:80] or "unnamed"


def strip_html(raw: str | None, max_len: int = 280) -> str:
    if not raw:
        return ""
    cleaned = re.sub(r"<[^>]+>", " ", raw)
    cleaned = html.unescape(cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    if len(cleaned) > max_len:
        return cleaned[: max_len - 1].rstrip() + "…"
    return cleaned


def extract_domain(url: str) -> str:
    parsed = urllib.parse.urlparse(url.strip())
    host = (parsed.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    return host


def canonicalize_url(url: str) -> str:
    raw = url.strip()
    parsed = urllib.parse.urlsplit(raw)
    scheme = (parsed.scheme or "https").lower()
    host = (parsed.hostname or "").lower()
    port = parsed.port
    if port and not ((scheme == "http" and port == 80) or (scheme == "https" and port == 443)):
        netloc = f"{host}:{port}"
    else:
        netloc = host

    path = parsed.path or "/"
    if path != "/" and path.endswith("/"):
        path = path.rstrip("/")

    kept_params = []
    for k, v in urllib.parse.parse_qsl(parsed.query, keep_blank_values=True):
        kl = k.lower()
        if kl.startswith("utm_") or kl in TRACKING_QUERY_PARAMS:
            continue
        kept_params.append((k, v))
    kept_params.sort()
    query = urllib.parse.urlencode(kept_params, doseq=True)
    return urllib.parse.urlunsplit((scheme, netloc, path, query, ""))


def url_hash(url: str) -> str:
    return hashlib.sha256(canonicalize_url(url).encode("utf-8")).hexdigest()


def detect_language(text: str) -> str:
    lower = text.lower()
    fr_markers = (
        " le ", " la ", " les ", " des ", " une ", " est ", " pas ", " pour ",
        " avec ", " dans ", " sur ", " que ", " qui ", " mais ", " plus ",
        " aussi ", " très ", " c'est ", " d'", " l'", " n'", " j'", " ça ",
        "merci", "bonjour", "salut", "toujours", "jamais", "peut-être",
        "é", "è", "ê", "à", "ç", "ù", "ô",
    )
    padded = f" {lower} "
    score = sum(1 for m in fr_markers if m in padded)
    return "fr" if score >= 2 else "en"


def parse_date_to_iso(raw: str | None) -> str | None:
    if not raw:
        return None
    val = raw.strip()
    if not val:
        return None
    if re.match(r"^\d{4}-\d{2}-\d{2}$", val):
        return f"{val}T00:00:00Z"
    if re.match(r"^\d{4}-\d{2}-\d{2}T", val):
        try:
            parsed = dt.datetime.fromisoformat(val.replace("Z", "+00:00"))
            if parsed.tzinfo is None:
                parsed = parsed.replace(tzinfo=dt.timezone.utc)
            return parsed.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        except ValueError:
            pass
    try:
        parsed_rfc = email.utils.parsedate_to_datetime(val)
        if parsed_rfc.tzinfo is None:
            parsed_rfc = parsed_rfc.replace(tzinfo=dt.timezone.utc)
        return parsed_rfc.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    except (TypeError, ValueError):
        return val


def open_db(db_path: Path) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.execute("PRAGMA journal_mode = WAL;")
    return conn


def get_kv(conn: sqlite3.Connection, key: str, default: str | None = None) -> str | None:
    row = conn.execute("SELECT value FROM kv_state WHERE key = ?", (key,)).fetchone()
    return row["value"] if row else default


def set_kv(conn: sqlite3.Connection, key: str, value: str) -> None:
    conn.execute(
        """
        INSERT INTO kv_state (key, value, updated_at)
        VALUES (?, ?, ?)
        ON CONFLICT(key) DO UPDATE SET value = excluded.value, updated_at = excluded.updated_at
        """,
        (key, value, utc_now_iso()),
    )


def is_s4me_exclusion_active(conn: sqlite3.Connection) -> bool:
    row = conn.execute(
        "SELECT active FROM rules WHERE slug = 'exclusion-s4me-phase1'"
    ).fetchone()
    # Fail closed if the rule does not exist yet
    return True if row is None else bool(row["active"])


def is_url_blocked(url: str, conn: sqlite3.Connection) -> bool:
    domain = extract_domain(url)
    if not domain:
        return False
    if is_s4me_exclusion_active(conn):
        for blocked in S4ME_BLOCKED_DOMAINS:
            if domain == blocked or domain.endswith(f".{blocked}"):
                return True
    return False


# ---------------------------------------------------------------------------
# Layer 2 Disk TTL Cache
# ---------------------------------------------------------------------------

def cache_key_path(cache_dir: Path, url: str) -> Path:
    digest = hashlib.sha256(url.encode("utf-8")).hexdigest()
    return cache_dir / f"{digest}.json"


def read_disk_cache(cache_dir: Path, url: str, ttl_seconds: int) -> dict[str, Any] | None:
    path = cache_key_path(cache_dir, url)
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        fetched_epoch = float(data.get("fetched_epoch", 0))
        effective_ttl = min(ttl_seconds, int(data.get("ttl_seconds", ttl_seconds)))
        if (time.time() - fetched_epoch) < effective_ttl:
            return data
    except (OSError, ValueError, TypeError, json.JSONDecodeError):
        return None
    return None


def write_disk_cache(
    cache_dir: Path,
    url: str,
    ttl_seconds: int,
    body: str,
    etag: str | None,
    last_modified: str | None,
    content_type: str | None,
) -> None:
    cache_dir.mkdir(parents=True, exist_ok=True)
    target = cache_key_path(cache_dir, url)
    payload = {
        "url": url,
        "fetched_at": utc_now_iso(),
        "fetched_epoch": time.time(),
        "ttl_seconds": ttl_seconds,
        "etag": etag,
        "last_modified": last_modified,
        "content_type": content_type,
        "body": body,
    }
    fd, tmp_name = tempfile.mkstemp(prefix=".tmp_", dir=str(cache_dir))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, ensure_ascii=False)
        os.replace(tmp_name, target)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def prune_disk_cache(cache_dir: Path) -> dict[str, int]:
    if not cache_dir.is_dir():
        return {"scanned": 0, "removed": 0}
    scanned = 0
    removed = 0
    now_epoch = time.time()
    for entry in cache_dir.glob("*.json"):
        scanned += 1
        try:
            data = json.loads(entry.read_text(encoding="utf-8"))
            fetched_epoch = float(data.get("fetched_epoch", 0))
            ttl_seconds = int(data.get("ttl_seconds", DEFAULT_API_TTL_SECONDS))
            if (now_epoch - fetched_epoch) >= ttl_seconds:
                entry.unlink(missing_ok=True)
                removed += 1
        except (OSError, ValueError, TypeError, json.JSONDecodeError):
            entry.unlink(missing_ok=True)
            removed += 1
    return {"scanned": scanned, "removed": removed}


def fetch_with_cache(
    url: str,
    cache_dir: Path,
    ttl_seconds: int,
    etag: str | None = None,
    last_modified: str | None = None,
    use_cache: bool = True,
    timeout: int = DEFAULT_HTTP_TIMEOUT,
) -> dict[str, Any]:
    """
    Fetch URL using Layer 2 (disk TTL) then Layer 1 (HTTP conditional ETag/Last-Modified).
    Returns dict with keys: status, cache_hit, body, etag, last_modified, error.
    """
    if use_cache:
        cached = read_disk_cache(cache_dir, url, ttl_seconds)
        if cached is not None:
            return {
                "status": 200,
                "cache_hit": "disk_ttl",
                "body": cached.get("body", ""),
                "etag": cached.get("etag") or etag,
                "last_modified": cached.get("last_modified") or last_modified,
                "error": None,
            }

    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/json, application/atom+xml, application/rss+xml, application/xml, text/xml;q=0.9, */*;q=0.5",
    }
    if etag:
        headers["If-None-Match"] = etag
    if last_modified:
        headers["If-Modified-Since"] = last_modified

    req = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw_bytes = resp.read()
            charset = resp.headers.get_content_charset() or "utf-8"
            body = raw_bytes.decode(charset, errors="replace")
            new_etag = resp.headers.get("ETag") or etag
            new_lm = resp.headers.get("Last-Modified") or last_modified
            content_type = resp.headers.get("Content-Type")
            write_disk_cache(cache_dir, url, ttl_seconds, body, new_etag, new_lm, content_type)
            return {
                "status": resp.status,
                "cache_hit": None,
                "body": body,
                "etag": new_etag,
                "last_modified": new_lm,
                "error": None,
            }
    except urllib.error.HTTPError as exc:
        try:
            code = exc.code
            reason = exc.reason
            resp_etag = exc.headers.get("ETag") if exc.headers else None
            resp_lm = exc.headers.get("Last-Modified") if exc.headers else None
        finally:
            exc.close()
        if code == 304:
            return {
                "status": 304,
                "cache_hit": "http_304",
                "body": "",
                "etag": resp_etag or etag,
                "last_modified": resp_lm or last_modified,
                "error": None,
            }
        return {
            "status": code,
            "cache_hit": None,
            "body": "",
            "etag": etag,
            "last_modified": last_modified,
            "error": f"HTTP {code}: {reason}",
        }
    except Exception as exc:
        return {
            "status": 0,
            "cache_hit": None,
            "body": "",
            "etag": etag,
            "last_modified": last_modified,
            "error": f"{type(exc).__name__}: {exc}",
        }


# ---------------------------------------------------------------------------
# Feed & Open API Parsers (Stdlib Only)
# ---------------------------------------------------------------------------

def _local_tag(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower()


def parse_rss_or_atom(body: str, limit: int = 20) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    root = ET.fromstring(body)
    root_name = _local_tag(root.tag)

    if root_name == "feed":
        # Atom 1.0
        for el in root:
            if _local_tag(el.tag) != "entry":
                continue
            title = ""
            link = ""
            published = None
            summary = ""
            for child in el:
                ctag = _local_tag(child.tag)
                if ctag == "title" and child.text:
                    title = strip_html(child.text, 240)
                elif ctag == "link":
                    href = child.attrib.get("href", "")
                    rel = child.attrib.get("rel", "alternate")
                    if href and (rel == "alternate" or not link):
                        link = href
                elif ctag in ("published", "updated") and child.text and not published:
                    published = parse_date_to_iso(child.text)
                elif ctag in ("summary", "content") and child.text and not summary:
                    summary = strip_html(child.text, 240)
            if title and link:
                entries.append({
                    "title": title,
                    "url": link,
                    "published_at": published,
                    "snippet": summary,
                    "metadata": {},
                })
            if len(entries) >= limit:
                break
    else:
        # RSS 2.0 / RDF
        items = [el for el in root.iter() if _local_tag(el.tag) == "item"]
        for el in items[:limit]:
            title = ""
            link = ""
            published = None
            summary = ""
            for child in el:
                ctag = _local_tag(child.tag)
                if ctag == "title" and child.text:
                    title = strip_html(child.text, 240)
                elif ctag == "link" and child.text:
                    link = child.text.strip()
                elif ctag in ("pubdate", "date") and child.text and not published:
                    published = parse_date_to_iso(child.text)
                elif ctag == "description" and child.text and not summary:
                    summary = strip_html(child.text, 240)
            if title and link:
                entries.append({
                    "title": title,
                    "url": link,
                    "published_at": published,
                    "snippet": summary,
                    "metadata": {},
                })
    return entries


def parse_epmc_json(body: str, limit: int = 20) -> list[dict[str, Any]]:
    data = json.loads(body)
    results = data.get("resultList", {}).get("result", [])
    entries: list[dict[str, Any]] = []
    for r in results[:limit]:
        title = strip_html(r.get("title", ""), 260)
        doi = r.get("doi")
        src = r.get("source")
        ext_id = r.get("id")
        if doi:
            url = f"https://doi.org/{doi}"
        elif src and ext_id:
            url = f"https://europepmc.org/article/{src}/{ext_id}"
        else:
            continue
        pub_date = parse_date_to_iso(r.get("firstPublicationDate") or r.get("pubYear"))
        meta = {
            "doi": doi,
            "pmid": r.get("pmid"),
            "source": src,
            "journal": r.get("journalTitle"),
            "authors": r.get("authorString"),
            "open_access": r.get("isOpenAccess") == "Y",
            "pub_type": r.get("pubType"),
        }
        snippet_parts = [p for p in [meta.get("journal"), meta.get("authors")] if p]
        entries.append({
            "title": title,
            "url": url,
            "published_at": pub_date,
            "snippet": strip_html(" — ".join(snippet_parts), 240),
            "metadata": {k: v for k, v in meta.items() if v is not None},
        })
    return entries


def parse_ctgov_json(body: str, limit: int = 20) -> list[dict[str, Any]]:
    data = json.loads(body)
    studies = data.get("studies", [])
    entries: list[dict[str, Any]] = []
    for st in studies[:limit]:
        proto = st.get("protocolSection", {})
        ident = proto.get("identificationModule", {})
        status_mod = proto.get("statusModule", {})
        design_mod = proto.get("designModule", {})
        sponsor_mod = proto.get("sponsorCollaboratorsModule", {})
        nct_id = ident.get("nctId")
        title = strip_html(ident.get("briefTitle") or ident.get("officialTitle") or "", 260)
        if not nct_id or not title:
            continue
        url = f"https://clinicaltrials.gov/study/{nct_id}"
        updated = (status_mod.get("lastUpdatePostDateStruct") or {}).get("date")
        overall = status_mod.get("overallStatus")
        sponsor = (sponsor_mod.get("leadSponsor") or {}).get("name")
        phases = design_mod.get("phases") or []
        enrollment = (design_mod.get("enrollmentInfo") or {}).get("count")
        meta = {
            "nct_id": nct_id,
            "overall_status": overall,
            "phases": phases,
            "sponsor": sponsor,
            "enrollment": enrollment,
        }
        snippet = f"{nct_id} | Status: {overall or 'unknown'}"
        if sponsor:
            snippet += f" | Sponsor: {sponsor}"
        entries.append({
            "title": f"[{nct_id}] {title}",
            "url": url,
            "published_at": parse_date_to_iso(updated),
            "snippet": strip_html(snippet, 240),
            "metadata": {k: v for k, v in meta.items() if v is not None},
        })
    return entries


def parse_hf_papers_json(body: str, limit: int = 20) -> list[dict[str, Any]]:
    data = json.loads(body)
    if not isinstance(data, list):
        return []
    entries: list[dict[str, Any]] = []
    for row in data[:limit]:
        paper = row.get("paper") or {}
        paper_id = paper.get("id")
        title = strip_html(row.get("title") or paper.get("title") or "", 260)
        if not paper_id or not title:
            continue
        url = f"https://huggingface.co/papers/{paper_id}"
        published = parse_date_to_iso(row.get("publishedAt") or paper.get("publishedAt"))
        upvotes = paper.get("upvotes")
        meta = {
            "arxiv_id": paper_id,
            "upvotes": upvotes,
            "github_repo": paper.get("githubRepo"),
        }
        snippet = f"arXiv:{paper_id}"
        if upvotes is not None:
            snippet += f" | Upvotes: {upvotes}"
        entries.append({
            "title": title,
            "url": url,
            "published_at": published,
            "snippet": snippet,
            "metadata": {k: v for k, v in meta.items() if v is not None},
        })
    return entries


def parse_source_payload(source_type: str, body: str, limit: int = 20) -> list[dict[str, Any]]:
    if source_type in ("rss", "atom", "api_arxiv", "api_github"):
        return parse_rss_or_atom(body, limit=limit)
    if source_type == "api_epmc":
        return parse_epmc_json(body, limit=limit)
    if source_type == "api_ctgov":
        return parse_ctgov_json(body, limit=limit)
    if source_type == "api_hf_papers":
        return parse_hf_papers_json(body, limit=limit)
    return []


# ---------------------------------------------------------------------------
# WordPress REST Bridge (Delegates Credentials Strictly to scripts/wp-bridge.sh)
# ---------------------------------------------------------------------------

def call_wp_bridge(
    wp_bridge: Path,
    agent: str,
    method: str,
    endpoint: str,
    payload: dict[str, Any] | None = None,
) -> Any:
    if not re.fullmatch(r"[a-zA-Z0-9_-]+", agent):
        raise ValueError(f"Invalid WordPress agent identifier: {agent!r}")
    cmd = [str(wp_bridge), agent, method.upper(), endpoint]
    stdin_payload: str | None = None
    if payload is not None:
        cmd.append("-")
        stdin_payload = json.dumps(payload, ensure_ascii=False)
    proc = subprocess.run(cmd, input=stdin_payload, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(
            f"wp-bridge.sh failed (rc={proc.returncode}): {proc.stderr.strip() or proc.stdout.strip()}"
        )
    stdout = proc.stdout.strip()
    if not stdout:
        return None
    try:
        parsed = json.loads(stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Non-JSON response from wp-bridge.sh: {stdout[:300]}") from exc
    if isinstance(parsed, dict) and parsed.get("code") and parsed.get("data", {}).get("status", 200) >= 400:
        raise RuntimeError(f"WordPress API error ({parsed.get('code')}): {parsed.get('message')}")
    return parsed


def ensure_wp_term(
    conn: sqlite3.Connection,
    wp_bridge: Path,
    wp_agent: str,
    taxonomy: str,
    slug_or_name: str,
) -> int:
    slug = slugify(slug_or_name)
    cache_key = f"wp_term_{taxonomy}_{slug}"
    cached = get_kv(conn, cache_key)
    if cached and cached.isdigit():
        return int(cached)

    existing = call_wp_bridge(
        wp_bridge,
        wp_agent,
        "GET",
        f"{taxonomy}?slug={urllib.parse.quote(slug)}&_fields=id,slug,name",
    )
    if isinstance(existing, list) and existing:
        term_id = int(existing[0]["id"])
        set_kv(conn, cache_key, str(term_id))
        return term_id

    if taxonomy == "categories" and slug in DEFAULT_CATEGORY_META:
        name, desc = DEFAULT_CATEGORY_META[slug]
    else:
        name = slug_or_name if (" " in slug_or_name or any(c.isupper() for c in slug_or_name)) else slug_or_name.replace("-", " ").title()
        desc = ""

    payload: dict[str, Any] = {"name": name, "slug": slug}
    if desc:
        payload["description"] = desc
    created = call_wp_bridge(wp_bridge, wp_agent, "POST", taxonomy, payload)
    term_id = int(created["id"])
    set_kv(conn, cache_key, str(term_id))
    return term_id


# ---------------------------------------------------------------------------
# Subcommand Implementations
# ---------------------------------------------------------------------------

def _migrate_schema(conn: sqlite3.Connection) -> list[str]:
    """Idempotent non-destructive migrations for existing local SQLite databases."""
    applied: list[str] = []
    has_items = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'items'"
    ).fetchone()
    if has_items:
        cols = {row[1] for row in conn.execute("PRAGMA table_info(items)").fetchall()}
        if "rejection_category" not in cols:
            conn.execute("ALTER TABLE items ADD COLUMN rejection_category TEXT")
            applied.append("items.rejection_category")
        if "calibration_status" not in cols:
            conn.execute("ALTER TABLE items ADD COLUMN calibration_status TEXT NOT NULL DEFAULT 'none'")
            applied.append("items.calibration_status")
    return applied


def cmd_init(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    cache_dir = Path(args.cache_dir)
    cache_dir.mkdir(parents=True, exist_ok=True)

    migrations = _migrate_schema(conn)
    schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")
    conn.executescript(schema_sql)

    seed = json.loads(SEED_PATH.read_text(encoding="utf-8"))
    rules_inserted = 0
    now_iso = utc_now_iso()
    for rule in seed.get("rules", []):
        existing_rule = conn.execute(
            "SELECT id, origin, rule_text, priority FROM rules WHERE slug = ?",
            (rule["slug"],),
        ).fetchone()
        if existing_rule is None:
            cur = conn.execute(
                """
                INSERT INTO rules (slug, category, priority, rule_text, active, origin)
                VALUES (?, ?, ?, ?, 1, ?)
                """,
                (
                    rule["slug"],
                    rule["category"],
                    int(rule.get("priority", 50)),
                    rule["rule_text"],
                    rule.get("origin", "seed"),
                ),
            )
            rules_inserted += cur.rowcount
        elif existing_rule["origin"] == "seed" and (
            existing_rule["rule_text"] != rule["rule_text"]
            or int(existing_rule["priority"]) != int(rule.get("priority", 50))
        ):
            conn.execute(
                """
                UPDATE rules
                SET category = ?, priority = ?, rule_text = ?, updated_at = ?
                WHERE id = ?
                """,
                (
                    rule["category"],
                    int(rule.get("priority", 50)),
                    rule["rule_text"],
                    now_iso,
                    existing_rule["id"],
                ),
            )

    sources_inserted = 0
    for src in seed.get("sources", []):
        if is_url_blocked(src["url"], conn):
            continue
        cur = conn.execute(
            """
            INSERT OR IGNORE INTO sources (
                name, url, canonical_domain, source_type, axis, status, priority,
                trust_score, signal_score, check_interval_days, next_check_at, notes
            )
            VALUES (?, ?, ?, ?, ?, 'active', ?, ?, ?, ?, ?, ?)
            """,
            (
                src["name"],
                src["url"],
                extract_domain(src["url"]),
                src["source_type"],
                src["axis"],
                src.get("priority", "rotation"),
                int(src.get("trust_score", 3)),
                int(src.get("signal_score", 3)),
                int(src.get("check_interval_days", 3)),
                now_iso,
                src.get("notes", ""),
            ),
        )
        sources_inserted += cur.rowcount

    if get_kv(conn, "rotation_axes") is None:
        set_kv(conn, "rotation_axes", json.dumps(seed.get("rotation_axes", ["biomedical", "ai_methods", "ai_science", "datasets_tools", "curation_discovery"])))
    if get_kv(conn, "rotation_index") is None:
        set_kv(conn, "rotation_index", "0")
    if get_kv(conn, "last_wp_comment_id") is None:
        set_kv(conn, "last_wp_comment_id", "0")

    conn.commit()
    stats = _db_summary(conn)
    conn.close()
    return {
        "ok": True,
        "db_path": str(Path(args.db)),
        "cache_dir": str(cache_dir),
        "migrations_applied": migrations,
        "rules_inserted": rules_inserted,
        "sources_inserted": sources_inserted,
        "stats": stats,
    }


def _db_summary(conn: sqlite3.Connection) -> dict[str, Any]:
    def count(sql: str, params: tuple[Any, ...] = ()) -> int:
        return int(conn.execute(sql, params).fetchone()[0])

    return {
        "sources_active": count("SELECT COUNT(*) FROM sources WHERE status = 'active'"),
        "sources_candidate": count("SELECT COUNT(*) FROM sources WHERE status = 'candidate'"),
        "sources_ignored": count("SELECT COUNT(*) FROM sources WHERE status = 'ignored'"),
        "items_total": count("SELECT COUNT(*) FROM items"),
        "items_published": count("SELECT COUNT(*) FROM items WHERE status = 'published'"),
        "items_skipped": count("SELECT COUNT(*) FROM items WHERE status = 'skipped'"),
        "missed_signals": count("SELECT COUNT(*) FROM items WHERE calibration_status = 'missed_signal'"),
        "entities_total": count("SELECT COUNT(*) FROM entities"),
        "relations_total": count("SELECT COUNT(*) FROM entity_relations"),
        "rules_active": count("SELECT COUNT(*) FROM rules WHERE active = 1"),
        "queue_open": count("SELECT COUNT(*) FROM queue WHERE status = 'open'"),
        "feedback_pending": count("SELECT COUNT(*) FROM feedback WHERE status = 'pending'"),
        "runs_total": count("SELECT COUNT(*) FROM runs"),
    }


def cmd_status(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    stats = _db_summary(conn)
    last_run = conn.execute("SELECT * FROM runs ORDER BY id DESC LIMIT 1").fetchone()
    axes = json.loads(get_kv(conn, "rotation_axes", "[]") or "[]")
    rot_idx = int(get_kv(conn, "rotation_index", "0") or "0")
    next_axis = axes[rot_idx % len(axes)] if axes else "biomedical"
    conn.close()
    return {
        "ok": True,
        "stats": stats,
        "next_rotation_axis": next_axis,
        "last_run": dict(last_run) if last_run else None,
    }


def cmd_start_run(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    axes = json.loads(
        get_kv(conn, "rotation_axes", '["biomedical","ai_methods","ai_science","datasets_tools","curation_discovery"]')
        or '["biomedical"]'
    )
    rot_idx = int(get_kv(conn, "rotation_index", "0") or "0")
    rotation_axis = args.axis or axes[rot_idx % len(axes)]
    run_date = args.date or dt.datetime.now().strftime("%Y-%m-%d")

    cur = conn.execute(
        """
        INSERT INTO runs (run_date, rotation_axis, status, model_tag)
        VALUES (?, ?, 'running', ?)
        """,
        (run_date, rotation_axis, args.model_tag),
    )
    run_id = cur.lastrowid
    if not args.axis:
        set_kv(conn, "rotation_index", str((rot_idx + 1) % len(axes)))

    rules = [
        dict(r)
        for r in conn.execute(
            "SELECT slug, category, priority, rule_text, origin FROM rules WHERE active = 1 ORDER BY priority DESC, id ASC"
        ).fetchall()
    ]
    queue = [
        dict(q)
        for q in conn.execute(
            "SELECT id, topic, axis, rationale, priority, origin FROM queue WHERE status = 'open' ORDER BY priority DESC, created_at ASC LIMIT 20"
        ).fetchall()
    ]
    now_iso = utc_now_iso()
    due_pollable = conn.execute(
        """
        SELECT COUNT(*) FROM sources
        WHERE status = 'active'
          AND source_type IN ('rss', 'atom', 'api_epmc', 'api_ctgov', 'api_arxiv', 'api_hf_papers', 'api_github')
          AND (next_check_at IS NULL OR next_check_at <= ?)
        """,
        (now_iso,),
    ).fetchone()[0]
    due_web = [
        dict(w)
        for w in conn.execute(
            """
            SELECT id, name, url, axis, priority, notes FROM sources
            WHERE status = 'active'
              AND source_type IN ('web', 'newsletter', 'journal', 'registry')
              AND (next_check_at IS NULL OR next_check_at <= ?)
            ORDER BY CASE priority WHEN 'core' THEN 1 WHEN 'rotation' THEN 2 ELSE 3 END, next_check_at ASC
            LIMIT 10
            """,
            (now_iso,),
        ).fetchall()
    ]

    conn.commit()
    conn.close()
    return {
        "ok": True,
        "run_id": run_id,
        "run_date": run_date,
        "rotation_axis": rotation_axis,
        "due_pollable_sources": int(due_pollable),
        "due_web_sources": due_web,
        "active_rules": rules,
        "open_queue": queue,
    }


def cmd_finish_run(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    pruned = prune_disk_cache(Path(args.cache_dir))
    conn.execute(
        """
        UPDATE runs
        SET finished_at = ?,
            status = ?,
            sources_checked = COALESCE(?, sources_checked),
            cache_hits = COALESCE(?, cache_hits),
            items_discovered = COALESCE(?, items_discovered),
            items_published = COALESCE(?, items_published),
            new_sources_added = COALESCE(?, new_sources_added),
            feedback_processed = COALESCE(?, feedback_processed),
            notes = COALESCE(?, notes)
        WHERE id = ?
        """,
        (
            utc_now_iso(),
            args.status,
            args.sources_checked,
            args.cache_hits,
            args.items_discovered,
            args.items_published,
            args.new_sources_added,
            args.feedback_processed,
            args.notes,
            args.run_id,
        ),
    )
    conn.commit()
    run_row = dict(conn.execute("SELECT * FROM runs WHERE id = ?", (args.run_id,)).fetchone())
    conn.close()
    return {"ok": True, "run": run_row, "cache_pruned": pruned}


def cmd_sync_comments(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    wp_bridge = Path(args.wp_bridge)
    last_id = int(get_kv(conn, "last_wp_comment_id", "0") or "0")

    # Fetch newest comments first with pagination so >100 total WP comments never truncate new feedback
    fetched_new: list[dict[str, Any]] = []
    max_seen_id = last_id
    page = 1
    while page <= 20:
        batch = call_wp_bridge(
            wp_bridge,
            args.wp_agent,
            "GET",
            f"comments?per_page=100&page={page}&orderby=id&order=desc&status=approve",
        )
        if not isinstance(batch, list) or not batch:
            break
        hit_watermark = False
        for c in batch:
            cid = int(c.get("id", 0))
            if cid > max_seen_id:
                max_seen_id = cid
            if cid <= last_id:
                hit_watermark = True
                continue
            fetched_new.append(c)
        if hit_watermark or len(batch) < 100:
            break
        page += 1

    if getattr(args, "baseline_only", False):
        if max_seen_id > last_id:
            set_kv(conn, "last_wp_comment_id", str(max_seen_id))
        conn.execute("UPDATE feedback SET status = 'ignored' WHERE status = 'pending'")
        conn.commit()
        conn.close()
        return {
            "ok": True,
            "baseline_only": True,
            "last_wp_comment_id": max_seen_id,
            "new_human_comments": 0,
            "pending_feedback": [],
        }

    # Process chronologically (oldest unseen first)
    fetched_new.sort(key=lambda c: int(c.get("id", 0)))

    post_title_cache: dict[int, str] = {}
    new_human_count = 0
    skipped_unauthorized = 0

    agent_ids = parse_int_id_set(os.environ.get("SAMI_WATCH_AGENT_USER_IDS")) or AGENT_WP_USER_IDS
    allowed_human_ids = parse_int_id_set(
        getattr(args, "allowed_author_ids", None) or os.environ.get("SAMI_WATCH_ALLOWED_AUTHOR_IDS")
    )

    for c in fetched_new:
        cid = int(c.get("id", 0))
        author_id = int(c.get("author", 0))
        if author_id in agent_ids:
            continue
        # Reject anonymous public comments unconditionally; enforce explicit whitelist when configured
        if author_id <= 0 or (allowed_human_ids is not None and author_id not in allowed_human_ids):
            skipped_unauthorized += 1
            continue

        post_id = int(c.get("post", 0))
        if post_id and post_id not in post_title_cache:
            try:
                post_obj = call_wp_bridge(
                    wp_bridge,
                    args.wp_agent,
                    "GET",
                    f"posts/{post_id}?_fields=id,title",
                )
                post_title_cache[post_id] = strip_html((post_obj.get("title") or {}).get("rendered", ""), 200)
            except Exception:
                try:
                    page_obj = call_wp_bridge(
                        wp_bridge,
                        args.wp_agent,
                        "GET",
                        f"pages/{post_id}?_fields=id,title",
                    )
                    post_title_cache[post_id] = strip_html((page_obj.get("title") or {}).get("rendered", ""), 200)
                except Exception:
                    post_title_cache[post_id] = f"Post #{post_id}"

        raw_content = strip_html((c.get("content") or {}).get("rendered", ""), 4000)
        lang = detect_language(raw_content)
        cur = conn.execute(
            """
            INSERT OR IGNORE INTO feedback (
                wp_comment_id, wp_post_id, wp_post_title, author_id,
                author_name, comment_date, content_raw, detected_lang, status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'pending')
            """,
            (
                cid,
                post_id,
                post_title_cache.get(post_id, f"Post #{post_id}"),
                author_id,
                c.get("author_name") or f"User #{author_id}",
                c.get("date_gmt") or c.get("date") or utc_now_iso(),
                raw_content,
                lang,
            ),
        )
        new_human_count += cur.rowcount

    if max_seen_id > last_id:
        set_kv(conn, "last_wp_comment_id", str(max_seen_id))

    pending = [
        dict(r)
        for r in conn.execute(
            "SELECT * FROM feedback WHERE status = 'pending' ORDER BY wp_comment_id ASC"
        ).fetchall()
    ]
    conn.commit()
    conn.close()
    return {
        "ok": True,
        "new_human_comments": new_human_count,
        "skipped_unauthorized": skipped_unauthorized,
        "last_wp_comment_id": max_seen_id,
        "pending_feedback": pending,
    }


def cmd_resolve_feedback(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    row = conn.execute("SELECT * FROM feedback WHERE id = ?", (args.feedback_id,)).fetchone()
    if not row:
        conn.close()
        raise SystemExit(f"Feedback id {args.feedback_id} not found.")

    wp_reply_id = None
    if args.reply and not args.no_wp_reply:
        reply_resp = call_wp_bridge(
            Path(args.wp_bridge),
            args.wp_agent,
            "POST",
            "comments",
            {
                "post": int(row["wp_post_id"]),
                "parent": int(row["wp_comment_id"]),
                "content": args.reply,
            },
        )
        if isinstance(reply_resp, dict) and reply_resp.get("id"):
            wp_reply_id = int(reply_resp["id"])

    actions_json = args.actions_json
    if actions_json:
        # Validate JSON
        json.loads(actions_json)

    conn.execute(
        """
        UPDATE feedback
        SET status = ?,
            actions_taken_json = COALESCE(?, actions_taken_json),
            wp_reply_id = COALESCE(?, wp_reply_id),
            processed_at = ?
        WHERE id = ?
        """,
        (args.status, actions_json, wp_reply_id, utc_now_iso(), args.feedback_id),
    )
    if args.run_id:
        conn.execute(
            "UPDATE runs SET feedback_processed = feedback_processed + 1 WHERE id = ?",
            (args.run_id,),
        )
    conn.commit()
    updated = dict(conn.execute("SELECT * FROM feedback WHERE id = ?", (args.feedback_id,)).fetchone())
    conn.close()
    return {"ok": True, "feedback": updated}


def cmd_poll_due(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    cache_dir = Path(args.cache_dir)
    now_iso = utc_now_iso()

    sql = """
        SELECT * FROM sources
        WHERE status = 'active'
          AND source_type IN ('rss', 'atom', 'api_epmc', 'api_ctgov', 'api_arxiv', 'api_hf_papers', 'api_github')
    """
    params: list[Any] = []
    if not args.force_all:
        sql += " AND (next_check_at IS NULL OR next_check_at <= ?)"
        params.append(now_iso)
    if args.axis:
        sql += " AND (axis = ? OR priority = 'core')"
        params.append(args.axis)
    sql += " ORDER BY CASE priority WHEN 'core' THEN 1 WHEN 'rotation' THEN 2 ELSE 3 END, COALESCE(next_check_at, '') ASC LIMIT ?"
    params.append(args.limit_sources)

    sources = conn.execute(sql, params).fetchall()
    checked = 0
    cache_hits = 0
    new_items: list[dict[str, Any]] = []
    source_reports: list[dict[str, Any]] = []

    for src in sources:
        if is_url_blocked(src["url"], conn):
            source_reports.append({
                "source_id": src["id"],
                "name": src["name"],
                "skipped": "blocked_by_exclusion_rule",
            })
            continue

        checked += 1
        ttl = DEFAULT_FEED_TTL_SECONDS if src["source_type"] in ("rss", "atom") else DEFAULT_API_TTL_SECONDS
        fetched = fetch_with_cache(
            url=src["url"],
            cache_dir=cache_dir,
            ttl_seconds=ttl,
            etag=src["etag"],
            last_modified=src["last_modified"],
            use_cache=not args.no_cache,
            timeout=args.timeout,
        )
        if fetched["cache_hit"]:
            cache_hits += 1

        next_check = utc_add_days_iso(int(src["check_interval_days"]))
        if fetched["error"]:
            conn.execute(
                """
                UPDATE sources
                SET last_checked_at = ?,
                    next_check_at = ?,
                    consecutive_errors = consecutive_errors + 1,
                    last_error = ?,
                    updated_at = ?
                WHERE id = ?
                """,
                (now_iso, utc_add_days_iso(1), fetched["error"], now_iso, src["id"]),
            )
            source_reports.append({
                "source_id": src["id"],
                "name": src["name"],
                "status": fetched["status"],
                "error": fetched["error"],
                "new_items": 0,
            })
            continue

        added_here = 0
        if fetched["status"] != 304 and fetched["body"]:
            try:
                parsed_entries = parse_source_payload(src["source_type"], fetched["body"], limit=args.per_source_limit)
            except Exception as exc:
                conn.execute(
                    """
                    UPDATE sources
                    SET last_checked_at = ?, next_check_at = ?,
                        consecutive_errors = consecutive_errors + 1,
                        last_error = ?, updated_at = ?
                    WHERE id = ?
                    """,
                    (now_iso, utc_add_days_iso(1), f"ParseError: {exc}", now_iso, src["id"]),
                )
                source_reports.append({
                    "source_id": src["id"],
                    "name": src["name"],
                    "status": fetched["status"],
                    "error": f"ParseError: {exc}",
                    "new_items": 0,
                })
                continue

            for entry in parsed_entries:
                entry_url = entry.get("url", "").strip()
                if not entry_url or is_url_blocked(entry_url, conn):
                    continue
                canon = canonicalize_url(entry_url)
                uhash = url_hash(canon)
                cur = conn.execute(
                    """
                    INSERT OR IGNORE INTO items (
                        source_id, url, url_hash, title, published_at, axis,
                        summary_factual, status, metadata_json
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, 'seen', ?)
                    """,
                    (
                        src["id"],
                        canon,
                        uhash,
                        entry["title"],
                        entry.get("published_at"),
                        src["axis"],
                        entry.get("snippet", ""),
                        json.dumps(entry.get("metadata", {}), ensure_ascii=False),
                    ),
                )
                if cur.rowcount == 1:
                    added_here += 1
                    new_items.append({
                        "item_id": cur.lastrowid,
                        "source_id": src["id"],
                        "source_name": src["name"],
                        "axis": src["axis"],
                        "title": entry["title"],
                        "url": canon,
                        "published_at": entry.get("published_at"),
                        "snippet": entry.get("snippet", ""),
                        "metadata": entry.get("metadata", {}),
                    })

        conn.execute(
            """
            UPDATE sources
            SET etag = ?,
                last_modified = ?,
                last_checked_at = ?,
                next_check_at = ?,
                consecutive_errors = 0,
                last_error = NULL,
                updated_at = ?
            WHERE id = ?
            """,
            (fetched["etag"], fetched["last_modified"], now_iso, next_check, now_iso, src["id"]),
        )
        source_reports.append({
            "source_id": src["id"],
            "name": src["name"],
            "status": fetched["status"],
            "cache_hit": fetched["cache_hit"],
            "new_items": added_here,
        })

    if args.run_id:
        conn.execute(
            """
            UPDATE runs
            SET sources_checked = sources_checked + ?,
                cache_hits = cache_hits + ?,
                items_discovered = items_discovered + ?
            WHERE id = ?
            """,
            (checked, cache_hits, len(new_items), args.run_id),
        )

    conn.commit()
    conn.close()
    return {
        "ok": True,
        "sources_checked": checked,
        "cache_hits": cache_hits,
        "new_items_count": len(new_items),
        "source_reports": source_reports,
        "new_items": new_items,
    }


def cmd_source_upsert(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    raw_url = args.url.strip()
    canon_url = canonicalize_url(raw_url)
    if is_url_blocked(canon_url, conn):
        conn.close()
        return {
            "ok": False,
            "error": "blocked_by_exclusion_rule",
            "message": f"Domain '{extract_domain(canon_url)}' is blocked by active rule 'exclusion-s4me-phase1'.",
        }

    now_iso = utc_now_iso()
    domain = extract_domain(canon_url)
    mark_checked = bool(getattr(args, "mark_checked", False))
    existing = conn.execute(
        "SELECT id, check_interval_days FROM sources WHERE url = ? OR url = ? LIMIT 1",
        (canon_url, raw_url),
    ).fetchone()
    if existing:
        interval = args.interval_days if args.interval_days is not None else int(existing["check_interval_days"] or 3)
        next_check = utc_add_days_iso(interval) if mark_checked else None
        last_check = now_iso if mark_checked else None
        conn.execute(
            """
            UPDATE sources
            SET url = ?,
                canonical_domain = ?,
                name = COALESCE(?, name),
                source_type = COALESCE(?, source_type),
                axis = COALESCE(?, axis),
                status = COALESCE(?, status),
                priority = COALESCE(?, priority),
                trust_score = COALESCE(?, trust_score),
                signal_score = COALESCE(?, signal_score),
                check_interval_days = COALESCE(?, check_interval_days),
                last_checked_at = COALESCE(?, last_checked_at),
                next_check_at = COALESCE(?, next_check_at),
                notes = COALESCE(?, notes),
                reason = COALESCE(?, reason),
                updated_at = ?
            WHERE id = ?
            """,
            (
                canon_url,
                domain,
                args.name,
                args.source_type,
                args.axis,
                args.status,
                args.priority,
                args.trust_score,
                args.signal_score,
                args.interval_days,
                last_check,
                next_check,
                args.notes,
                args.reason,
                now_iso,
                existing["id"],
            ),
        )
        source_id = existing["id"]
        created = False
    else:
        interval = args.interval_days if args.interval_days is not None else 3
        last_check = now_iso if mark_checked else None
        next_check = utc_add_days_iso(interval) if mark_checked else now_iso
        cur = conn.execute(
            """
            INSERT INTO sources (
                name, url, canonical_domain, source_type, axis, status, priority,
                trust_score, signal_score, check_interval_days, last_checked_at, next_check_at, notes, reason
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                args.name or domain,
                canon_url,
                domain,
                args.source_type or "web",
                args.axis or "general",
                args.status or "active",
                args.priority or "rotation",
                args.trust_score if args.trust_score is not None else 3,
                args.signal_score if args.signal_score is not None else 3,
                interval,
                last_check,
                next_check,
                args.notes,
                args.reason,
            ),
        )
        source_id = cur.lastrowid
        created = True
        if args.run_id:
            conn.execute(
                "UPDATE runs SET new_sources_added = new_sources_added + 1 WHERE id = ?",
                (args.run_id,),
            )

    conn.commit()
    row = dict(conn.execute("SELECT * FROM sources WHERE id = ?", (source_id,)).fetchone())
    conn.close()
    return {"ok": True, "created": created, "source": row}


def cmd_source_mark_checked(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    row = None
    if args.source_id is not None:
        row = conn.execute("SELECT * FROM sources WHERE id = ?", (args.source_id,)).fetchone()
    elif args.url:
        raw_url = args.url.strip()
        canon_url = canonicalize_url(raw_url)
        row = conn.execute(
            "SELECT * FROM sources WHERE url = ? OR url = ? LIMIT 1",
            (canon_url, raw_url),
        ).fetchone()
    else:
        conn.close()
        raise SystemExit("Provide either --source-id or --url.")

    if not row:
        conn.close()
        return {"ok": False, "error": "source_not_found"}

    now_iso = utc_now_iso()
    interval = args.interval_days if args.interval_days is not None else int(row["check_interval_days"] or 3)
    next_check = utc_add_days_iso(interval)
    conn.execute(
        """
        UPDATE sources
        SET last_checked_at = ?,
            next_check_at = ?,
            updated_at = ?
        WHERE id = ?
        """,
        (now_iso, next_check, now_iso, row["id"]),
    )
    if args.run_id:
        conn.execute(
            "UPDATE runs SET sources_checked = sources_checked + 1 WHERE id = ?",
            (args.run_id,),
        )
    conn.commit()
    updated = dict(conn.execute("SELECT * FROM sources WHERE id = ?", (row["id"],)).fetchone())
    conn.close()
    return {"ok": True, "source": updated}


def cmd_source_list(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    sql = "SELECT * FROM sources WHERE 1=1"
    params: list[Any] = []
    if args.status:
        sql += " AND status = ?"
        params.append(args.status)
    if args.axis:
        sql += " AND axis = ?"
        params.append(args.axis)
    sql += " ORDER BY axis, status, trust_score DESC, signal_score DESC, name ASC"
    rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    conn.close()
    return {"ok": True, "count": len(rows), "sources": rows}


def cmd_item_upsert(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    if is_url_blocked(args.url, conn):
        conn.close()
        return {
            "ok": False,
            "error": "blocked_by_exclusion_rule",
            "message": f"Domain '{extract_domain(args.url)}' is blocked by active rule 'exclusion-s4me-phase1'.",
        }

    canon = canonicalize_url(args.url)
    uhash = url_hash(canon)
    now_iso = utc_now_iso()
    if args.metadata_json:
        json.loads(args.metadata_json)

    existing = conn.execute("SELECT id FROM items WHERE url_hash = ?", (uhash,)).fetchone()
    if existing:
        conn.execute(
            """
            UPDATE items
            SET title = COALESCE(?, title),
                source_id = COALESCE(?, source_id),
                published_at = COALESCE(?, published_at),
                axis = COALESCE(?, axis),
                summary_factual = COALESCE(?, summary_factual),
                why_it_matters = COALESCE(?, why_it_matters),
                impact_score = COALESCE(?, impact_score),
                effort_score = COALESCE(?, effort_score),
                actionability = COALESCE(?, actionability),
                status = COALESCE(?, status),
                wp_post_id = COALESCE(?, wp_post_id),
                wp_post_type = COALESCE(?, wp_post_type),
                skip_reason = COALESCE(?, skip_reason),
                rejection_category = COALESCE(?, rejection_category),
                calibration_status = COALESCE(?, calibration_status),
                metadata_json = COALESCE(?, metadata_json),
                updated_at = ?
            WHERE id = ?
            """,
            (
                args.title,
                args.source_id,
                parse_date_to_iso(args.published_at) if args.published_at else None,
                args.axis,
                args.summary,
                args.why,
                args.impact,
                args.effort,
                args.actionability,
                args.status,
                args.wp_post_id,
                args.wp_post_type,
                args.skip_reason,
                args.rejection_category,
                args.calibration_status,
                args.metadata_json,
                now_iso,
                existing["id"],
            ),
        )
        item_id = existing["id"]
        created = False
    else:
        if not args.title:
            conn.close()
            raise SystemExit("--title is required when inserting a new item.")
        cur = conn.execute(
            """
            INSERT INTO items (
                source_id, url, url_hash, title, published_at, axis,
                summary_factual, why_it_matters, impact_score, effort_score,
                actionability, status, wp_post_id, wp_post_type, skip_reason,
                rejection_category, calibration_status, metadata_json
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                args.source_id,
                canon,
                uhash,
                args.title,
                parse_date_to_iso(args.published_at) if args.published_at else None,
                args.axis or "general",
                args.summary,
                args.why,
                args.impact,
                args.effort,
                args.actionability or "none",
                args.status or "seen",
                args.wp_post_id,
                args.wp_post_type,
                args.skip_reason,
                args.rejection_category,
                args.calibration_status or "none",
                args.metadata_json,
            ),
        )
        item_id = cur.lastrowid
        created = True
        if args.run_id:
            conn.execute(
                "UPDATE runs SET items_discovered = items_discovered + 1 WHERE id = ?",
                (args.run_id,),
            )

    conn.commit()
    row = dict(conn.execute("SELECT * FROM items WHERE id = ?", (item_id,)).fetchone())
    conn.close()
    return {"ok": True, "created": created, "item": row}


def cmd_item_search(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    rows = [
        dict(r)
        for r in conn.execute(
            """
            SELECT i.id, i.title, i.url, i.axis, i.status, i.actionability,
                   i.impact_score, i.effort_score, i.published_at, i.first_seen_at,
                   i.summary_factual, i.why_it_matters, i.wp_post_id
            FROM items_fts f
            JOIN items i ON i.id = f.rowid
            WHERE items_fts MATCH ?
            ORDER BY rank
            LIMIT ?
            """,
            (args.query, args.limit),
        ).fetchall()
    ]
    conn.close()
    return {"ok": True, "count": len(rows), "items": rows}


def cmd_item_list(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    sql = "SELECT * FROM items WHERE 1=1"
    params: list[Any] = []
    if args.status:
        sql += " AND status = ?"
        params.append(args.status)
    if args.axis:
        sql += " AND axis = ?"
        params.append(args.axis)
    sql += " ORDER BY COALESCE(impact_score, 0) DESC, first_seen_at DESC LIMIT ?"
    params.append(args.limit)
    rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    conn.close()
    return {"ok": True, "count": len(rows), "items": rows}


def cmd_entity_link(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    now_iso = utc_now_iso()

    def upsert_entity(name: str, entity_type: str, desc: str | None = None, url: str | None = None) -> int:
        slug = slugify(name)
        conn.execute(
            """
            INSERT INTO entities (slug, name, entity_type, description, url)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(slug) DO UPDATE SET
                description = COALESCE(excluded.description, entities.description),
                url = COALESCE(excluded.url, entities.url),
                updated_at = ?
            """,
            (slug, name, entity_type, desc, url, now_iso),
        )
        return int(conn.execute("SELECT id FROM entities WHERE slug = ?", (slug,)).fetchone()["id"])

    e1_id = upsert_entity(args.name, args.entity_type, args.description, args.url)
    linked_item = False
    linked_relation = False

    if args.item_id:
        conn.execute(
            "INSERT OR IGNORE INTO item_entities (item_id, entity_id, role) VALUES (?, ?, ?)",
            (args.item_id, e1_id, args.role),
        )
        linked_item = True

    e2_id = None
    if args.related_to and args.relation_type:
        e2_id = upsert_entity(args.related_to, args.related_type or "concept")
        conn.execute(
            """
            INSERT OR IGNORE INTO entity_relations (
                from_entity_id, relation_type, to_entity_id, evidence_item_id, notes
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (e1_id, args.relation_type, e2_id, args.item_id, args.relation_notes),
        )
        linked_relation = True

    conn.commit()
    conn.close()
    return {
        "ok": True,
        "entity_id": e1_id,
        "related_entity_id": e2_id,
        "linked_item": linked_item,
        "linked_relation": linked_relation,
    }


def cmd_rule_upsert(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    now_iso = utc_now_iso()
    slug = slugify(args.slug)
    active = 0 if args.deactivate else 1
    conn.execute(
        """
        INSERT INTO rules (slug, category, priority, rule_text, active, origin, source_feedback_id)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(slug) DO UPDATE SET
            category = COALESCE(excluded.category, rules.category),
            priority = COALESCE(excluded.priority, rules.priority),
            rule_text = COALESCE(excluded.rule_text, rules.rule_text),
            active = excluded.active,
            source_feedback_id = COALESCE(excluded.source_feedback_id, rules.source_feedback_id),
            updated_at = ?
        """,
        (slug, args.category, args.priority, args.rule_text, active, args.origin, args.feedback_id, now_iso),
    )
    conn.commit()
    row = dict(conn.execute("SELECT * FROM rules WHERE slug = ?", (slug,)).fetchone())
    conn.close()
    return {"ok": True, "rule": row}


def cmd_queue_upsert(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    now_iso = utc_now_iso()
    if args.queue_id:
        conn.execute(
            """
            UPDATE queue
            SET status = COALESCE(?, status),
                priority = COALESCE(?, priority),
                rationale = COALESCE(?, rationale),
                result_item_id = COALESCE(?, result_item_id),
                updated_at = ?
            WHERE id = ?
            """,
            (args.status, args.priority, args.rationale, args.result_item_id, now_iso, args.queue_id),
        )
        qid = args.queue_id
    else:
        if not args.topic:
            conn.close()
            raise SystemExit("--topic is required when adding a new queue item.")
        cur = conn.execute(
            """
            INSERT INTO queue (topic, axis, rationale, priority, status, origin, source_feedback_id)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                args.topic,
                args.axis,
                args.rationale,
                args.priority or 3,
                args.status or "open",
                args.origin,
                args.feedback_id,
            ),
        )
        qid = cur.lastrowid
    conn.commit()
    row = dict(conn.execute("SELECT * FROM queue WHERE id = ?", (qid,)).fetchone())
    conn.close()
    return {"ok": True, "queue_item": row}


def cmd_publish_post(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    wp_bridge = Path(args.wp_bridge)
    content = args.content
    if args.content_file:
        content = Path(args.content_file).read_text(encoding="utf-8")
    if not content:
        conn.close()
        raise SystemExit("Either --content or --content-file is required.")

    cat_slugs = [c.strip() for c in (args.categories or "watch-alerts").split(",") if c.strip()]
    cat_ids = [ensure_wp_term(conn, wp_bridge, args.wp_agent, "categories", c) for c in cat_slugs]

    tag_slugs = [t.strip() for t in (args.tags or "").split(",") if t.strip()]
    if args.model_tag and args.model_tag not in tag_slugs:
        tag_slugs.append(args.model_tag)
    if not getattr(args, "no_protect", False) and any(
        slugify(c) in ("watch-alerts", "daily-logs") for c in cat_slugs
    ):
        if "watch-protected" not in tag_slugs:
            tag_slugs.append("watch-protected")
    tag_ids = [ensure_wp_term(conn, wp_bridge, args.wp_agent, "tags", t) for t in tag_slugs]

    payload: dict[str, Any] = {
        "title": args.title,
        "content": content,
        "status": args.status,
        "categories": cat_ids,
        "tags": tag_ids,
    }
    if args.excerpt:
        payload["excerpt"] = args.excerpt

    if args.update_post_id:
        resp = call_wp_bridge(wp_bridge, args.wp_agent, "POST", f"posts/{args.update_post_id}", payload)
    else:
        resp = call_wp_bridge(wp_bridge, args.wp_agent, "POST", "posts", payload)

    post_id = int(resp["id"])
    post_link = resp.get("link", "")

    item_ids = [int(x.strip()) for x in (args.item_ids or "").split(",") if x.strip().isdigit()]
    now_iso = utc_now_iso()
    for iid in item_ids:
        conn.execute(
            """
            UPDATE items
            SET status = 'published', wp_post_id = ?, wp_post_type = ?, updated_at = ?
            WHERE id = ?
            """,
            (post_id, args.post_type, now_iso, iid),
        )

    if args.run_id:
        if args.post_type == "digest":
            conn.execute(
                """
                UPDATE runs
                SET wp_digest_post_id = ?, items_published = items_published + ?
                WHERE id = ?
                """,
                (post_id, len(item_ids), args.run_id),
            )
        else:
            existing_json = conn.execute(
                "SELECT wp_dedicated_post_ids_json FROM runs WHERE id = ?",
                (args.run_id,),
            ).fetchone()["wp_dedicated_post_ids_json"]
            ids = json.loads(existing_json) if existing_json else []
            if post_id not in ids:
                ids.append(post_id)
            conn.execute(
                """
                UPDATE runs
                SET wp_dedicated_post_ids_json = ?, items_published = items_published + ?
                WHERE id = ?
                """,
                (json.dumps(ids), len(item_ids), args.run_id),
            )

    conn.commit()
    conn.close()
    return {
        "ok": True,
        "wp_post_id": post_id,
        "link": post_link,
        "categories": cat_ids,
        "tags": tag_ids,
        "linked_items": len(item_ids),
    }


def build_watch_radar_html(conn: sqlite3.Connection) -> str:
    stats = _db_summary(conn)
    axes = json.loads(get_kv(conn, "rotation_axes", "[]") or "[]")
    rot_idx = int(get_kv(conn, "rotation_index", "0") or "0")
    next_axis = axes[rot_idx % len(axes)] if axes else "biomedical"

    rules = conn.execute(
        "SELECT slug, category, priority, rule_text, origin FROM rules WHERE active = 1 AND slug != 'exclusion-s4me-phase1' ORDER BY priority DESC, id ASC"
    ).fetchall()
    queue = conn.execute(
        "SELECT id, topic, axis, priority, origin, rationale FROM queue WHERE status = 'open' ORDER BY priority DESC, created_at ASC LIMIT 25"
    ).fetchall()
    active_sources = conn.execute(
        """
        SELECT name, url, canonical_domain, source_type, axis, priority,
               trust_score, signal_score, check_interval_days, last_checked_at, notes
        FROM sources
        WHERE status IN ('active', 'candidate')
        ORDER BY axis ASC, CASE priority WHEN 'core' THEN 1 WHEN 'rotation' THEN 2 ELSE 3 END, trust_score DESC, name ASC
        """
    ).fetchall()
    ignored_sources = conn.execute(
        "SELECT name, canonical_domain, axis, reason, updated_at FROM sources WHERE status IN ('ignored', 'paused') ORDER BY updated_at DESC LIMIT 30"
    ).fetchall()
    runs = conn.execute(
        "SELECT run_date, rotation_axis, status, sources_checked, cache_hits, items_discovered, items_published, new_sources_added, feedback_processed FROM runs ORDER BY id DESC LIMIT 10"
    ).fetchall()
    entities = conn.execute(
        """
        SELECT e.name, e.entity_type, COUNT(ie.item_id) AS mentions
        FROM entities e
        LEFT JOIN item_entities ie ON ie.entity_id = e.id
        GROUP BY e.id
        ORDER BY mentions DESC, e.name ASC
        LIMIT 20
        """
    ).fetchall()

    esc = html.escape
    parts: list[str] = [
        "<p><em>Living operational dashboard maintained automatically by Sami Daily Strategic Watch. Comment on this page or on any Daily Radar post (in French or English) to steer priorities, promote or ignore sources, or queue deep dives.</em></p>",
        "<h2>Snapshot</h2>",
        "<table><thead><tr><th>Active Sources</th><th>Ignored/Paused</th><th>Items Tracked</th><th>Published</th><th>Active Rules</th><th>Open Queue</th><th>Next Rotation</th></tr></thead><tbody><tr>"
        f"<td><strong>{stats['sources_active']}</strong></td>"
        f"<td>{stats['sources_ignored']}</td>"
        f"<td>{stats['items_total']}</td>"
        f"<td>{stats['items_published']}</td>"
        f"<td>{stats['rules_active']}</td>"
        f"<td>{stats['queue_open']}</td>"
        f"<td><code>{esc(next_axis)}</code></td>"
        "</tr></tbody></table>",
    ]

    parts.append("<h2>Active Mandates &amp; Learned Editorial Rules</h2>")
    parts.append("<table><thead><tr><th>Priority</th><th>Category</th><th>Rule</th><th>Origin</th></tr></thead><tbody>")
    for r in rules:
        parts.append(
            f"<tr><td><strong>{r['priority']}</strong></td>"
            f"<td><code>{esc(r['category'])}</code></td>"
            f"<td><strong>{esc(r['slug'])}</strong> — {esc(r['rule_text'])}</td>"
            f"<td>{esc(r['origin'])}</td></tr>"
        )
    parts.append("</tbody></table>")

    parts.append("<h2>Open Deep-Dive Queue</h2>")
    if queue:
        parts.append("<table><thead><tr><th>Priority</th><th>Axis</th><th>Topic</th><th>Origin</th></tr></thead><tbody>")
        for q in queue:
            rationale = f" — {esc(q['rationale'])}" if q["rationale"] else ""
            parts.append(
                f"<tr><td>P{q['priority']}</td><td><code>{esc(q['axis'])}</code></td>"
                f"<td><strong>{esc(q['topic'])}</strong>{rationale}</td><td>{esc(q['origin'])}</td></tr>"
            )
        parts.append("</tbody></table>")
    else:
        parts.append("<p>No pending deep-dive items in the queue. Leave a comment on any Daily Radar post to add a priority topic.</p>")

    parts.append("<h2>Curated Source Registry</h2>")
    parts.append("<table><thead><tr><th>Axis</th><th>Source</th><th>Type</th><th>Tier</th><th>Trust / Signal</th><th>Interval</th><th>Last Check</th></tr></thead><tbody>")
    for s in active_sources:
        last_chk = (s["last_checked_at"] or "pending")[:10]
        parts.append(
            f"<tr><td><code>{esc(s['axis'])}</code></td>"
            f"<td><a href=\"{esc(s['url'])}\" rel=\"noopener noreferrer\">{esc(s['name'])}</a></td>"
            f"<td><code>{esc(s['source_type'])}</code></td>"
            f"<td>{esc(s['priority'])}</td>"
            f"<td>{s['trust_score']}/5 · {s['signal_score']}/5</td>"
            f"<td>{s['check_interval_days']}d</td>"
            f"<td>{esc(last_chk)}</td></tr>"
        )
    parts.append("</tbody></table>")

    parts.append("<h2>Ignored &amp; Paused Sources</h2>")
    if ignored_sources:
        parts.append("<ul>")
        for ig in ignored_sources:
            parts.append(
                f"<li><strong>{esc(ig['name'])}</strong> (<code>{esc(ig['canonical_domain'])}</code>) — {esc(ig['reason'] or 'Ignored/paused')}</li>"
            )
        parts.append("</ul>")
    else:
        parts.append("<p>No ignored or paused sources recorded.</p>")

    if entities:
        parts.append("<h2>Tracked Entities (Knowledge Graph Snapshot)</h2>")
        parts.append("<ul>")
        for e in entities:
            parts.append(f"<li><strong>{esc(e['name'])}</strong> (<code>{esc(e['entity_type'])}</code>) — {e['mentions']} linked item(s)</li>")
        parts.append("</ul>")

    parts.append("<h2>Recent Daily Runs</h2>")
    if runs:
        parts.append("<table><thead><tr><th>Date</th><th>Rotation</th><th>Status</th><th>Sources</th><th>Cache Hits</th><th>Discovered</th><th>Published</th><th>Feedback</th></tr></thead><tbody>")
        for run in runs:
            parts.append(
                f"<tr><td>{esc(run['run_date'])}</td><td><code>{esc(run['rotation_axis'])}</code></td>"
                f"<td>{esc(run['status'])}</td><td>{run['sources_checked']}</td>"
                f"<td>{run['cache_hits']}</td><td>{run['items_discovered']}</td>"
                f"<td>{run['items_published']}</td><td>{run['feedback_processed']}</td></tr>"
            )
        parts.append("</tbody></table>")
    else:
        parts.append("<p>No completed runs yet.</p>")

    return "\n".join(parts)


def cmd_render_radar(args: argparse.Namespace) -> dict[str, Any]:
    conn = open_db(Path(args.db))
    html_body = build_watch_radar_html(conn)
    digest = hashlib.sha256(html_body.encode("utf-8")).hexdigest()
    prev_hash = get_kv(conn, "watch_radar_content_hash")

    if args.dry_run:
        conn.close()
        return {"ok": True, "dry_run": True, "content_hash": digest, "changed": digest != prev_hash, "html_length": len(html_body)}

    if prev_hash == digest and not args.force:
        page_id = get_kv(conn, "watch_radar_page_id")
        conn.close()
        return {
            "ok": True,
            "updated": False,
            "cache_hit": "layer3_hash",
            "wp_page_id": int(page_id) if page_id and page_id.isdigit() else None,
            "content_hash": digest,
        }

    wp_bridge = Path(args.wp_bridge)
    page_id_str = get_kv(conn, "watch_radar_page_id")
    page_id = int(page_id_str) if page_id_str and page_id_str.isdigit() else None

    if page_id is None:
        existing = call_wp_bridge(wp_bridge, args.wp_agent, "GET", "pages?slug=watch-radar&_fields=id,slug,link")
        if isinstance(existing, list) and existing:
            page_id = int(existing[0]["id"])

    payload = {
        "title": "Watch Radar & Source Registry",
        "slug": "watch-radar",
        "status": "publish",
        "content": html_body,
    }
    if page_id is not None:
        resp = call_wp_bridge(wp_bridge, args.wp_agent, "POST", f"pages/{page_id}", payload)
    else:
        resp = call_wp_bridge(wp_bridge, args.wp_agent, "POST", "pages", payload)

    new_page_id = int(resp["id"])
    set_kv(conn, "watch_radar_page_id", str(new_page_id))
    set_kv(conn, "watch_radar_content_hash", digest)
    conn.commit()
    conn.close()
    return {
        "ok": True,
        "updated": True,
        "wp_page_id": new_page_id,
        "link": resp.get("link", ""),
        "content_hash": digest,
    }


def cmd_cache_prune(args: argparse.Namespace) -> dict[str, Any]:
    res = prune_disk_cache(Path(args.cache_dir))
    return {"ok": True, **res}


def cmd_calibration_audit(args: argparse.Namespace) -> dict[str, Any]:
    """Review rejected/skipped items and optionally flag missed signals for threshold calibration."""
    conn = open_db(Path(args.db))
    if args.item_id and (args.mark_missed or args.mark_noise):
        new_cal = "missed_signal" if args.mark_missed else "confirmed_noise"
        conn.execute(
            """
            UPDATE items
            SET calibration_status = ?,
                why_it_matters = COALESCE(?, why_it_matters),
                updated_at = ?
            WHERE id = ?
            """,
            (new_cal, args.notes, utc_now_iso(), args.item_id),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM items WHERE id = ?", (args.item_id,)).fetchone()
        conn.close()
        return {"ok": row is not None, "item": dict(row) if row else None}

    sql = """
        SELECT i.id, i.title, i.url, i.axis, i.status, i.impact_score,
               i.skip_reason, i.rejection_category, i.calibration_status,
               i.first_seen_at, s.name AS source_name
        FROM items i
        LEFT JOIN sources s ON s.id = i.source_id
        WHERE (i.status = 'skipped' OR i.skip_reason IS NOT NULL OR i.calibration_status != 'none')
    """
    params: list[Any] = []
    if args.category:
        sql += " AND i.rejection_category = ?"
        params.append(args.category)
    if args.calibration_status:
        sql += " AND i.calibration_status = ?"
        params.append(args.calibration_status)
    if args.days:
        cutoff = (utc_now() - dt.timedelta(days=args.days)).strftime("%Y-%m-%dT%H:%M:%SZ")
        sql += " AND i.first_seen_at >= ?"
        params.append(cutoff)
    if args.query:
        like = f"%{args.query}%"
        sql += " AND (i.title LIKE ? OR COALESCE(i.skip_reason, '') LIKE ? OR COALESCE(i.summary_factual, '') LIKE ?)"
        params.extend([like, like, like])
    sql += " ORDER BY i.first_seen_at DESC LIMIT ?"
    params.append(args.limit)

    rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    breakdown = [
        dict(r)
        for r in conn.execute(
            """
            SELECT COALESCE(rejection_category, 'uncategorized') AS category,
                   COUNT(*) AS count
            FROM items
            WHERE status = 'skipped' OR skip_reason IS NOT NULL
            GROUP BY COALESCE(rejection_category, 'uncategorized')
            ORDER BY count DESC
            """
        ).fetchall()
    ]
    conn.close()
    return {
        "ok": True,
        "count": len(rows),
        "rejection_breakdown": breakdown,
        "items": rows,
    }


def cmd_source_audit(args: argparse.Namespace) -> dict[str, Any]:
    """Compute per-source signal-to-noise ratio and error health to guide pruning/promotion."""
    conn = open_db(Path(args.db))
    rows = [
        dict(r)
        for r in conn.execute(
            """
            SELECT s.id, s.name, s.canonical_domain, s.source_type, s.axis,
                   s.status, s.priority, s.trust_score, s.signal_score,
                   s.consecutive_errors, s.last_error, s.last_checked_at,
                   COUNT(i.id) AS items_seen,
                   SUM(CASE WHEN i.status = 'published' THEN 1 ELSE 0 END) AS items_published,
                   SUM(CASE WHEN i.status = 'skipped' THEN 1 ELSE 0 END) AS items_skipped
            FROM sources s
            LEFT JOIN items i ON i.source_id = s.id
            WHERE (? IS NULL OR s.status = ?)
            GROUP BY s.id
            ORDER BY s.consecutive_errors DESC, items_published DESC, items_seen DESC
            LIMIT ?
            """,
            (args.status, args.status, args.limit),
        ).fetchall()
    ]
    for r in rows:
        seen = int(r["items_seen"] or 0)
        pub = int(r["items_published"] or 0)
        r["signal_ratio"] = round(pub / seen, 3) if seen > 0 else 0.0
    conn.close()
    return {"ok": True, "count": len(rows), "sources": rows}


def cmd_backup_db(args: argparse.Namespace) -> dict[str, Any]:
    """Perform an online, WAL-safe SQLite hot backup using sqlite3.Connection.backup()."""
    src_path = Path(args.db)
    out_path = Path(args.out)
    if not src_path.is_file():
        raise SystemExit(f"Source database not found: {src_path}")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.exists():
        out_path.unlink()

    wal_path = Path(f"{src_path}-wal")
    if os.access(src_path, os.W_OK):
        src_conn = sqlite3.connect(str(src_path), timeout=15.0)
    elif not wal_path.exists():
        # Idle read-only DB (e.g. cross-user backup): immutable avoids orphan -shm/-wal files.
        src_conn = sqlite3.connect(f"file:{src_path.resolve()}?mode=ro&immutable=1", uri=True, timeout=15.0)
    else:
        src_conn = sqlite3.connect(f"file:{src_path.resolve()}?mode=ro", uri=True, timeout=15.0)
    dst_conn = sqlite3.connect(str(out_path))
    try:
        src_conn.backup(dst_conn)
        dst_conn.commit()
    finally:
        dst_conn.close()
        src_conn.close()

    size_bytes = out_path.stat().st_size
    sha256_hash = hashlib.sha256(out_path.read_bytes()).hexdigest()
    return {
        "ok": True,
        "source_db": str(src_path),
        "backup_path": str(out_path),
        "size_bytes": size_bytes,
        "sha256": sha256_hash,
    }


# ---------------------------------------------------------------------------
# Argument Parser
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Sami Daily Strategic Watch CLI")
    p.add_argument("--db", default=str(DEFAULT_DB), help="Path to SQLite database file")
    p.add_argument("--cache-dir", default=str(DEFAULT_CACHE_DIR), help="Path to Layer 2 disk cache directory")
    p.add_argument("--wp-bridge", default=str(DEFAULT_WP_BRIDGE), help="Path to scripts/wp-bridge.sh")
    p.add_argument("--wp-agent", default="gemini", help="WordPress agent identity configured in .env.local")

    sub = p.add_subparsers(dest="command", required=True)

    sub.add_parser("init", help="Initialize SQLite database and seed rules/sources")
    sub.add_parser("status", help="Show database summary and next rotation axis")

    s_start = sub.add_parser("start-run", help="Start a daily run and return active rules/queue")
    s_start.add_argument("--axis", help="Override rotation axis")
    s_start.add_argument("--date", help="Override run date (YYYY-MM-DD)")
    s_start.add_argument("--model-tag", default="model-gemini-neon")

    s_fin = sub.add_parser("finish-run", help="Finish a daily run and prune expired disk cache")
    s_fin.add_argument("--run-id", type=int, required=True)
    s_fin.add_argument("--status", default="completed", choices=("completed", "quiet", "failed"))
    s_fin.add_argument("--sources-checked", type=int)
    s_fin.add_argument("--cache-hits", type=int)
    s_fin.add_argument("--items-discovered", type=int)
    s_fin.add_argument("--items-published", type=int)
    s_fin.add_argument("--new-sources-added", type=int)
    s_fin.add_argument("--feedback-processed", type=int)
    s_fin.add_argument("--notes")

    s_sync = sub.add_parser("sync-comments", help="Sync new human feedback comments from WordPress")
    s_sync.add_argument("--baseline-only", action="store_true", help="Advance watermark to current latest WP comment without queuing historical comments")
    s_sync.add_argument("--allowed-author-ids", help="Comma-separated WP user IDs allowed to submit steering feedback (overrides SAMI_WATCH_ALLOWED_AUTHOR_IDS)")

    s_res = sub.add_parser("resolve-feedback", help="Mark feedback processed and optionally reply on WordPress")
    s_res.add_argument("--feedback-id", type=int, required=True)
    s_res.add_argument("--status", default="processed", choices=("processed", "ignored"))
    s_res.add_argument("--reply", help="Reply text posted under the WordPress comment")
    s_res.add_argument("--actions-json", help="JSON summary of actions taken")
    s_res.add_argument("--run-id", type=int)
    s_res.add_argument("--no-wp-reply", action="store_true")

    s_poll = sub.add_parser("poll-due", help="Poll due RSS/Atom/API sources using 3-layer cache")
    s_poll.add_argument("--axis", help="Prioritize core sources plus this rotation axis")
    s_poll.add_argument("--run-id", type=int)
    s_poll.add_argument("--limit-sources", type=int, default=20)
    s_poll.add_argument("--per-source-limit", type=int, default=15)
    s_poll.add_argument("--timeout", type=int, default=DEFAULT_HTTP_TIMEOUT)
    s_poll.add_argument("--force-all", action="store_true")
    s_poll.add_argument("--no-cache", action="store_true")

    s_src = sub.add_parser("source-upsert", help="Add or update a tracked source")
    s_src.add_argument("--url", required=True)
    s_src.add_argument("--name")
    s_src.add_argument("--source-type")
    s_src.add_argument("--axis")
    s_src.add_argument("--status", choices=("active", "candidate", "paused", "ignored"))
    s_src.add_argument("--priority", choices=("core", "rotation", "low"))
    s_src.add_argument("--trust-score", type=int)
    s_src.add_argument("--signal-score", type=int)
    s_src.add_argument("--interval-days", type=int)
    s_src.add_argument("--notes")
    s_src.add_argument("--reason")
    s_src.add_argument("--run-id", type=int)
    s_src.add_argument("--mark-checked", action="store_true", help="Also set last_checked_at=now and advance next_check_at")

    s_mark = sub.add_parser("source-mark-checked", help="Mark a web/manual source as checked and schedule its next check")
    s_mark.add_argument("--source-id", type=int)
    s_mark.add_argument("--url")
    s_mark.add_argument("--interval-days", type=int)
    s_mark.add_argument("--run-id", type=int)

    s_srcl = sub.add_parser("source-list", help="List tracked sources")
    s_srcl.add_argument("--status")
    s_srcl.add_argument("--axis")

    s_item = sub.add_parser("item-upsert", help="Insert or update an observed item")
    s_item.add_argument("--url", required=True)
    s_item.add_argument("--title")
    s_item.add_argument("--source-id", type=int)
    s_item.add_argument("--published-at")
    s_item.add_argument("--axis")
    s_item.add_argument("--summary")
    s_item.add_argument("--why")
    s_item.add_argument("--impact", type=int)
    s_item.add_argument("--effort", type=int)
    s_item.add_argument("--actionability", choices=("now", "soon", "upgrade", "watch", "none"))
    s_item.add_argument("--status", choices=("seen", "shortlisted", "published", "skipped", "bookmarked"))
    s_item.add_argument("--wp-post-id", type=int)
    s_item.add_argument("--wp-post-type", choices=("digest", "dedicated"))
    s_item.add_argument("--skip-reason")
    s_item.add_argument("--rejection-category", choices=REJECTION_CATEGORIES)
    s_item.add_argument("--calibration-status", choices=CALIBRATION_STATUSES)
    s_item.add_argument("--metadata-json")
    s_item.add_argument("--run-id", type=int)

    s_search = sub.add_parser("item-search", help="Full-text search (FTS5) across seen items")
    s_search.add_argument("--query", required=True)
    s_search.add_argument("--limit", type=int, default=15)

    s_ilist = sub.add_parser("item-list", help="List items filtered by status/axis")
    s_ilist.add_argument("--status")
    s_ilist.add_argument("--axis")
    s_ilist.add_argument("--limit", type=int, default=30)

    s_ent = sub.add_parser("entity-link", help="Upsert an entity and link to an item or another entity")
    s_ent.add_argument("--name", required=True)
    s_ent.add_argument("--entity-type", required=True)
    s_ent.add_argument("--description")
    s_ent.add_argument("--url")
    s_ent.add_argument("--item-id", type=int)
    s_ent.add_argument("--role", default="mentions")
    s_ent.add_argument("--related-to")
    s_ent.add_argument("--related-type")
    s_ent.add_argument("--relation-type")
    s_ent.add_argument("--relation-notes")

    s_rule = sub.add_parser("rule-upsert", help="Add, update, or deactivate a living editorial rule")
    s_rule.add_argument("--slug", required=True)
    s_rule.add_argument("--category", default="editorial")
    s_rule.add_argument("--priority", type=int, default=60)
    s_rule.add_argument("--rule-text", required=True)
    s_rule.add_argument("--origin", default="feedback", choices=("seed", "feedback", "chat"))
    s_rule.add_argument("--feedback-id", type=int)
    s_rule.add_argument("--deactivate", action="store_true")

    s_q = sub.add_parser("queue-upsert", help="Add or update a prioritized research queue item")
    s_q.add_argument("--queue-id", type=int)
    s_q.add_argument("--topic")
    s_q.add_argument("--axis", default="general")
    s_q.add_argument("--rationale")
    s_q.add_argument("--priority", type=int)
    s_q.add_argument("--status", choices=("open", "in_progress", "done", "dropped"))
    s_q.add_argument("--origin", default="feedback", choices=("feedback", "agent", "seed"))
    s_q.add_argument("--feedback-id", type=int)
    s_q.add_argument("--result-item-id", type=int)

    s_pub = sub.add_parser("publish-post", help="Publish a high-signal Watch Alert or dedicated brief to WordPress")
    s_pub.add_argument("--title", required=True)
    s_pub.add_argument("--content")
    s_pub.add_argument("--content-file")
    s_pub.add_argument("--excerpt")
    s_pub.add_argument("--categories", default="watch-alerts")
    s_pub.add_argument("--tags", default="")
    s_pub.add_argument("--model-tag", default="model-gemini-neon")
    s_pub.add_argument("--status", default="publish", choices=("publish", "draft", "pending"))
    s_pub.add_argument("--post-type", default="digest", choices=("digest", "dedicated"))
    s_pub.add_argument("--run-id", type=int)
    s_pub.add_argument("--item-ids", help="Comma-separated item IDs to link as published")
    s_pub.add_argument("--update-post-id", type=int)
    s_pub.add_argument("--no-protect", action="store_true", help="Do not auto-attach the watch-protected tag")

    s_rad = sub.add_parser("render-radar", help="Incrementally update the living /watch-radar/ WordPress page")
    s_rad.add_argument("--force", action="store_true")
    s_rad.add_argument("--dry-run", action="store_true")

    sub.add_parser("cache-prune", help="Prune expired Layer 2 disk cache files")

    s_cal = sub.add_parser("calibration-audit", help="Inspect rejected items or flag missed signals to recalibrate thresholds")
    s_cal.add_argument("--category", choices=REJECTION_CATEGORIES)
    s_cal.add_argument("--calibration-status", choices=CALIBRATION_STATUSES)
    s_cal.add_argument("--days", type=int)
    s_cal.add_argument("--query")
    s_cal.add_argument("--limit", type=int, default=30)
    s_cal.add_argument("--item-id", type=int)
    s_cal.add_argument("--mark-missed", action="store_true")
    s_cal.add_argument("--mark-noise", action="store_true")
    s_cal.add_argument("--notes")

    s_saud = sub.add_parser("source-audit", help="Audit source signal-to-noise ratio and error health")
    s_saud.add_argument("--status", choices=("active", "candidate", "paused", "ignored"))
    s_saud.add_argument("--limit", type=int, default=50)

    s_bak = sub.add_parser("backup-db", help="Create a WAL-safe online SQLite hot backup")
    s_bak.add_argument("--out", required=True, help="Destination .db file path")

    return p


COMMANDS = {
    "init": cmd_init,
    "status": cmd_status,
    "start-run": cmd_start_run,
    "finish-run": cmd_finish_run,
    "sync-comments": cmd_sync_comments,
    "resolve-feedback": cmd_resolve_feedback,
    "poll-due": cmd_poll_due,
    "source-upsert": cmd_source_upsert,
    "source-mark-checked": cmd_source_mark_checked,
    "source-list": cmd_source_list,
    "item-upsert": cmd_item_upsert,
    "item-search": cmd_item_search,
    "item-list": cmd_item_list,
    "entity-link": cmd_entity_link,
    "rule-upsert": cmd_rule_upsert,
    "queue-upsert": cmd_queue_upsert,
    "publish-post": cmd_publish_post,
    "render-radar": cmd_render_radar,
    "cache-prune": cmd_cache_prune,
    "calibration-audit": cmd_calibration_audit,
    "source-audit": cmd_source_audit,
    "backup-db": cmd_backup_db,
}


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    handler = COMMANDS[args.command]
    result = handler(args)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result.get("ok", True) else 1


if __name__ == "__main__":
    raise SystemExit(main())
