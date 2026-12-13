#!/usr/bin/env bash
# Local CLI wrapper for WordPress REST API (abstracts credentials away from LLM agents)
# Usage: ./scripts/wp-bridge.sh <agent> <GET|POST|PUT|DELETE> <endpoint> [json_payload | -]
# Pass "-" as the 4th argument to read the JSON payload from stdin (avoids CLI arg limits and ps exposure).

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV_FILE="${SCRIPT_DIR}/../.env.local"

if [ ! -f "$ENV_FILE" ]; then
  echo "Error: .env.local not found." >&2
  exit 1
fi

# Load local credentials
# shellcheck source=/dev/null
source "$ENV_FILE"

AGENT="${1:-}"
METHOD="${2:-GET}"
ENDPOINT="${3:-}"
PAYLOAD="${4:-}"

if [ -z "$AGENT" ] || [ -z "$ENDPOINT" ]; then
  echo "Usage: $0 <agent> <GET|POST|PUT|DELETE> <endpoint> [json_payload | -]" >&2
  exit 1
fi

AGENT_KEY="$(printf '%s' "$AGENT" | tr '[:lower:]-' '[:upper:]_')"
if [[ ! "$AGENT_KEY" =~ ^[A-Z0-9_]+$ ]]; then
  echo "Error: invalid agent name '$AGENT'." >&2
  exit 1
fi

USER_VAR="WP_USER_${AGENT_KEY}"
PASS_VAR="WP_PASS_${AGENT_KEY}"
WP_USER="${!USER_VAR:-}"
WP_PASS="${!PASS_VAR:-}"

if [ -z "$WP_USER" ] || [ -z "$WP_PASS" ]; then
  echo "Error: credentials missing in .env.local for agent '$AGENT' (${USER_VAR}/${PASS_VAR})." >&2
  exit 1
fi

# Default to wp/v2 namespace unless a full /wp-json/ path is provided
if [[ "$ENDPOINT" == /wp-json/* ]]; then
  URL="${WP_URL}${ENDPOINT}"
else
  URL="${WP_URL}/wp-json/wp/v2/${ENDPOINT#/}"
fi

TMP_BODY="$(mktemp)"
trap 'rm -f "$TMP_BODY"' EXIT

if [ "$PAYLOAD" = "-" ]; then
  HTTP_CODE="$(curl -sS -o "$TMP_BODY" -w '%{http_code}' -X "$METHOD" -u "${WP_USER}:${WP_PASS}" \
    -H "Content-Type: application/json" \
    --data-binary @- \
    "$URL")"
elif [ -n "$PAYLOAD" ]; then
  HTTP_CODE="$(curl -sS -o "$TMP_BODY" -w '%{http_code}' -X "$METHOD" -u "${WP_USER}:${WP_PASS}" \
    -H "Content-Type: application/json" \
    --data-raw "$PAYLOAD" \
    "$URL")"
else
  HTTP_CODE="$(curl -sS -o "$TMP_BODY" -w '%{http_code}' -X "$METHOD" -u "${WP_USER}:${WP_PASS}" "$URL")"
fi

cat "$TMP_BODY"
echo ""

if [ "$HTTP_CODE" -lt 200 ] || [ "$HTTP_CODE" -ge 400 ]; then
  echo "Error: WordPress REST API returned HTTP ${HTTP_CODE} for ${METHOD} ${ENDPOINT}" >&2
  exit 1
fi
