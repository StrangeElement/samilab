#!/usr/bin/env python3
"""
Deterministic, low-token NAS system health check for samilab.

Designed to be invoked at the start of the daily autonomous watch (or manually)
with near-zero token overhead:
  - Prints a single line 'HEALTH OK' (exit 0) when all checks pass.
  - Prints 'HEALTH ALERT (...)' plus only failing/warning lines (exit 1) when
    human attention is required.

Never reads secret files (.env.local, .env.deploy, config.local.php). Reads only
non-secret operational telemetry (data/backup-status.json, mount/disk stats, and
local SQLite integrity).

Usage:
  python3 scripts/health-check.py            # Compact LLM mode (HEALTH OK / HEALTH ALERT)
  python3 scripts/health-check.py --verbose  # Show every check and metric
  python3 scripts/health-check.py --json     # Structured JSON output
  python3 scripts/health-check.py --self-test
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import shutil
import sqlite3
import sys
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_BACKUP_STATUS = PROJECT_ROOT / "data" / "backup-status.json"
DEFAULT_EXTERNAL_MOUNT = Path("/srv/disks/backup")
DEFAULT_NAS_PATH = PROJECT_ROOT
DEFAULT_WATCH_DB = PROJECT_ROOT / "data" / "watch" / "sami_watch.db"


@dataclass
class CheckResult:
    name: str
    status: str  # "ok" | "warn" | "fail"
    detail: str


def parse_utc_iso(ts: str) -> dt.datetime:
    normalized = ts.strip()
    if normalized.endswith("Z"):
        normalized = normalized[:-1] + "+00:00"
    parsed = dt.datetime.fromisoformat(normalized)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=dt.timezone.utc)
    return parsed.astimezone(dt.timezone.utc)


def check_backup_status(status_path: Path, max_age_hours: float) -> CheckResult:
    if not status_path.is_file():
        return CheckResult(
            name="backup_321",
            status="fail",
            detail=(
                f"Status file missing ({status_path.name}); "
                "run scripts/backup-sami.sh as 'richard' or check cron."
            ),
        )

    try:
        data = json.loads(status_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return CheckResult(
            name="backup_321",
            status="fail",
            detail=f"Unreadable or invalid JSON in {status_path.name}: {exc}",
        )

    status = str(data.get("status", "")).lower()
    outcome = str(data.get("outcome", "unknown"))
    ts_raw = str(data.get("timestamp_utc", ""))
    message = str(data.get("message", "")).strip()

    if not ts_raw:
        return CheckResult(
            name="backup_321",
            status="fail",
            detail=f"Missing timestamp_utc in {status_path.name} (status={status}).",
        )

    try:
        last_run = parse_utc_iso(ts_raw)
    except Exception as exc:
        return CheckResult(
            name="backup_321",
            status="fail",
            detail=f"Invalid timestamp_utc '{ts_raw}' in {status_path.name}: {exc}",
        )

    now = dt.datetime.now(dt.timezone.utc)
    age_hours = max(0.0, (now - last_run).total_seconds() / 3600.0)

    if status != "ok":
        exit_code = data.get("exit_code", "?")
        suffix = f" — {message}" if message else ""
        return CheckResult(
            name="backup_321",
            status="fail",
            detail=(
                f"Last backup FAILED at {ts_raw} ({age_hours:.1f}h ago, "
                f"outcome={outcome}, exit_code={exit_code}){suffix}"
            ),
        )

    if age_hours > max_age_hours:
        return CheckResult(
            name="backup_321",
            status="fail",
            detail=(
                f"Backup is stale: last OK run was {age_hours:.1f}h ago "
                f"({ts_raw}, threshold={max_age_hours:.0f}h; check richard cron.log)."
            ),
        )

    return CheckResult(
        name="backup_321",
        status="ok",
        detail=f"OK ({outcome}, {age_hours:.1f}h ago at {ts_raw})",
    )


def check_disk_space(
    name: str,
    path: Path,
    *,
    require_mount: bool,
    warn_pct: float = 10.0,
    fail_pct: float = 5.0,
    warn_gb: float = 5.0,
    fail_gb: float = 2.0,
) -> CheckResult:
    if not path.exists():
        return CheckResult(
            name=name,
            status="fail",
            detail=f"Path does not exist: {path}",
        )

    if require_mount and not os.path.ismount(path):
        return CheckResult(
            name=name,
            status="fail",
            detail=f"Mountpoint is NOT mounted: {path}",
        )

    try:
        usage = shutil.disk_usage(path)
    except OSError as exc:
        return CheckResult(
            name=name,
            status="fail",
            detail=f"Cannot stat disk usage for {path}: {exc}",
        )

    free_gb = usage.free / (1024 ** 3)
    total_gb = usage.total / (1024 ** 3)
    free_pct = (usage.free * 100.0 / usage.total) if usage.total > 0 else 0.0
    summary = f"{free_gb:.1f} GiB free / {total_gb:.1f} GiB ({free_pct:.1f}%)"

    if free_pct < fail_pct or free_gb < fail_gb:
        return CheckResult(
            name=name,
            status="fail",
            detail=f"Critically low disk space on {path}: {summary}",
        )
    if free_pct < warn_pct or free_gb < warn_gb:
        return CheckResult(
            name=name,
            status="warn",
            detail=f"Low disk space on {path}: {summary}",
        )
    return CheckResult(name=name, status="ok", detail=f"{path}: {summary}")


def check_watch_db(db_path: Path) -> CheckResult:
    if not db_path.is_file():
        return CheckResult(
            name="watch_db",
            status="fail",
            detail=f"Strategic Watch SQLite DB missing: {db_path}",
        )

    if not (os.access(db_path, os.R_OK) and os.access(db_path, os.W_OK)):
        return CheckResult(
            name="watch_db",
            status="fail",
            detail=f"SQLite DB is not read/write accessible by current user: {db_path}",
        )

    for suffix in ("-wal", "-shm"):
        sidecar = Path(f"{db_path}{suffix}")
        if sidecar.exists() and not (os.access(sidecar, os.R_OK) and os.access(sidecar, os.W_OK)):
            return CheckResult(
                name="watch_db",
                status="fail",
                detail=f"Unwritable SQLite sidecar {sidecar.name} (cross-user permission conflict).",
            )

    try:
        conn = sqlite3.connect(str(db_path), timeout=10.0)
        try:
            rows = [r[0] for r in conn.execute("PRAGMA quick_check").fetchall()]
        finally:
            conn.close()
    except Exception as exc:
        return CheckResult(
            name="watch_db",
            status="fail",
            detail=f"SQLite PRAGMA quick_check failed for {db_path.name}: {exc}",
        )

    if rows != ["ok"]:
        return CheckResult(
            name="watch_db",
            status="fail",
            detail=f"SQLite corruption detected in {db_path.name}: {rows}",
        )

    size_kb = db_path.stat().st_size / 1024.0
    return CheckResult(
        name="watch_db",
        status="ok",
        detail=f"{db_path.name}: PRAGMA quick_check ok ({size_kb:.1f} KiB, rw)",
    )


def run_all_checks(args: argparse.Namespace) -> list[CheckResult]:
    checks: list[Callable[[], CheckResult]] = [
        lambda: check_backup_status(Path(args.backup_status), args.max_backup_age_hours),
        lambda: check_disk_space(
            "external_drive",
            Path(args.external_mount),
            require_mount=not args.skip_mount_check,
        ),
        lambda: check_disk_space(
            "nas_disk",
            Path(args.nas_path),
            require_mount=False,
        ),
        lambda: check_watch_db(Path(args.watch_db)),
    ]
    return [fn() for fn in checks]


def run_self_test() -> int:
    with tempfile.TemporaryDirectory(prefix="sami-health-test-") as tmp:
        root = Path(tmp)
        now_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        stale_iso = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=40)).strftime("%Y-%m-%dT%H:%M:%SZ")

        # 1. Missing backup status -> fail
        res = check_backup_status(root / "missing.json", 36.0)
        assert res.status == "fail", res

        # 2. Healthy recent backup status -> ok
        ok_status = root / "ok.json"
        ok_status.write_text(
            json.dumps({"timestamp_utc": now_iso, "status": "ok", "outcome": "backed_up"}),
            encoding="utf-8",
        )
        res = check_backup_status(ok_status, 36.0)
        assert res.status == "ok", res

        # 3. Failed backup status -> fail
        err_status = root / "err.json"
        err_status.write_text(
            json.dumps({"timestamp_utc": now_iso, "status": "error", "outcome": "failed", "exit_code": 1}),
            encoding="utf-8",
        )
        res = check_backup_status(err_status, 36.0)
        assert res.status == "fail", res

        # 4. Stale backup status (> 36h) -> fail
        stale_status = root / "stale.json"
        stale_status.write_text(
            json.dumps({"timestamp_utc": stale_iso, "status": "ok", "outcome": "skipped"}),
            encoding="utf-8",
        )
        res = check_backup_status(stale_status, 36.0)
        assert res.status == "fail", res

        # 5. Unmounted directory -> fail when require_mount=True
        res = check_disk_space("external_drive", root, require_mount=True)
        assert res.status == "fail", res

        # 6. Normal disk check -> ok
        res = check_disk_space("nas_disk", root, require_mount=False, warn_pct=0.0, fail_pct=0.0, warn_gb=0.0, fail_gb=0.0)
        assert res.status == "ok", res

        # 7. Healthy SQLite DB -> ok
        good_db = root / "good.db"
        conn = sqlite3.connect(str(good_db))
        conn.execute("CREATE TABLE t(id INT)")
        conn.commit()
        conn.close()
        res = check_watch_db(good_db)
        assert res.status == "ok", res

        # 8. Corrupt SQLite DB -> fail
        bad_db = root / "bad.db"
        bad_db.write_bytes(b"corrupted sqlite payload")
        res = check_watch_db(bad_db)
        assert res.status == "fail", res

    print("SELF-TEST OK: all 8 health-check assertions passed.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Deterministic, low-token NAS system health check for samilab."
    )
    parser.add_argument(
        "--backup-status",
        default=str(DEFAULT_BACKUP_STATUS),
        help="Path to non-secret backup status JSON (default: data/backup-status.json)",
    )
    parser.add_argument(
        "--max-backup-age-hours",
        type=float,
        default=36.0,
        help="Maximum allowed age in hours since last successful backup (default: 36)",
    )
    parser.add_argument(
        "--external-mount",
        default=str(DEFAULT_EXTERNAL_MOUNT),
        help="External backup drive mountpoint (default: /srv/disks/backup)",
    )
    parser.add_argument(
        "--skip-mount-check",
        action="store_true",
        help="Skip os.path.ismount() verification on --external-mount",
    )
    parser.add_argument(
        "--nas-path",
        default=str(DEFAULT_NAS_PATH),
        help="Primary NAS workspace path for free-space check",
    )
    parser.add_argument(
        "--watch-db",
        default=str(DEFAULT_WATCH_DB),
        help="Path to Strategic Watch SQLite database",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Print all checks including passing ones",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output structured JSON",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Run isolated self-test suite in /tmp and exit",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()

    results = run_all_checks(args)
    fails = [r for r in results if r.status == "fail"]
    warns = [r for r in results if r.status == "warn"]
    ok = not fails and not warns

    if args.json:
        payload = {
            "ok": ok,
            "fail_count": len(fails),
            "warn_count": len(warns),
            "checks": [asdict(r) for r in results],
        }
        print(json.dumps(payload, indent=2))
        return 0 if ok else 1

    if ok and not args.verbose:
        print("HEALTH OK")
        return 0

    if ok:
        print("HEALTH OK")
        for r in results:
            print(f"- [OK] {r.name}: {r.detail}")
        return 0

    print(f"HEALTH ALERT ({len(fails)} fail, {len(warns)} warn)")
    for r in results:
        if args.verbose or r.status != "ok":
            print(f"- [{r.status.upper()}] {r.name}: {r.detail}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
