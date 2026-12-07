#!/usr/bin/env bash
# Sync the read-only Markdown mirror of the Google Drive Vision document into memory/VISION.md.
# Usage: ./scripts/sync-drive.sh [vision]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
ENV_FILE="${REPO_ROOT}/.env.local"

if [ ! -f "$ENV_FILE" ]; then
  echo "Error: .env.local not found." >&2
  exit 1
fi

# Load local document ID
# shellcheck source=/dev/null
source "$ENV_FILE"

TARGET="${1:-vision}"
if [ "$TARGET" != "vision" ]; then
  echo "Usage: $0 [vision]" >&2
  exit 1
fi

DOC_ID="${GDRIVE_VISION_DOC_ID:-}"
DEST="${REPO_ROOT}/memory/VISION.md"

if [ -z "$DOC_ID" ]; then
  echo "Error: Missing GDRIVE_VISION_DOC_ID in .env.local." >&2
  exit 1
fi

URL="https://docs.google.com/document/d/${DOC_ID}/export?format=md"
TMP_FILE="$(mktemp)"

# Download Markdown export from Google Docs
if ! curl -fsSL "$URL" -o "$TMP_FILE"; then
  rm -f "$TMP_FILE"
  echo "Error: Failed to download Vision document." >&2
  exit 1
fi

# Guard against Google auth redirect returning an HTML login page
if [ ! -s "$TMP_FILE" ] || head -n 5 "$TMP_FILE" | grep -qiE "<!doctype html|<html"; then
  rm -f "$TMP_FILE"
  echo "Error: Received HTML or empty content for Vision. Check Drive link sharing permissions." >&2
  exit 1
fi

mkdir -p "$(dirname "$DEST")"
chmod 644 "$TMP_FILE"
mv "$TMP_FILE" "$DEST"
echo "Synced Vision -> ${DEST}"
