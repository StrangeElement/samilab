#!/usr/bin/env bash
# PreToolUse hook: block direct read, edit, or shell access to secret files
# (.env, .env.local, .env.deploy, config.local.php, wp-config.php, *.secrets, *.ppk).
# Allows safe *.example templates. Supports both Antigravity JSON stdout contract
# (toolCall) and legacy exit-code-2 hooks.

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

// Match sensitive secret files while allowing *.example templates
$patterns = [
    "/(^|[\/\\\\\s\"'\''=])(\.env(\.(local|deploy))?|config\.local\.php|wp-config\.php)(?=$|[\s\"'\'';&|)\]}:])/",
    "/(^|[\/\\\\\s\"'\''=])[^\s\/\\\\\"'\''=]+\.(secrets|ppk)(?=$|[\s\"'\'';&|)\]}:])/",
];
$reason = "BLOCKED: Direct access to secret files (.env*, config.local.php, wp-config.php, *.secrets, *.ppk) is forbidden. Use ./scripts/wp-bridge.sh or ./scripts/sync-drive.sh instead.";

foreach ($targets as $target) {
    foreach ($patterns as $pattern) {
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
}

if ($isAgy) {
    echo "{\"decision\":\"allow\"}\n";
}
exit(0);
' <<< "$PAYLOAD"
