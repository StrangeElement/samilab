#!/usr/bin/env bash
# ==============================================================================
# ENCRYPTED DAILY BACKUP TO WHC PRO (OUTSIDE public_html)
# Backs up:
#   1. Local Strategic Watch SQLite DB (data/watch/sami_watch.db via online .backup())
#   2. Local wordpress.test MariaDB database (mysqldump --single-transaction)
#
# Archives as .tar.gz, encrypts client-side with AES-256-CBC (PBKDF2 200k),
# uploads via rsync/SSH to ~/backups/samilab-nas/ on WHC Pro, and prunes
# remote archives older than BACKUP_RETENTION_DAYS (default: 14).
#
# Usage:
#   ./scripts/backup-watch-whc.sh            # Full encrypted backup + WHC upload
#   ./scripts/backup-watch-whc.sh --dry-run  # Local test + decryption round-trip (no SSH)
#
# Decrypt an archive later:
#   openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in samilab-backup-YYYY-MM-DD.tar.gz.enc | tar -xzf -
# ==============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
DEPLOY_ENV="$PROJECT_ROOT/.env.deploy"
LOCAL_ENV="$PROJECT_ROOT/.env.local"

DRY_RUN=0
if [ "${1:-}" = "--dry-run" ]; then
    DRY_RUN=1
fi

if [ "$DRY_RUN" -eq 0 ]; then
    if [ ! -f "$DEPLOY_ENV" ]; then
        echo "Error: Missing $DEPLOY_ENV. Copy .env.deploy.example to .env.deploy first." >&2
        exit 1
    fi
    # shellcheck source=/dev/null
    source "$DEPLOY_ENV"
    if [ -z "${WHC_USER:-}" ] || [ -z "${WHC_HOST:-}" ] || [ -z "${WHC_PORT:-}" ]; then
        echo "Error: WHC_USER, WHC_HOST, and WHC_PORT must be set in .env.deploy." >&2
        exit 1
    fi
    if [ -z "${BACKUP_PASSPHRASE:-}" ]; then
        echo "Error: BACKUP_PASSPHRASE must be set in .env.deploy (chmod 600)." >&2
        exit 1
    fi
else
    BACKUP_PASSPHRASE="${BACKUP_PASSPHRASE:-dry-run-ephemeral-passphrase}"
fi

if [ -f "$LOCAL_ENV" ]; then
    # shellcheck source=/dev/null
    source "$LOCAL_ENV"
fi

WHC_BACKUP_DIR="${WHC_BACKUP_DIR:-backups/samilab-nas}"
BACKUP_RETENTION_DAYS="${BACKUP_RETENTION_DAYS:-14}"
WP_CONFIG_PATH="${WP_CONFIG_PATH:-/var/www/wordpress/wp-config.php}"

# Resolve local WordPress DB settings from .env.local or wp-config.php at runtime (never logged)
if [ -z "${WP_DB_NAME:-}" ] && [ -r "$WP_CONFIG_PATH" ] && command -v php >/dev/null 2>&1; then
    WP_DB_META="$(php -r '
        $c = file_get_contents($argv[1]);
        $get = function($k) use ($c) {
            return preg_match("/define\(\s*[\x27\"]" . preg_quote($k, "/") . "[\x27\"]\s*,\s*[\x27\"]([^\x27\"]*)[\x27\"]\s*\)/", $c, $m) ? $m[1] : "";
        };
        echo implode("\t", [$get("DB_HOST"), $get("DB_NAME"), $get("DB_USER"), $get("DB_PASSWORD")]);
    ' "$WP_CONFIG_PATH" 2>/dev/null || true)"
    if [ -n "$WP_DB_META" ]; then
        IFS=$'\t' read -r WP_DB_HOST WP_DB_NAME WP_DB_USER WP_DB_PASS <<< "$WP_DB_META"
    fi
fi

WP_DB_HOST="${WP_DB_HOST:-127.0.0.1}"
WP_DB_NAME="${WP_DB_NAME:-wordpress}"
WP_DB_USER="${WP_DB_USER:-wp_user}"
WP_DB_PASS="${WP_DB_PASS:-test}"

STAMP="$(date -u +%Y-%m-%d_%H%M%SZ)"
ARCHIVE_BASE="samilab-backup-${STAMP}"

TMP_DIR="$(mktemp -d)"
chmod 700 "$TMP_DIR"
trap 'rm -rf "$TMP_DIR"' EXIT

STAGE_DIR="$TMP_DIR/$ARCHIVE_BASE"
mkdir -p "$STAGE_DIR"

# 1. Hot WAL-safe SQLite backup of Strategic Watch DB
WATCH_DB="$PROJECT_ROOT/data/watch/sami_watch.db"
if [ -f "$WATCH_DB" ]; then
    python3 "$PROJECT_ROOT/tools/watch/watch_cli.py" backup-db --out "$STAGE_DIR/sami_watch.db" >/dev/null
else
    echo "Warning: $WATCH_DB not found; skipping SQLite backup." >&2
fi

# 2. Consistent MariaDB dump of local wordpress.test database
DUMP_BIN="$(command -v mariadb-dump || command -v mysqldump || true)"
if [ -n "$DUMP_BIN" ]; then
    if MYSQL_PWD="$WP_DB_PASS" "$DUMP_BIN" \
        -h "$WP_DB_HOST" -u "$WP_DB_USER" \
        --single-transaction --quick --no-tablespaces \
        "$WP_DB_NAME" > "$STAGE_DIR/wordpress_test.sql" 2>/dev/null; then
        :
    else
        echo "Warning: Could not dump local WordPress DB '$WP_DB_NAME' (check WP_DB_* in .env.local); continuing with SQLite backup." >&2
        rm -f "$STAGE_DIR/wordpress_test.sql"
    fi
fi

# 3. Manifest & tar.gz archive
{
    echo "timestamp_utc=$STAMP"
    echo "host=$(hostname)"
    ls -lh "$STAGE_DIR"
} > "$STAGE_DIR/manifest.txt"

TAR_FILE="$TMP_DIR/${ARCHIVE_BASE}.tar.gz"
ENC_FILE="$TMP_DIR/${ARCHIVE_BASE}.tar.gz.enc"

tar -C "$TMP_DIR" -czf "$TAR_FILE" "$ARCHIVE_BASE"

# 4. Client-side AES-256-CBC encryption (PBKDF2 200k iterations, passphrase via env)
export BACKUP_PASSPHRASE
openssl enc -aes-256-cbc -pbkdf2 -iter 200000 -salt \
    -in "$TAR_FILE" -out "$ENC_FILE" -pass env:BACKUP_PASSPHRASE

ENC_SIZE="$(stat -c%s "$ENC_FILE")"
ENC_SHA="$(sha256sum "$ENC_FILE" | awk '{print $1}')"

if [ "$DRY_RUN" -eq 1 ]; then
    VERIFY_DIR="$TMP_DIR/verify"
    mkdir -p "$VERIFY_DIR"
    openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 \
        -in "$ENC_FILE" -pass env:BACKUP_PASSPHRASE | tar -C "$VERIFY_DIR" -xzf -
    echo "DRY-RUN OK: encrypted archive ${ARCHIVE_BASE}.tar.gz.enc (${ENC_SIZE} bytes, sha256=${ENC_SHA:0:16}...) verified via full decrypt round-trip."
    ls -lh "$VERIFY_DIR/$ARCHIVE_BASE"
    exit 0
fi

# 5. Upload to isolated non-web directory on WHC Pro & prune old snapshots
ssh -p "$WHC_PORT" -o BatchMode=yes "$WHC_USER@$WHC_HOST" \
    "mkdir -p \"\$HOME/$WHC_BACKUP_DIR\" && chmod 700 \"\$HOME/$WHC_BACKUP_DIR\""

rsync -az --chmod=F600 -e "ssh -p $WHC_PORT -o BatchMode=yes" \
    "$ENC_FILE" "$WHC_USER@$WHC_HOST:~/$WHC_BACKUP_DIR/"

ssh -p "$WHC_PORT" -o BatchMode=yes "$WHC_USER@$WHC_HOST" \
    "find \"\$HOME/$WHC_BACKUP_DIR\" -maxdepth 1 -type f -name 'samilab-backup-*.tar.gz.enc' -mtime +${BACKUP_RETENTION_DAYS} -delete"

echo "BACKUP OK: ${ARCHIVE_BASE}.tar.gz.enc (${ENC_SIZE} bytes, sha256=${ENC_SHA:0:16}...) uploaded to WHC:~/$WHC_BACKUP_DIR/ (retention ${BACKUP_RETENTION_DAYS}d)."
