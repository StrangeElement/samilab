#!/usr/bin/env bash
# SessionStart hook (Antigravity): refresh memory/VISION.md from Google Drive.
# Always emits valid JSON on stdout so the session starts cleanly even offline.

set -euo pipefail

# Consume stdin payload if provided
cat >/dev/null || true

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"

if OUTPUT="$("${REPO_ROOT}/scripts/sync-drive.sh" 2>&1)"; then
  printf '{}\n'
else
  php -r '
    $msg = "Note: automatic VISION.md sync failed at session start (" . trim($argv[1]) . "). Using cached memory/VISION.md.";
    echo json_encode([
      "injectSteps" => [
        ["systemMessage" => ["systemMessage" => $msg]]
      ]
    ], JSON_UNESCAPED_SLASHES) . "\n";
  ' "$OUTPUT"
fi
