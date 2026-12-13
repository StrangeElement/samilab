#!/usr/bin/env bash
# ==============================================================================
# TARGETED PRODUCTION DEPLOYMENT SCRIPT TO WHC PRO (RSYNC OVER SSH)
# Loads server credentials and SSH port from the untracked .env.deploy file
# (zero secrets in Git). Production only: the local dev NAS uses port 22.
# ==============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
ENV_FILE="$PROJECT_ROOT/.env.deploy"

if [ ! -f "$ENV_FILE" ]; then
    echo "Error: Missing $ENV_FILE file." >&2
    echo "Copy .env.deploy.example to .env.deploy and fill in WHC_USER, WHC_HOST and WHC_PORT." >&2
    exit 1
fi

# shellcheck source=/dev/null
source "$ENV_FILE"

if [ -z "${WHC_USER:-}" ] || [ -z "${WHC_HOST:-}" ] || [ -z "${WHC_PORT:-}" ]; then
    echo "Error: WHC_USER, WHC_HOST and WHC_PORT must be set in .env.deploy" >&2
    exit 1
fi

WP_THEME_SLUG="${WP_THEME_SLUG:-samilab}"

echo "Deploying WordPress micro-plugin (sami-governance)..."
rsync -avz --exclude 'config.local.php' --exclude '*.secrets' -e "ssh -p $WHC_PORT" \
    "$PROJECT_ROOT/wp-plugins/sami-governance/" \
    "$WHC_USER@$WHC_HOST:~/public_html/wp-content/plugins/sami-governance/"

if [ -d "$PROJECT_ROOT/wp-themes/$WP_THEME_SLUG" ]; then
    echo "Deploying WordPress theme ($WP_THEME_SLUG)..."
    rsync -avz --exclude '*.secrets' -e "ssh -p $WHC_PORT" \
        "$PROJECT_ROOT/wp-themes/$WP_THEME_SLUG/" \
        "$WHC_USER@$WHC_HOST:~/public_html/wp-content/themes/$WP_THEME_SLUG/"
else
    echo "Skipping WordPress theme deployment: $PROJECT_ROOT/wp-themes/$WP_THEME_SLUG not found (set WP_THEME_SLUG in .env.deploy)." >&2
fi

echo "Deploying Scientific Library (library.samilab.io — read-only artifacts)..."
rsync -avz \
    --exclude '.env' --exclude '.env.*' --exclude 'config.local.php' \
    --exclude 'static_cache/*' --exclude '*.secrets' \
    -e "ssh -p $WHC_PORT" \
    "$PROJECT_ROOT/library/" \
    "$WHC_USER@$WHC_HOST:~/library.samilab.io/"

echo "Deployment completed successfully."
