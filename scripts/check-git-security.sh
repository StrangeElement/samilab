#!/usr/bin/env bash
# Quick zero-token status and safety check for the Sami repository

set -euo pipefail

echo "=== 1. GIT STATUS ==="
git status -sb

echo ""
echo "=== 2. SECURITY CHECK (tracked sensitive files) ==="
SENSITIVE=$(git ls-files | grep -E '(\.env($|\.)|config\.local\.php|wp-config\.php|id_ed25519|\.pem$|\.key$|\.secrets$|\.ppk$)' | grep -v '\.example$' || true)
if [ -z "$SENSITIVE" ]; then
  echo "OK: No sensitive files tracked."
else
  echo "WARNING: Sensitive files tracked:"
  echo "$SENSITIVE"
fi

echo ""
echo "=== 3. COPYRIGHT / DATA CHECK (tracked JSON under data/) ==="
DATA_JSON=$(git ls-files 'data/*.json' 'data/**/*.json' || true)
if [ -z "$DATA_JSON" ]; then
  echo "OK: No raw JSON datasets tracked under data/."
else
  echo "WARNING: Raw JSON files tracked under data/ (verify copyright/size):"
  echo "$DATA_JSON"
fi

echo ""
echo "=== 4. LAST LINES OF memory/STATE.md ==="
tail -n 15 memory/STATE.md
