#!/usr/bin/env bash
# ==============================================================================
# UNIFIED 3-2-1 ENCRYPTED BACKUP FOR SAMILAB (RESTIC 0.18+)
#
# Intended execution context:
#   Daily cron (03:15) under Linux user 'richard' (NOT 'sami-dev') so that
#   /srv/disks/backup (fuseblk owned by richard:richard), .env.deploy (chmod 600),
#   and restic encryption keys stay strictly isolated from the AI sandbox account.
#
# Strategy:
#   - Stages critical local state into an ephemeral chmod 700 directory:
#       1. watch/sami_watch.db        (PRAGMA quick_check + WAL-safe hot backup)
#       2. design/curation-state.json (if present)
#       3. configs/                   (.env.local, .env.deploy, config.local.php)
#       4. databases/                 (optional, BACKUP_INCLUDE_LOCAL_DBS=1)
#       5. wp-uploads/                (optional, BACKUP_INCLUDE_WP_UPLOADS=1)
#   - Computes a deterministic logical SHA-256 over staged files (using SQLite
#     conn.iterdump() for .db files to ignore binary page/header churn).
#   - Hash-gated: skips snapshot creation when unchanged and both repositories
#     are already synced (unless --force is passed).
#   - Dual 3-2-1 targets:
#       1. Local external drive (LOCAL_RESTIC_REPO)
#       2. Off-site WHC Pro via SFTP outside public_html (WHC_RESTIC_REPO)
#     The synced hash is recorded only after BOTH targets succeed; if WHC fails
#     temporarily, the next run retries the copy without duplicating local snapshots.
#   - Hygiene: prunes watch Layer-2 disk cache (non-fatal on cross-user perms)
#     and runs 'restic check --read-data-subset=5%' every Sunday (or via --check).
#
# Usage:
#   ./scripts/backup-sami.sh            # Hash-gated 3-2-1 backup (cron mode)
#   ./scripts/backup-sami.sh --force    # Force snapshot even if unchanged
#   ./scripts/backup-sami.sh --init     # Initialize local & WHC restic repos
#   ./scripts/backup-sami.sh --check    # Run 5% read-data integrity check on both
#   ./scripts/backup-sami.sh --dry-run  # End-to-end self-test in /tmp (safe for sami-dev)
#   ./scripts/backup-sami.sh --help     # Show usage and restore examples
# ==============================================================================
set -euo pipefail
umask 077

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
DEPLOY_ENV="${SAMI_DEPLOY_ENV:-$PROJECT_ROOT/.env.deploy}"
LOCAL_ENV="${SAMI_LOCAL_ENV:-$PROJECT_ROOT/.env.local}"
BACKUP_STATUS_FILE="${BACKUP_STATUS_FILE:-$PROJECT_ROOT/data/backup-status.json}"

MODE="backup"
FORCE_BACKUP=0
DRY_RUN=0
TRACK_STATUS=0
BACKUP_STATUS_WRITTEN=0
SUNDAY_CHECK_RAN=0
TMP_DIR=""
LOCK_FD=""

# ------------------------------------------------------------------------------
# Logging & Cleanup
# ------------------------------------------------------------------------------
log_info() {
    printf '[%s] [INFO] %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$*"
}

log_warn() {
    printf '[%s] [WARN] %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$*" >&2
}

log_err() {
    printf '[%s] [ERROR] %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$*" >&2
}

write_backup_status() {
    local status="$1"
    local outcome="$2"
    local sha_full="${3:-}"
    local exit_code="${4:-0}"
    local message="${5:-}"

    if [ -z "${BACKUP_STATUS_FILE:-}" ]; then
        return 0
    fi

    local status_dir
    status_dir="$(dirname "$BACKUP_STATUS_FILE")"
    if [ ! -d "$status_dir" ] || [ ! -w "$status_dir" ]; then
        log_warn "Cannot write backup status file to '$status_dir'; continuing."
        return 0
    fi

    local tmp_status
    tmp_status="$(mktemp "${status_dir}/.backup-status.XXXXXX")" || return 0
    if python3 - "$tmp_status" "$status" "$outcome" "$MODE" "$exit_code" "${sha_full:0:16}" "$SUNDAY_CHECK_RAN" "$message" <<'PY'
import datetime as dt
import json
import sys
from pathlib import Path

out_path, status, outcome, mode, exit_code, sha_prefix, sunday_ran, message = sys.argv[1:9]
payload = {
    "timestamp_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "status": status,
    "outcome": outcome,
    "mode": mode,
    "exit_code": int(exit_code),
    "sha256_prefix": sha_prefix,
    "sunday_check": sunday_ran == "1",
    "message": message,
}
Path(out_path).write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
PY
    then
        chmod 644 "$tmp_status" 2>/dev/null || true
        mv -f "$tmp_status" "$BACKUP_STATUS_FILE"
        BACKUP_STATUS_WRITTEN=1
    else
        rm -f "$tmp_status"
        log_warn "Failed to serialize backup status JSON; continuing."
    fi
}

cleanup() {
    local exit_rc=$?
    if [ "$exit_rc" -ne 0 ] && [ "$TRACK_STATUS" -eq 1 ] && [ "$BACKUP_STATUS_WRITTEN" -eq 0 ]; then
        write_backup_status "error" "failed" "${LAST_STAGE_HASH:-}" "$exit_rc" \
            "Backup or integrity check failed (exit_code=$exit_rc; inspect richard cron.log)" || true
    fi
    if [ -n "${TMP_DIR:-}" ] && [ -d "$TMP_DIR" ]; then
        rm -rf "$TMP_DIR"
    fi
}
trap cleanup EXIT

usage() {
    cat <<'EOF'
Usage: scripts/backup-sami.sh [OPTIONS]

Modes (mutually exclusive):
  (default)     Run hash-gated 3-2-1 backup (local + WHC Pro SFTP copy + prune)
  --init        Verify external drive + SSH, then initialize both restic repos
  --check       Run restic check (--read-data-subset=5%) on both repositories
  --dry-run     Full end-to-end test using two ephemeral restic repos in /tmp
                (executable as 'sami-dev' without /srv/disks/backup, SSH, or secrets)

Modifiers:
  --force       Bypass hash gate and force a new snapshot (default mode only)
  -h, --help    Show this help message

Restore examples (run as 'richard' after sourcing .env.deploy):
  set -a && source /var/www/samilab/.env.deploy && set +a
  restic -r "$LOCAL_RESTIC_REPO" snapshots
  restic -r "$LOCAL_RESTIC_REPO" restore latest --target /tmp/sami-restore
  # From off-site WHC Pro:
  restic -r "$WHC_RESTIC_REPO" -o "sftp.args=-p ${WHC_PORT} -o BatchMode=yes" \
      restore latest --target /tmp/sami-restore-whc
EOF
}

# ------------------------------------------------------------------------------
# Argument Parsing
# ------------------------------------------------------------------------------
while [ "$#" -gt 0 ]; do
    case "$1" in
        --init)
            if [ "$MODE" != "backup" ]; then
                log_err "Conflicting mode flags: --init cannot be combined with --$MODE."
                exit 2
            fi
            MODE="init"
            ;;
        --check)
            if [ "$MODE" != "backup" ]; then
                log_err "Conflicting mode flags: --check cannot be combined with --$MODE."
                exit 2
            fi
            MODE="check"
            ;;
        --dry-run)
            if [ "$MODE" != "backup" ]; then
                log_err "Conflicting mode flags: --dry-run cannot be combined with --$MODE."
                exit 2
            fi
            MODE="dry-run"
            DRY_RUN=1
            ;;
        --force)
            FORCE_BACKUP=1
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        *)
            log_err "Unknown option: $1 (use --help for usage)"
            exit 2
            ;;
    esac
    shift
done

if [ "$FORCE_BACKUP" -eq 1 ] && [ "$MODE" != "backup" ]; then
    log_err "--force is only valid in default backup mode."
    exit 2
fi

# ------------------------------------------------------------------------------
# Prerequisites & Configuration
# ------------------------------------------------------------------------------
require_cmd() {
    if ! command -v "$1" >/dev/null 2>&1; then
        log_err "Required command '$1' not found in PATH."
        exit 1
    fi
}

load_runtime_config() {
    require_cmd restic
    require_cmd python3

    if [ "$DRY_RUN" -eq 1 ]; then
        return 0
    fi

    if [ ! -f "$DEPLOY_ENV" ]; then
        log_err "Missing $DEPLOY_ENV. Copy .env.deploy.example to .env.deploy (chmod 600) first."
        exit 1
    fi
    if [ ! -r "$DEPLOY_ENV" ]; then
        log_err "Cannot read $DEPLOY_ENV as user '$(id -un)'. Run this script as the owner of .env.deploy (e.g. 'richard')."
        exit 1
    fi

    local env_perm
    env_perm="$(stat -c '%a' "$DEPLOY_ENV" 2>/dev/null || true)"
    if [ -n "$env_perm" ] && [ "${env_perm: -1}" != "0" ]; then
        log_warn "$DEPLOY_ENV has loose permissions ($env_perm); recommended: chmod 600 $DEPLOY_ENV"
    fi

    # shellcheck source=/dev/null
    source "$DEPLOY_ENV"

    LOCAL_RESTIC_REPO="${LOCAL_RESTIC_REPO:-/srv/disks/backup/samilab-restic}"
    LOCAL_BACKUP_MOUNT="${LOCAL_BACKUP_MOUNT:-/srv/disks/backup}"
    WHC_RESTIC_SUBDIR="${WHC_RESTIC_SUBDIR:-backups/samilab-restic}"
    if [ -z "${WHC_RESTIC_REPO:-}" ]; then
        if [ -z "${WHC_USER:-}" ] || [ -z "${WHC_HOST:-}" ]; then
            log_err "WHC_USER and WHC_HOST (or WHC_RESTIC_REPO) must be set in $DEPLOY_ENV."
            exit 1
        fi
        WHC_RESTIC_REPO="sftp:${WHC_USER}@${WHC_HOST}:${WHC_RESTIC_SUBDIR}"
    fi

    if [[ "$WHC_RESTIC_REPO" == sftp:* ]]; then
        if [ -z "${WHC_USER:-}" ] || [ -z "${WHC_HOST:-}" ] || [ -z "${WHC_PORT:-}" ]; then
            log_err "WHC_USER, WHC_HOST, and WHC_PORT must be set in $DEPLOY_ENV for SFTP repositories."
            exit 1
        fi
        if ! [[ "$WHC_PORT" =~ ^[0-9]+$ ]]; then
            log_err "WHC_PORT must be numeric."
            exit 1
        fi
    fi

    if [ -n "${RESTIC_PASSWORD_FILE:-}" ]; then
        if [ ! -r "$RESTIC_PASSWORD_FILE" ]; then
            log_err "RESTIC_PASSWORD_FILE '$RESTIC_PASSWORD_FILE' does not exist or is not readable."
            exit 1
        fi
        export RESTIC_PASSWORD_FILE
        export RESTIC_FROM_PASSWORD_FILE="${RESTIC_FROM_PASSWORD_FILE:-$RESTIC_PASSWORD_FILE}"
        unset RESTIC_PASSWORD RESTIC_FROM_PASSWORD || true
    elif [ -n "${RESTIC_PASSWORD:-}" ]; then
        export RESTIC_PASSWORD
        export RESTIC_FROM_PASSWORD="${RESTIC_FROM_PASSWORD:-$RESTIC_PASSWORD}"
        unset RESTIC_PASSWORD_FILE RESTIC_FROM_PASSWORD_FILE || true
    else
        log_err "Either RESTIC_PASSWORD or RESTIC_PASSWORD_FILE must be set in $DEPLOY_ENV."
        exit 1
    fi

    BACKUP_STATE_DIR="${BACKUP_STATE_DIR:-${HOME}/.local/state/samilab-backup}"
    RESTIC_CACHE_DIR="${RESTIC_CACHE_DIR:-${BACKUP_STATE_DIR}/restic-cache}"
    RESTIC_HOST_LABEL="${RESTIC_HOST_LABEL:-samilab-nas}"
    RESTIC_TAG="${RESTIC_TAG:-samilab}"

    BACKUP_INCLUDE_LOCAL_DBS="${BACKUP_INCLUDE_LOCAL_DBS:-0}"
    BACKUP_INCLUDE_WP_UPLOADS="${BACKUP_INCLUDE_WP_UPLOADS:-0}"
    WP_UPLOADS_DIR="${WP_UPLOADS_DIR:-/var/www/wordpress/wp-content/uploads}"

    KEEP_DAILY="${KEEP_DAILY:-7}"
    KEEP_WEEKLY="${KEEP_WEEKLY:-4}"
    KEEP_MONTHLY="${KEEP_MONTHLY:-12}"
    RESTIC_CHECK_SUBSET="${RESTIC_CHECK_SUBSET:-5%}"

    mkdir -p "$BACKUP_STATE_DIR" "$RESTIC_CACHE_DIR"
    chmod 700 "$BACKUP_STATE_DIR" "$RESTIC_CACHE_DIR"
}

acquire_lock() {
    if [ "$DRY_RUN" -eq 1 ]; then
        return 0
    fi
    if ! command -v flock >/dev/null 2>&1; then
        return 0
    fi
    local lock_file="$BACKUP_STATE_DIR/backup-sami.lock"
    exec {LOCK_FD}>"$lock_file"
    if ! flock -n "$LOCK_FD"; then
        log_err "Another backup-sami.sh instance is already running (lock: $lock_file)."
        exit 1
    fi
}

# ------------------------------------------------------------------------------
# Restic & Storage Helpers
# ------------------------------------------------------------------------------
check_local_mount() {
    if [ "$DRY_RUN" -eq 1 ]; then
        return 0
    fi
    if [[ "$LOCAL_RESTIC_REPO" == "$LOCAL_BACKUP_MOUNT" || "$LOCAL_RESTIC_REPO" == "$LOCAL_BACKUP_MOUNT/"* ]]; then
        if command -v mountpoint >/dev/null 2>&1; then
            if ! mountpoint -q "$LOCAL_BACKUP_MOUNT"; then
                log_err "External backup mount '$LOCAL_BACKUP_MOUNT' is NOT mounted. Refusing to write to root filesystem."
                exit 1
            fi
        elif [ ! -d "$LOCAL_BACKUP_MOUNT" ]; then
            log_err "External backup directory '$LOCAL_BACKUP_MOUNT' does not exist."
            exit 1
        fi
        if [ ! -w "$LOCAL_BACKUP_MOUNT" ]; then
            log_err "External backup mount '$LOCAL_BACKUP_MOUNT' is not writable by '$(id -un)' (run as 'richard')."
            exit 1
        fi
    fi
}

restic_local() {
    local common_args=(-r "$LOCAL_RESTIC_REPO" --retry-lock 5m)
    if [ -n "${RESTIC_CACHE_DIR:-}" ]; then
        common_args+=(--cache-dir "$RESTIC_CACHE_DIR")
    fi
    restic "${common_args[@]}" "$@" </dev/null
}

restic_remote() {
    local common_args=(-r "$WHC_RESTIC_REPO" --retry-lock 5m)
    if [ -n "${RESTIC_CACHE_DIR:-}" ]; then
        common_args+=(--cache-dir "$RESTIC_CACHE_DIR")
    fi
    if [[ "$WHC_RESTIC_REPO" == sftp:* ]]; then
        common_args+=(-o "sftp.args=-p ${WHC_PORT} -o BatchMode=yes -o ConnectTimeout=20")
    fi
    restic "${common_args[@]}" "$@" </dev/null
}

extract_sftp_remote_path() {
    local repo="$1"
    if [[ "$repo" != sftp:* ]]; then
        echo ""
        return 0
    fi
    local without_prefix="${repo#sftp:}"
    if [[ "$without_prefix" != *:* ]]; then
        log_err "Invalid SFTP restic repo syntax (expected sftp:user@host:path): $repo"
        return 1
    fi
    local remote_path="${without_prefix#*:}"
    if [ -z "$remote_path" ] || [[ "$remote_path" == *".."* ]] || ! [[ "$remote_path" =~ ^[A-Za-z0-9._/-]+$ ]]; then
        log_err "Unsafe or invalid remote SFTP path: '$remote_path'"
        return 1
    fi
    printf '%s\n' "$remote_path"
}

init_repositories() {
    check_local_mount

    if [ "$DRY_RUN" -eq 0 ] && [[ "$WHC_RESTIC_REPO" == sftp:* ]]; then
        require_cmd ssh
        log_info "Verifying SSH connectivity to WHC Pro ($WHC_USER@$WHC_HOST:$WHC_PORT)..."
        if ! ssh -p "$WHC_PORT" -o BatchMode=yes -o ConnectTimeout=20 "$WHC_USER@$WHC_HOST" "true" </dev/null; then
            log_err "SSH check to WHC Pro failed. Verify SSH key authentication for user '$(id -un)'."
            exit 1
        fi
    fi

    # 1. Local repository
    local rc=0
    restic_local cat config >/dev/null 2>&1 || rc=$?
    if [ "$rc" -eq 0 ]; then
        log_info "Local repository already initialized: $LOCAL_RESTIC_REPO"
    elif [ "$rc" -eq 10 ]; then
        log_info "Initializing local restic repository: $LOCAL_RESTIC_REPO"
        mkdir -p "$LOCAL_RESTIC_REPO"
        chmod 700 "$LOCAL_RESTIC_REPO" 2>/dev/null || true
        restic_local init
    else
        log_err "Failed to inspect local repository '$LOCAL_RESTIC_REPO' (restic exit code: $rc; 12 = wrong password)."
        exit 1
    fi

    # 2. Remote repository (initialized with --copy-chunker-params for fast deduplicated copies)
    if [[ "$WHC_RESTIC_REPO" == sftp:* ]]; then
        local remote_path
        remote_path="$(extract_sftp_remote_path "$WHC_RESTIC_REPO")"
        log_info "Ensuring remote WHC directory exists with mode 700: $remote_path"
        if [[ "$remote_path" == /* ]]; then
            ssh -p "$WHC_PORT" -o BatchMode=yes -o ConnectTimeout=20 "$WHC_USER@$WHC_HOST" \
                "mkdir -p -- '$remote_path' && chmod 700 -- '$remote_path'" </dev/null
        else
            ssh -p "$WHC_PORT" -o BatchMode=yes -o ConnectTimeout=20 "$WHC_USER@$WHC_HOST" \
                "mkdir -p -- \"\$HOME/$remote_path\" && chmod 700 -- \"\$HOME/$remote_path\"" </dev/null
        fi
    else
        mkdir -p "$WHC_RESTIC_REPO"
        chmod 700 "$WHC_RESTIC_REPO" 2>/dev/null || true
    fi

    rc=0
    restic_remote cat config >/dev/null 2>&1 || rc=$?
    if [ "$rc" -eq 0 ]; then
        log_info "Remote repository already initialized: $WHC_RESTIC_REPO"
    elif [ "$rc" -eq 10 ]; then
        log_info "Initializing remote restic repository with copied chunker parameters: $WHC_RESTIC_REPO"
        restic_remote init --copy-chunker-params --from-repo "$LOCAL_RESTIC_REPO"
    else
        log_err "Failed to inspect remote repository '$WHC_RESTIC_REPO' (restic exit code: $rc; 12 = wrong password)."
        exit 1
    fi

    log_info "INIT OK: local and remote restic repositories are ready."
}

# ------------------------------------------------------------------------------
# SQLite Integrity Check, Archival Finalization & Deterministic Logical Hashing
# ------------------------------------------------------------------------------
check_sqlite_integrity() {
    local db_path="$1"
    (
        umask 002
        python3 - "$db_path" <<'PY'
import os, sqlite3, sys
from pathlib import Path

db_path = Path(sys.argv[1])
if not db_path.is_file():
    print(f"SQLite file not found: {db_path}", file=sys.stderr)
    sys.exit(1)

wal_path = Path(f"{db_path}-wal")
try:
    if os.access(db_path, os.W_OK):
        # Writable DB: normal open ensures SQLite cleanly checkpoints/removes WAL/SHM on close.
        conn = sqlite3.connect(str(db_path), timeout=15.0)
    elif not wal_path.exists():
        # Read-only DB without active WAL: immutable read avoids creating orphan -shm/-wal files.
        conn = sqlite3.connect(f"file:{db_path.resolve()}?mode=ro&immutable=1", uri=True, timeout=15.0)
    else:
        conn = sqlite3.connect(f"file:{db_path.resolve()}?mode=ro", uri=True, timeout=15.0)
    try:
        rows = [row[0] for row in conn.execute("PRAGMA quick_check").fetchall()]
    finally:
        conn.close()
except Exception as exc:
    print(f"PRAGMA quick_check failed for {db_path}: {exc}", file=sys.stderr)
    sys.exit(1)

if rows != ["ok"]:
    print(f"PRAGMA quick_check returned corruption for {db_path}: {rows}", file=sys.stderr)
    sys.exit(1)
PY
    )
}

finalize_staged_sqlite() {
    local db_path="$1"
    python3 - "$db_path" <<'PY'
import sqlite3, sys
from pathlib import Path

db_path = Path(sys.argv[1])
conn = sqlite3.connect(str(db_path), timeout=15.0)
try:
    # Convert staged snapshot to self-contained DELETE journal mode (no -wal/-shm sidecars in archive)
    conn.execute("PRAGMA journal_mode=DELETE")
    rows = [row[0] for row in conn.execute("PRAGMA quick_check").fetchall()]
    conn.commit()
finally:
    conn.close()

if rows != ["ok"]:
    print(f"Staged SQLite PRAGMA quick_check failed for {db_path}: {rows}", file=sys.stderr)
    sys.exit(1)

for suffix in ("-wal", "-shm"):
    sidecar = Path(f"{db_path}{suffix}")
    if sidecar.exists():
        sidecar.unlink()
PY
}

compute_stage_hash() {
    local stage_dir="$1"
    python3 - "$stage_dir" <<'PY'
import hashlib, os, sqlite3, sys
from pathlib import Path

stage_root = Path(sys.argv[1]).resolve()
if not stage_root.is_dir():
    print(f"Stage directory not found: {stage_root}", file=sys.stderr)
    sys.exit(1)

entries = []
for root, dirs, files in os.walk(stage_root, followlinks=False):
    dirs.sort()
    files.sort()
    for name in files:
        full = Path(root) / name
        rel = full.relative_to(stage_root).as_posix()
        entries.append((rel, full))

entries.sort(key=lambda item: item[0])
if not entries:
    print("Stage directory is empty; refusing to compute hash.", file=sys.stderr)
    sys.exit(1)

master = hashlib.sha256()
SQLITE_MAGIC = b"SQLite format 3\x00"

for rel, full in entries:
    if full.is_symlink():
        target = os.readlink(full)
        master.update(f"SYMLINK:{rel}\0{target}\0END\n".encode("utf-8"))
        continue

    with full.open("rb") as fh:
        header = fh.read(16)

    is_sqlite = rel.endswith((".db", ".sqlite", ".sqlite3")) and header == SQLITE_MAGIC
    if is_sqlite:
        master.update(f"SQLITE:{rel}\0".encode("utf-8"))
        conn = sqlite3.connect(f"file:{full}?mode=ro", uri=True, timeout=15.0)
        try:
            for line in conn.iterdump():
                master.update(line.encode("utf-8"))
                master.update(b"\n")
        finally:
            conn.close()
        master.update(b"\0END\n")
    else:
        master.update(f"FILE:{rel}\0".encode("utf-8"))
        with full.open("rb") as fh:
            while True:
                chunk = fh.read(65536)
                if not chunk:
                    break
                master.update(chunk)
        master.update(b"\0END\n")

print(master.hexdigest())
PY
}

# ------------------------------------------------------------------------------
# Payload Staging
# ------------------------------------------------------------------------------
stage_optional_local_dbs() {
    local stage_dir="$1"
    if [ "${BACKUP_INCLUDE_LOCAL_DBS:-0}" != "1" ]; then
        return 0
    fi

    # 1. MariaDB dumps (--single-transaction --skip-dump-date for deterministic hashing)
    local dump_bin
    dump_bin="$(command -v mariadb-dump || command -v mysqldump || true)"
    if [ -n "$dump_bin" ]; then
        local db_host="${WP_DB_HOST:-127.0.0.1}"
        local db_user="${WP_DB_USER:-}"
        local db_pass="${WP_DB_PASS:-}"
        local db_list="${BACKUP_MARIADB_DBS:-}"

        if [ "$DRY_RUN" -eq 0 ] && [ -r "$LOCAL_ENV" ]; then
            # Read optional WP_DB_* values in a subshell without polluting global vars
            local env_meta
            env_meta="$(bash -c '
                # shellcheck source=/dev/null
                source "$1" >/dev/null 2>&1 || true
                printf "%s\t%s\t%s\t%s\n" "${WP_DB_HOST:-}" "${WP_DB_NAME:-}" "${WP_DB_USER:-}" "${WP_DB_PASS:-}"
            ' _ "$LOCAL_ENV" 2>/dev/null || true)"
            if [ -n "$env_meta" ]; then
                local e_host e_name e_user e_pass
                IFS=$'\t' read -r e_host e_name e_user e_pass <<< "$env_meta"
                [ -n "$e_host" ] && db_host="$e_host"
                [ -z "$db_list" ] && [ -n "$e_name" ] && db_list="$e_name"
                [ -z "$db_user" ] && [ -n "$e_user" ] && db_user="$e_user"
                [ -z "$db_pass" ] && [ -n "$e_pass" ] && db_pass="$e_pass"
            fi
        fi

        local wp_config="${WP_CONFIG_PATH:-/var/www/wordpress/wp-config.php}"
        if [ "$DRY_RUN" -eq 0 ] && [ -z "$db_user" ] && [ -r "$wp_config" ] && command -v php >/dev/null 2>&1; then
            local wp_meta
            wp_meta="$(php -r '
                $c = file_get_contents($argv[1]);
                $get = function($k) use ($c) {
                    return preg_match("/define\(\s*[\x27\"]" . preg_quote($k, "/") . "[\x27\"]\s*,\s*[\x27\"]([^\x27\"]*)[\x27\"]\s*\)/", $c, $m) ? $m[1] : "";
                };
                echo implode("\t", [$get("DB_HOST"), $get("DB_NAME"), $get("DB_USER"), $get("DB_PASSWORD")]);
            ' "$wp_config" 2>/dev/null || true)"
            if [ -n "$wp_meta" ]; then
                local w_host w_name w_user w_pass
                IFS=$'\t' read -r w_host w_name w_user w_pass <<< "$wp_meta"
                [ -n "$w_host" ] && db_host="$w_host"
                [ -z "$db_list" ] && [ -n "$w_name" ] && db_list="$w_name"
                [ -z "$db_user" ] && [ -n "$w_user" ] && db_user="$w_user"
                [ -z "$db_pass" ] && [ -n "$w_pass" ] && db_pass="$w_pass"
            fi
        fi

        db_list="${db_list:-wordpress}"
        mkdir -p "$stage_dir/databases/mariadb"
        local db_name
        for db_name in $db_list; do
            local out_sql="$stage_dir/databases/mariadb/${db_name}.sql"
            local dump_args=(--single-transaction --quick --no-tablespaces --skip-dump-date)
            [ -n "$db_host" ] && dump_args+=(-h "$db_host")
            [ -n "$db_user" ] && dump_args+=(-u "$db_user")
            local dump_rc=0
            if [ -n "$db_pass" ]; then
                MYSQL_PWD="$db_pass" "$dump_bin" "${dump_args[@]}" "$db_name" > "$out_sql" || dump_rc=$?
            else
                "$dump_bin" "${dump_args[@]}" "$db_name" > "$out_sql" || dump_rc=$?
            fi
            if [ "$dump_rc" -eq 0 ] && [ -s "$out_sql" ]; then
                chmod 600 "$out_sql"
                log_info "Staged MariaDB dump: databases/mariadb/${db_name}.sql"
            else
                rm -f "$out_sql"
                log_err "Failed to dump MariaDB database '$db_name' (exit code: $dump_rc)."
                return 1
            fi
        done
    else
        log_warn "BACKUP_INCLUDE_LOCAL_DBS=1 but neither mariadb-dump nor mysqldump is installed."
    fi

    # 2. Future PostgreSQL dumps (when BACKUP_PG_DBS is configured)
    if [ -n "${BACKUP_PG_DBS:-}" ]; then
        if command -v pg_dump >/dev/null 2>&1; then
            mkdir -p "$stage_dir/databases/postgres"
            local pg_db
            for pg_db in $BACKUP_PG_DBS; do
                local out_pg="$stage_dir/databases/postgres/${pg_db}.sql"
                if pg_dump --format=plain --no-owner --no-privileges "$pg_db" > "$out_pg"; then
                    chmod 600 "$out_pg"
                    log_info "Staged PostgreSQL dump: databases/postgres/${pg_db}.sql"
                else
                    rm -f "$out_pg"
                    log_err "Failed to dump PostgreSQL database '$pg_db'."
                    return 1
                fi
            done
        else
            log_warn "BACKUP_PG_DBS is set, but pg_dump is not installed."
        fi
    fi
}

stage_optional_wp_uploads() {
    local stage_dir="$1"
    if [ "${BACKUP_INCLUDE_WP_UPLOADS:-0}" != "1" ]; then
        return 0
    fi
    local uploads_dir="${WP_UPLOADS_DIR:-/var/www/wordpress/wp-content/uploads}"
    if [ ! -d "$uploads_dir" ] || [ ! -r "$uploads_dir" ]; then
        log_warn "WP_UPLOADS_DIR '$uploads_dir' is missing or unreadable; skipping uploads."
        return 0
    fi
    mkdir -p "$stage_dir/wp-uploads"
    if command -v rsync >/dev/null 2>&1; then
        rsync -a -- "$uploads_dir/" "$stage_dir/wp-uploads/"
    else
        cp -a "$uploads_dir/." "$stage_dir/wp-uploads/"
    fi
    log_info "Staged WordPress uploads from $uploads_dir"
}

stage_payload() {
    local stage_dir="$1"
    rm -rf "$stage_dir"
    mkdir -p "$stage_dir"
    chmod 700 "$stage_dir"

    # 1. Strategic Watch SQLite DB (integrity check first, then WAL-safe hot backup)
    local watch_db="$PROJECT_ROOT/data/watch/sami_watch.db"
    if [ -f "$watch_db" ]; then
        log_info "Running SQLite PRAGMA quick_check on $watch_db..."
        check_sqlite_integrity "$watch_db"
        mkdir -p "$stage_dir/watch"
        (
            umask 002
            python3 "$PROJECT_ROOT/tools/watch/watch_cli.py" \
                --db "$watch_db" \
                backup-db --out "$stage_dir/watch/sami_watch.db" >/dev/null
        )
        finalize_staged_sqlite "$stage_dir/watch/sami_watch.db"
        chmod 600 "$stage_dir/watch/sami_watch.db"
    else
        log_warn "Watch database '$watch_db' not found; skipping."
    fi

    # 2. Design curation state
    local curation_file="$PROJECT_ROOT/design/data/curation-state.json"
    if [ -f "$curation_file" ]; then
        if [ -r "$curation_file" ]; then
            mkdir -p "$stage_dir/design"
            cp -p "$curation_file" "$stage_dir/design/curation-state.json"
        else
            log_warn "Curation file '$curation_file' exists but is not readable by '$(id -un)'; skipping."
        fi
    fi

    # 3. Local configuration files (real secrets in normal mode; synthetic fixture in --dry-run)
    mkdir -p "$stage_dir/configs"
    if [ "$DRY_RUN" -eq 1 ]; then
        cat > "$stage_dir/configs/dry-run-placeholder.conf" <<'EOF'
# Synthetic non-secret fixture used exclusively by scripts/backup-sami.sh --dry-run
SAMI_DRY_RUN=1
EOF
        chmod 600 "$stage_dir/configs/dry-run-placeholder.conf"
    else
        local rel src dest
        local config_files=(
            ".env.local"
            ".env.deploy"
            "library/config.local.php"
            "wp-plugins/sami-governance/config.local.php"
        )
        for rel in "${config_files[@]}"; do
            src="$PROJECT_ROOT/$rel"
            if [ -f "$src" ]; then
                if [ -r "$src" ]; then
                    dest="$stage_dir/configs/$rel"
                    mkdir -p "$(dirname "$dest")"
                    cp "$src" "$dest"
                    chmod 600 "$dest"
                else
                    log_warn "Config file '$rel' exists but is not readable by '$(id -un)'; skipping (check ACL/group perms)."
                fi
            fi
        done
    fi

    # Remove empty configs dir if nothing was copied into it
    rmdir "$stage_dir/configs" 2>/dev/null || true

    # 4 & 5. Optional local databases and WordPress uploads (disabled by default)
    stage_optional_local_dbs "$stage_dir"
    stage_optional_wp_uploads "$stage_dir"

    if [ -z "$(find "$stage_dir" \( -type f -o -type l \) -print -quit)" ]; then
        log_err "No files were staged for backup; aborting."
        exit 1
    fi
}

# ------------------------------------------------------------------------------
# Hygiene & Integrity Verification
# ------------------------------------------------------------------------------
run_cache_prune() {
    if [ "$DRY_RUN" -eq 1 ]; then
        return 0
    fi
    if [ -f "$PROJECT_ROOT/tools/watch/watch_cli.py" ]; then
        if python3 "$PROJECT_ROOT/tools/watch/watch_cli.py" cache-prune >/dev/null 2>&1; then
            log_info "Pruned expired Strategic Watch Layer-2 disk cache."
        else
            log_warn "watch_cli.py cache-prune did not succeed (expected if .cache is owned by another user); continuing."
        fi
    fi
}

run_integrity_checks() {
    local subset="${RESTIC_CHECK_SUBSET:-5%}"
    check_local_mount

    log_info "Running restic integrity check (--read-data-subset=$subset) on local repo..."
    restic_local check --read-data-subset="$subset"

    log_info "Running restic integrity check (--read-data-subset=$subset) on remote repo..."
    restic_remote check --read-data-subset="$subset"

    log_info "CHECK OK: local and remote repositories passed integrity verification ($subset)."
}

write_state_atomic() {
    local target_file="$1"
    local content="$2"
    local tmp_state
    tmp_state="$(mktemp "${BACKUP_STATE_DIR}/.state.XXXXXX")"
    chmod 600 "$tmp_state"
    printf '%s\n' "$content" > "$tmp_state"
    mv -f "$tmp_state" "$target_file"
}

# ------------------------------------------------------------------------------
# Core Backup Cycle (Hash-Gated 3-2-1)
# ------------------------------------------------------------------------------
LAST_RUN_OUTCOME=""
LAST_STAGE_HASH=""

run_backup_cycle() {
    local stage_dir="$1"
    check_local_mount

    stage_payload "$stage_dir"

    local current_hash
    current_hash="$(compute_stage_hash "$stage_dir")"
    LAST_STAGE_HASH="$current_hash"

    local synced_hash_file="$BACKUP_STATE_DIR/last_backup.sha256"
    local local_hash_file="$BACKUP_STATE_DIR/last_local.sha256"
    local last_synced_hash=""
    local last_local_hash=""

    [ -r "$synced_hash_file" ] && last_synced_hash="$(tr -d '[:space:]' < "$synced_hash_file")"
    [ -r "$local_hash_file" ] && last_local_hash="$(tr -d '[:space:]' < "$local_hash_file")"

    if [ "$FORCE_BACKUP" -eq 0 ] && [ -n "$last_synced_hash" ] && [ "$current_hash" = "$last_synced_hash" ]; then
        LAST_RUN_OUTCOME="skipped"
        log_info "NO CHANGES — skipped (sha256=${current_hash:0:16}...)"
        return 0
    fi

    # Step 1: Local restic snapshot + prune (skip duplicate local snapshot if only WHC failed previously)
    if [ "$FORCE_BACKUP" -eq 1 ] || [ "$current_hash" != "$last_local_hash" ]; then
        log_info "Changes detected (sha256=${current_hash:0:16}...); creating local restic snapshot..."
        (
            cd "$stage_dir"
            restic_local backup \
                --host "$RESTIC_HOST_LABEL" \
                --tag "$RESTIC_TAG" \
                --group-by host,tags \
                .
        )
        log_info "Applying local retention policy (${KEEP_DAILY}d/${KEEP_WEEKLY}w/${KEEP_MONTHLY}m)..."
        restic_local forget --prune \
            --host "$RESTIC_HOST_LABEL" \
            --tag "$RESTIC_TAG" \
            --group-by host,tags \
            --keep-daily "$KEEP_DAILY" \
            --keep-weekly "$KEEP_WEEKLY" \
            --keep-monthly "$KEEP_MONTHLY"
        write_state_atomic "$local_hash_file" "$current_hash"
    else
        log_info "Local repository already holds sha256=${current_hash:0:16}...; retrying remote copy."
    fi

    # Step 2: Copy deduplicated snapshot to WHC Pro + prune remote
    log_info "Copying snapshots to remote repository ($WHC_RESTIC_REPO)..."
    restic_remote copy \
        --from-repo "$LOCAL_RESTIC_REPO" \
        --host "$RESTIC_HOST_LABEL" \
        --tag "$RESTIC_TAG"

    log_info "Applying remote retention policy (${KEEP_DAILY}d/${KEEP_WEEKLY}w/${KEEP_MONTHLY}m)..."
    restic_remote forget --prune \
        --host "$RESTIC_HOST_LABEL" \
        --tag "$RESTIC_TAG" \
        --group-by host,tags \
        --keep-daily "$KEEP_DAILY" \
        --keep-weekly "$KEEP_WEEKLY" \
        --keep-monthly "$KEEP_MONTHLY"

    # Step 3: Commit synced hash ONLY once both local and remote targets succeeded
    write_state_atomic "$synced_hash_file" "$current_hash"
    LAST_RUN_OUTCOME="backed_up"
    log_info "BACKUP OK: dual 3-2-1 snapshot synced (sha256=${current_hash:0:16}..., retention=${KEEP_DAILY}d/${KEEP_WEEKLY}w/${KEEP_MONTHLY}m)."
}

# ------------------------------------------------------------------------------
# End-to-End Dry-Run Self-Test (Safe for sami-dev, Zero External I/O or Secrets)
# ------------------------------------------------------------------------------
count_snapshots() {
    local target="$1"
    local json_out
    if [ "$target" = "local" ]; then
        json_out="$(restic_local snapshots --json)"
    else
        json_out="$(restic_remote snapshots --json)"
    fi
    python3 -c 'import json, sys; data = json.loads(sys.stdin.read() or "[]") or []; print(len(data))' <<< "$json_out"
}

run_dry_run() {
    require_cmd restic
    require_cmd python3

    TMP_DIR="$(mktemp -d /tmp/sami-backup-dryrun.XXXXXX)"
    chmod 700 "$TMP_DIR"

    LOCAL_RESTIC_REPO="$TMP_DIR/repo-local"
    WHC_RESTIC_REPO="$TMP_DIR/repo-remote"
    BACKUP_STATE_DIR="$TMP_DIR/state"
    BACKUP_STATUS_FILE="$TMP_DIR/backup-status.json"
    RESTIC_CACHE_DIR="$TMP_DIR/restic-cache"
    RESTIC_HOST_LABEL="samilab-nas-dryrun"
    RESTIC_TAG="samilab"
    BACKUP_INCLUDE_LOCAL_DBS="0"
    BACKUP_INCLUDE_WP_UPLOADS="0"
    KEEP_DAILY="7"
    KEEP_WEEKLY="4"
    KEEP_MONTHLY="12"
    RESTIC_CHECK_SUBSET="5%"

    mkdir -p "$BACKUP_STATE_DIR" "$RESTIC_CACHE_DIR"
    chmod 700 "$BACKUP_STATE_DIR" "$RESTIC_CACHE_DIR"

    export RESTIC_PASSWORD="dry-run-ephemeral-password-$$-$(date +%s)"
    export RESTIC_FROM_PASSWORD="$RESTIC_PASSWORD"
    unset RESTIC_PASSWORD_FILE RESTIC_FROM_PASSWORD_FILE || true

    log_info "=== DRY-RUN 1/6: Corrupt SQLite rejection guard ==="
    local corrupt_db="$TMP_DIR/corrupt.db"
    printf 'not a valid sqlite database payload' > "$corrupt_db"
    if check_sqlite_integrity "$corrupt_db" 2>/dev/null; then
        log_err "DRY-RUN FAIL: corrupt SQLite guard unexpectedly accepted a corrupted file!"
        exit 1
    fi
    log_info "Corrupt SQLite file rejected as expected."

    log_info "=== DRY-RUN 2/6: Logical --init (local + remote with --copy-chunker-params) ==="
    init_repositories
    # Verify idempotency on second init call
    init_repositories

    log_info "=== DRY-RUN 3/6: Pass 1 (PRAGMA quick_check, hot WAL backup, backup + copy) ==="
    local stage_1="$TMP_DIR/stage-pass-1"
    run_backup_cycle "$stage_1"
    if [ "$LAST_RUN_OUTCOME" != "backed_up" ]; then
        log_err "DRY-RUN FAIL: expected Pass 1 outcome 'backed_up', got '$LAST_RUN_OUTCOME'."
        exit 1
    fi
    local pass1_hash="$LAST_STAGE_HASH"
    local local_cnt remote_cnt
    local_cnt="$(count_snapshots local)"
    remote_cnt="$(count_snapshots remote)"
    if [ "$local_cnt" -ne 1 ] || [ "$remote_cnt" -ne 1 ]; then
        log_err "DRY-RUN FAIL: expected 1 snapshot in both repos after Pass 1 (local=$local_cnt, remote=$remote_cnt)."
        exit 1
    fi

    log_info "=== DRY-RUN 4/6: Pass 2 (hash-gated NO CHANGES detection) ==="
    local stage_2="$TMP_DIR/stage-pass-2"
    run_backup_cycle "$stage_2"
    if [ "$LAST_RUN_OUTCOME" != "skipped" ]; then
        log_err "DRY-RUN FAIL: expected Pass 2 outcome 'skipped', got '$LAST_RUN_OUTCOME'."
        exit 1
    fi
    local_cnt="$(count_snapshots local)"
    remote_cnt="$(count_snapshots remote)"
    if [ "$local_cnt" -ne 1 ] || [ "$remote_cnt" -ne 1 ]; then
        log_err "DRY-RUN FAIL: Pass 2 created unexpected snapshots (local=$local_cnt, remote=$remote_cnt)."
        exit 1
    fi

    log_info "=== DRY-RUN 5/6: Restore from remote copy & full verification ==="
    local restore_dir="$TMP_DIR/restored"
    mkdir -p "$restore_dir"
    restic_remote restore latest --target "$restore_dir"
    if [ -f "$restore_dir/watch/sami_watch.db" ]; then
        check_sqlite_integrity "$restore_dir/watch/sami_watch.db"
    fi
    local restored_hash
    restored_hash="$(compute_stage_hash "$restore_dir")"
    if [ "$restored_hash" != "$pass1_hash" ]; then
        log_err "DRY-RUN FAIL: restored logical SHA-256 ($restored_hash) != staged SHA-256 ($pass1_hash)."
        exit 1
    fi
    if [ -f "$stage_1/design/curation-state.json" ]; then
        cmp -s "$stage_1/design/curation-state.json" "$restore_dir/design/curation-state.json"
    fi
    cmp -s "$stage_1/configs/dry-run-placeholder.conf" "$restore_dir/configs/dry-run-placeholder.conf"
    log_info "Restored payload matches original logical SHA-256 (${restored_hash:0:16}...) and byte checks."

    log_info "=== DRY-RUN 6/6: Repository integrity check (--read-data-subset=5%) ==="
    run_integrity_checks
    write_backup_status "ok" "$LAST_RUN_OUTCOME" "$LAST_STAGE_HASH" 0 "Dry-run completed"
    python3 - "$BACKUP_STATUS_FILE" <<'PY'
import json, os, stat, sys
from pathlib import Path

p = Path(sys.argv[1])
data = json.loads(p.read_text(encoding="utf-8"))
assert data["status"] == "ok", data
assert data["outcome"] == "skipped", data
assert len(data["sha256_prefix"]) == 16, data
mode = stat.S_IMODE(os.stat(p).st_mode)
assert mode == 0o644, oct(mode)
PY

    log_info "DRY-RUN OK: all 6 end-to-end checks passed with $(restic version | awk '{print $1, $2}')."
}

# ------------------------------------------------------------------------------
# Main Entrypoint
# ------------------------------------------------------------------------------
main() {
    if [ "$MODE" = "dry-run" ]; then
        run_dry_run
        return 0
    fi

    if [ "$MODE" = "backup" ] || [ "$MODE" = "check" ]; then
        TRACK_STATUS=1
    fi

    load_runtime_config
    acquire_lock

    case "$MODE" in
        init)
            init_repositories
            ;;
        check)
            run_integrity_checks
            ;;
        backup)
            TMP_DIR="$(mktemp -d)"
            chmod 700 "$TMP_DIR"
            run_backup_cycle "$TMP_DIR/stage"
            run_cache_prune
            if [ "$(date +%u)" -eq 7 ]; then
                log_info "Sunday scheduled integrity check triggered."
                run_integrity_checks
                SUNDAY_CHECK_RAN=1
            fi
            if [ "$LAST_RUN_OUTCOME" = "skipped" ]; then
                write_backup_status "ok" "skipped" "$LAST_STAGE_HASH" 0 "No changes — skipped"
            else
                write_backup_status "ok" "backed_up" "$LAST_STAGE_HASH" 0 "Dual 3-2-1 snapshot synced"
            fi
            ;;
    esac
}

main
