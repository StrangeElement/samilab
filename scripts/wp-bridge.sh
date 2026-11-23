#!/usr/bin/env bash
# Local CLI wrapper for WordPress REST API (abstracts credentials away from LLM agents)
# Usage: ./scripts/wp-api.sh <gemini|claude> <GET|POST|PUT|DELETE> <endpoint> [json_payload]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV_FILE="${SCRIPT_DIR}/../.env.local"

if [ ! -f "$ENV_FILE" ]; then
  echo "Error: .env.local not found." >&2
  exit 1
fi

# Load local credentials
source "$ENV_FILE"

AGENT="${1:-}"
METHOD="${2:-GET}"
ENDPOINT="${3:-}"
PAYLOAD="${4:-}"

if [ -z "$AGENT" ] || [ -z "$ENDPOINT" ]; then
  echo "Usage: $0 <gemini|claude> <GET|POST|PUT|DELETE> <endpoint> [json_payload]" >&2
  exit 1
fi

case "$AGENT" in
  gemini) WP_USER="$WP_USER_GEMINI"; WP_PASS="$WP_PASS_GEMINI" ;;
  claude) WP_USER="$WP_USER_CLAUDE"; WP_PASS="$WP_PASS_CLAUDE" ;;
  *) echo "Error: unknown agent '$AGENT' (use 'gemini' or 'claude')." >&2; exit 1 ;;
esac

# Default to wp/v2 namespace unless a full /wp-json/ path is provided
if [[ "$ENDPOINT" == /wp-json/* ]]; then
  URL="${WP_URL}${ENDPOINT}"
else
  URL="${WP_URL}/wp-json/wp/v2/${ENDPOINT#/}"
fi

if [ -n "$PAYLOAD" ]; then
  curl -sS -X "$METHOD" -u "${WP_USER}:${WP_PASS}" \
    -H "Content-Type: application/json" \
    -d "$PAYLOAD" \
    "$URL"
else
  curl -sS -X "$METHOD" -u "${WP_USER}:${WP_PASS}" "$URL"
fi
echo ""