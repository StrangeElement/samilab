#!/usr/bin/env bash
# PreToolUse hook: block direct read, edit, or shell access to .env.local / .env.deploy.
# Supports both Antigravity JSON stdout contract (toolCall) and legacy exit-code-2 hooks.

set -euo pipefail

PAYLOAD="$(cat)"

php -r '
$raw = stream_get_contents(STDIN);
$data = json_decode($raw, true);
if (!is_array($data)) {
    exit(0);
}

$isAgy = isset($data["toolCall"]) && is_array($data["toolCall"]);
$input = $isAgy
    ? ($data["toolCall"]["args"] ?? [])
    : ($data["tool_input"] ?? $data["input"] ?? $data);

if (!is_array($input)) {
    if ($isAgy) {
        echo "{\"decision\":\"allow\"}\n";
    }
    exit(0);
}

$targets = [];

// Collect file path fields across Antigravity and Kilo/Claude tool schemas
foreach (["Path", "path", "file_path", "TargetFile", "AbsolutePath", "file"] as $key) {
    if (!empty($input[$key]) && is_string($input[$key])) {
        $targets[] = $input[$key];
    }
}

// Collect shell command fields
foreach (["CommandLine", "command", "cmd"] as $key) {
    if (!empty($input[$key]) && is_string($input[$key])) {
        $targets[] = $input[$key];
    }
}

// Match .env.local or .env.deploy, but allow .env.local.example / .env.deploy.example
$pattern = "/(^|[\/\\\\\s\"'\''=])\.env\.(local|deploy)(?=$|[\s\"'\'';&|)\]}:])/";
$reason = "BLOCKED: Direct access to .env.local or .env.deploy is forbidden. Use ./scripts/wp-bridge.sh or ./scripts/sync-drive.sh instead.";

foreach ($targets as $target) {
    if (preg_match($pattern, $target)) {
        if ($isAgy) {
            echo json_encode([
                "decision" => "deny",
                "reason" => $reason,
            ], JSON_UNESCAPED_SLASHES) . "\n";
            exit(0);
        }
        fwrite(STDERR, $reason . "\n");
        exit(2);
    }
}

if ($isAgy) {
    echo "{\"decision\":\"allow\"}\n";
}
exit(0);
' <<< "$PAYLOAD"
