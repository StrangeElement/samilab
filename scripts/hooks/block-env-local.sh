#!/usr/bin/env bash
# PreToolUse hook: block any direct read, edit, or shell access to .env.local.
# Exit code 2 blocks the tool call and returns stderr feedback to the agent.

set -euo pipefail

PAYLOAD="$(cat)"

php -r '
$raw = stream_get_contents(STDIN);
$data = json_decode($raw, true);
if (!is_array($data)) {
    exit(0);
}

$input = $data["tool_input"] ?? $data["input"] ?? $data;
$targets = [];

// Collect file path fields across common tool schemas
foreach (["file_path", "path", "TargetFile", "AbsolutePath", "file"] as $key) {
    if (!empty($input[$key]) && is_string($input[$key])) {
        $targets[] = $input[$key];
    }
}

// Collect shell command fields
foreach (["command", "CommandLine", "cmd"] as $key) {
    if (!empty($input[$key]) && is_string($input[$key])) {
        $targets[] = $input[$key];
    }
}

foreach ($targets as $target) {
    if (preg_match("/(^|[\/\\\\\s\"'\''=])\.env\.local(\b|$)/", $target)) {
        fwrite(STDERR, "BLOCKED: Direct access to .env.local is forbidden. Use ./scripts/wp-bridge.sh or ./scripts/sync-drive.sh instead.\n");
        exit(2);
    }
}
exit(0);
' <<< "$PAYLOAD"