#!/usr/bin/env bash
# Sync read-only Markdown mirrors from Google Drive into /memory/
# Usage: ./scripts/sync-drive.sh [all|inbox|vision]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
ENV_FILE="${REPO_ROOT}/.env.local"

if [ ! -f "$ENV_FILE" ]; then
  echo "Error: .env.local not found." >&2
  exit 1
fi

# Load local document IDs
source "$ENV_FILE"

TARGET="${1:-all}"

sync_doc() {
  local label="$1"
  local doc_id="$2"
  local dest="$3"

  if [ -z "$doc_id" ]; then
    echo "Error: Missing Google Doc ID for ${label} in .env.local." >&2
    exit 1
  fi

  local url="https://docs.google.com/document/d/${doc_id}/export?format=md"
  local tmp_file
  tmp_file="$(mktemp)"

  # Download Markdown export from Google Docs
  if ! curl -fsSL "$url" -o "$tmp_file"; then
    rm -f "$tmp_file"
    echo "Error: Failed to download ${label}." >&2
    exit 1
  fi

  # Guard against Google auth redirect returning an HTML login page
  if [ ! -s "$tmp_file" ] || head -n 5 "$tmp_file" | grep -qiE "<!doctype html|<html"; then
    rm -f "$tmp_file"
    echo "Error: Received HTML or empty content for ${label}. Check Drive link sharing permissions." >&2
    exit 1
  fi

  mkdir -p "$(dirname "$dest")"
  mv "$tmp_file" "$dest"
  echo "Synced ${label} -> ${dest}"
}

case "$TARGET" in
  inbox)
    sync_doc "Inbox" "${GDRIVE_INBOX_DOC_ID:-}" "${REPO_ROOT}/memory/INBOX.md"
    ;;
  vision)
    sync_doc "Vision" "${GDRIVE_VISION_DOC_ID:-}" "${REPO_ROOT}/memory/VISION.md"
    ;;
  all)
    sync_doc "Inbox" "${GDRIVE_INBOX_DOC_ID:-}" "${REPO_ROOT}/memory/INBOX.md"
    sync_doc "Vision" "${GDRIVE_VISION_DOC_ID:-}" "${REPO_ROOT}/memory/VISION.md"
    ;;
  *)
    echo "Usage: $0 [all|inbox|vision]" >&2
    exit 1
    ;;
esac