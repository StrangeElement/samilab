#!/usr/bin/env bash
# Symlink active themes and plugins from wp-themes/ and wp-plugins/ into local WordPress.
# Safe and idempotent: skips empty placeholder folders (e.g. .gitkeep only).

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
WP_CONTENT_DIR="${WP_CONTENT_DIR:-/var/www/wordpress/wp-content}"

sync_folder() {
  local src_root="$1"
  local dst_root="$2"
  local kind="$3"

  if [ ! -d "$dst_root" ]; then
    echo "Error: destination directory not found: $dst_root" >&2
    exit 1
  fi

  # Remove stale symlinks pointing back into this repository
  for link in "$dst_root"/*; do
    [ -L "$link" ] || continue
    local target
    target="$(readlink "$link")"
    if [[ "$target" == "${src_root}/"* ]] && [ ! -e "$link" ]; then
      rm -f "$link"
      echo "Removed stale ${kind} symlink: $link"
    fi
  done

  # Create or update symlinks for valid themes/plugins
  for dir in "$src_root"/*; do
    [ -d "$dir" ] || continue
    local name
    name="$(basename "$dir")"

    if [ "$kind" = "theme" ] && [ ! -f "$dir/style.css" ]; then
      echo "Skipping placeholder theme '$name' (no style.css)"
      continue
    fi

    if [ "$kind" = "plugin" ] && ! compgen -G "$dir/*.php" >/dev/null; then
      echo "Skipping placeholder plugin '$name' (no PHP entry file)"
      continue
    fi

    local dst_link="${dst_root}/${name}"
    if [ -e "$dst_link" ] && [ ! -L "$dst_link" ]; then
      echo "Warning: non-symlink already exists at $dst_link; skipping." >&2
      continue
    fi

    ln -sfn "$dir" "$dst_link"
    echo "Linked ${kind}: ${dst_link} -> ${dir}"
  done
}

sync_folder "${PROJECT_DIR}/wp-themes" "${WP_CONTENT_DIR}/themes" "theme"
sync_folder "${PROJECT_DIR}/wp-plugins" "${WP_CONTENT_DIR}/plugins" "plugin"
