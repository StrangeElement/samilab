#!/usr/bin/env bash
# PostToolUse hook: run `php -l` automatically whenever a .php file is modified.

set -euo pipefail

PAYLOAD="$(cat)"

TARGET_FILE="$(php -r '
$raw = stream_get_contents(STDIN);
$data = json_decode($raw, true);
if (!is_array($data)) {
    exit(0);
}
$input = $data["tool_input"] ?? $data["input"] ?? $data;
foreach (["file_path", "path", "TargetFile", "AbsolutePath", "file"] as $key) {
    if (!empty($input[$key]) && is_string($input[$key])) {
        echo $input[$key];
        exit(0);
    }
}
' <<< "$PAYLOAD")"

# Skip non-PHP files or deleted files
if [[ -z "$TARGET_FILE" || "$TARGET_FILE" != *.php || ! -f "$TARGET_FILE" ]]; then
    exit 0
fi

# Run PHP syntax check and report errors back to the agent
if ! OUTPUT="$(php -l "$TARGET_FILE" 2>&1)"; then
    echo "PHP syntax error in ${TARGET_FILE}:" >&2
    echo "$OUTPUT" >&2
    exit 2
fi

exit 0