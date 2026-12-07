#!/usr/bin/env bash
# PostToolUse hook: run `php -l` automatically whenever a .php file is modified.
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

$targetFile = "";
if (is_array($input)) {
    foreach (["Path", "path", "file_path", "TargetFile", "AbsolutePath", "file"] as $key) {
        if (!empty($input[$key]) && is_string($input[$key])) {
            $targetFile = $input[$key];
            break;
        }
    }
}

// Resolve relative path against payload cwd when available
if ($targetFile !== "" && $targetFile[0] !== "/" && !empty($data["cwd"]) && is_string($data["cwd"])) {
    $targetFile = rtrim($data["cwd"], "/") . "/" . $targetFile;
}

// Skip non-PHP files or deleted files
if ($targetFile === "" || !str_ends_with($targetFile, ".php") || !is_file($targetFile)) {
    if ($isAgy) {
        echo "{}\n";
    }
    exit(0);
}

$cmd = "php -l " . escapeshellarg($targetFile) . " 2>&1";
$lines = [];
$exitCode = 0;
exec($cmd, $lines, $exitCode);

if ($exitCode !== 0) {
    $msg = "PHP syntax error in {$targetFile}:\n" . implode("\n", $lines);
    if ($isAgy) {
        echo json_encode([
            "overwriteResult" => $msg,
        ], JSON_UNESCAPED_SLASHES) . "\n";
        exit(0);
    }
    fwrite(STDERR, $msg . "\n");
    exit(2);
}

if ($isAgy) {
    echo "{}\n";
}
exit(0);
' <<< "$PAYLOAD"
