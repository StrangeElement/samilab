<?php
declare(strict_types=1);

/**
 * samilab Design Stage 2 — Dynamic Local Curation API (Native PHP 8.3)
 *
 * Persists Richard's on-page votes, dimension tags, notes, custom inspiration
 * URLs, and mockup reviews directly to design/data/curation-state.json on the
 * local NAS so agents can read his exact selections directly without chat copy-paste.
 *
 * Strictly local dev/test endpoint (http://design.test/api/curation.php).
 */

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store, no-cache, must-revalidate, max-age=0');
header('X-Content-Type-Options: nosniff');

$dataDir = dirname(__DIR__) . '/data';
$stateFile = $dataDir . '/curation-state.json';

/**
 * Default empty curation structure.
 *
 * @return array<string, mixed>
 */
function default_state(): array
{
    return [
        'schema_version' => '1.0.0',
        'updated_at' => gmdate('c'),
        'selections' => new stdClass(),
        'custom_items' => [],
        'mockup_feedback' => new stdClass(),
    ];
}

/**
 * Load persisted state safely as an associative array.
 *
 * @return array<string, mixed>
 */
function load_state(string $path): array
{
    if (!is_file($path)) {
        return [
            'schema_version' => '1.0.0',
            'updated_at' => gmdate('c'),
            'selections' => [],
            'custom_items' => [],
            'mockup_feedback' => [],
        ];
    }

    $raw = file_get_contents($path);
    if ($raw === false || trim($raw) === '') {
        return [
            'schema_version' => '1.0.0',
            'updated_at' => gmdate('c'),
            'selections' => [],
            'custom_items' => [],
            'mockup_feedback' => [],
        ];
    }

    $decoded = json_decode($raw, true);
    if (!is_array($decoded)) {
        return [
            'schema_version' => '1.0.0',
            'updated_at' => gmdate('c'),
            'selections' => [],
            'custom_items' => [],
            'mockup_feedback' => [],
        ];
    }

    return [
        'schema_version' => '1.0.0',
        'updated_at' => is_string($decoded['updated_at'] ?? null) ? $decoded['updated_at'] : gmdate('c'),
        'selections' => is_array($decoded['selections'] ?? null) ? $decoded['selections'] : [],
        'custom_items' => is_array($decoded['custom_items'] ?? null) ? array_values($decoded['custom_items']) : [],
        'mockup_feedback' => is_array($decoded['mockup_feedback'] ?? null) ? $decoded['mockup_feedback'] : [],
    ];
}

/**
 * Atomically persist state with file locking.
 *
 * @param array<string, mixed> $state
 */
function save_state(string $dataDir, string $path, array $state): bool
{
    if (!is_dir($dataDir) && !@mkdir($dataDir, 0775, true)) {
        return false;
    }

    $state['updated_at'] = gmdate('c');
    $export = [
        'schema_version' => '1.0.0',
        'updated_at' => $state['updated_at'],
        'selections' => empty($state['selections']) ? new stdClass() : $state['selections'],
        'custom_items' => array_values($state['custom_items']),
        'mockup_feedback' => empty($state['mockup_feedback']) ? new stdClass() : $state['mockup_feedback'],
    ];

    $json = json_encode($export, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);
    if ($json === false) {
        return false;
    }

    $tmp = $path . '.tmp.' . getmypid() . '.' . bin2hex(random_bytes(4));
    if (file_put_contents($tmp, $json . "\n", LOCK_EX) === false) {
        return false;
    }
    @chmod($tmp, 0664);
    if (!@rename($tmp, $path)) {
        @unlink($tmp);
        return false;
    }

    return true;
}

/**
 * Emit a JSON response with HTTP status code and exit.
 *
 * @param array<string, mixed> $payload
 */
function respond(int $status, array $payload): never
{
    http_response_code($status);
    echo json_encode($payload, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);
    exit;
}

/**
 * Sanitize short string fields safely.
 */
function clean_str(mixed $val, int $maxLen): string
{
    if (!is_string($val)) {
        return '';
    }
    $normalized = str_replace(["\r\n", "\r"], "\n", $val);
    $s = trim(preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F]/u', '', $normalized) ?? '');
    if (mb_strlen($s, 'UTF-8') > $maxLen) {
        $s = mb_substr($s, 0, $maxLen, 'UTF-8');
    }
    return $s;
}

/**
 * Sanitize an array of tag strings.
 *
 * @return list<string>
 */
function clean_tags(mixed $raw): array
{
    if (!is_array($raw)) {
        return [];
    }
    $out = [];
    foreach ($raw as $item) {
        $t = clean_str($item, 48);
        if ($t !== '' && !in_array($t, $out, true)) {
            $out[] = $t;
        }
        if (count($out) >= 16) {
            break;
        }
    }
    return $out;
}

$method = $_SERVER['REQUEST_METHOD'] ?? 'GET';

if ($method === 'GET') {
    $state = load_state($stateFile);
    respond(200, [
        'ok' => true,
        'storage' => 'nas-php-json',
        'state' => [
            'schema_version' => $state['schema_version'],
            'updated_at' => $state['updated_at'],
            'selections' => empty($state['selections']) ? new stdClass() : $state['selections'],
            'custom_items' => $state['custom_items'],
            'mockup_feedback' => empty($state['mockup_feedback']) ? new stdClass() : $state['mockup_feedback'],
        ],
    ]);
}

if ($method !== 'POST') {
    respond(405, ['ok' => false, 'error' => 'Method not allowed']);
}

$body = file_get_contents('php://input');
if ($body === false || strlen($body) > 65536) {
    respond(400, ['ok' => false, 'error' => 'Invalid or oversized JSON payload']);
}

$payload = json_decode($body, true);
if (!is_array($payload)) {
    respond(400, ['ok' => false, 'error' => 'Malformed JSON payload']);
}

$action = clean_str($payload['action'] ?? '', 32);
$state = load_state($stateFile);

if ($action === 'set_vote') {
    $id = clean_str($payload['id'] ?? '', 80);
    if ($id === '' || !preg_match('/^[a-z0-9][a-z0-9_-]{1,79}$/', $id)) {
        respond(400, ['ok' => false, 'error' => 'Invalid inspiration item id']);
    }
    $status = clean_str($payload['status'] ?? 'unreviewed', 24);
    if (!in_array($status, ['adopt', 'borrow', 'reject', 'unreviewed'], true)) {
        respond(400, ['ok' => false, 'error' => 'Invalid vote status']);
    }
    $tags = clean_tags($payload['tags'] ?? []);
    $note = clean_str($payload['note'] ?? '', 2000);

    if ($status === 'unreviewed' && count($tags) === 0 && $note === '') {
        unset($state['selections'][$id]);
    } else {
        $state['selections'][$id] = [
            'status' => $status,
            'tags' => $tags,
            'note' => $note,
            'updated_at' => gmdate('c'),
        ];
    }
} elseif ($action === 'add_item') {
    $board = clean_str($payload['board'] ?? 'both', 16);
    if (!in_array($board, ['style', 'content', 'both'], true)) {
        $board = 'both';
    }
    $title = clean_str($payload['title'] ?? '', 120);
    $url = clean_str($payload['url'] ?? '', 400);
    $pageLabel = clean_str($payload['page_label'] ?? '', 80);
    $note = clean_str($payload['note'] ?? '', 2000);
    $tags = clean_tags($payload['tags'] ?? []);

    if ($title === '' || $url === '') {
        respond(400, ['ok' => false, 'error' => 'Title and URL are required']);
    }
    $parsed = parse_url($url);
    $scheme = strtolower($parsed['scheme'] ?? '');
    if (!in_array($scheme, ['http', 'https'], true) || empty($parsed['host'])) {
        respond(400, ['ok' => false, 'error' => 'URL must start with http:// or https://']);
    }

    $id = 'custom-' . gmdate('YmdHis') . '-' . bin2hex(random_bytes(3));
    $state['custom_items'][] = [
        'id' => $id,
        'board' => $board,
        'title' => $title,
        'url' => $url,
        'page_label' => $pageLabel !== '' ? $pageLabel : 'Submitted reference',
        'tags' => $tags,
        'note' => $note,
        'added_at' => gmdate('c'),
    ];
    $state['selections'][$id] = [
        'status' => 'adopt',
        'tags' => $tags,
        'note' => $note,
        'updated_at' => gmdate('c'),
    ];
} elseif ($action === 'delete_custom') {
    $id = clean_str($payload['id'] ?? '', 80);
    $state['custom_items'] = array_values(array_filter(
        $state['custom_items'],
        static fn(array $it): bool => ($it['id'] ?? '') !== $id
    ));
    unset($state['selections'][$id]);
} elseif ($action === 'set_mockup_feedback') {
    $id = clean_str($payload['id'] ?? '', 80);
    if ($id === '' || !preg_match('/^[a-z0-9][a-z0-9_-]{1,79}$/', $id)) {
        respond(400, ['ok' => false, 'error' => 'Invalid mockup id']);
    }
    $status = clean_str($payload['status'] ?? 'unreviewed', 24);
    if ($status === 'approved') {
        $status = 'approve';
    }
    if (!in_array($status, ['approve', 'iterate', 'rethink', 'unreviewed'], true)) {
        respond(400, ['ok' => false, 'error' => 'Invalid mockup status']);
    }
    $note = clean_str($payload['note'] ?? '', 2000);
    if ($status === 'unreviewed' && $note === '') {
        unset($state['mockup_feedback'][$id]);
    } else {
        $state['mockup_feedback'][$id] = [
            'status' => $status,
            'note' => $note,
            'updated_at' => gmdate('c'),
        ];
    }
} else {
    respond(400, ['ok' => false, 'error' => 'Unsupported action']);
}

if (!save_state($dataDir, $stateFile, $state)) {
    respond(500, ['ok' => false, 'error' => 'Could not write curation state file on NAS']);
}

respond(200, [
    'ok' => true,
    'storage' => 'nas-php-json',
    'state' => [
        'schema_version' => $state['schema_version'],
        'updated_at' => $state['updated_at'],
        'selections' => empty($state['selections']) ? new stdClass() : $state['selections'],
        'custom_items' => $state['custom_items'],
        'mockup_feedback' => empty($state['mockup_feedback']) ? new stdClass() : $state['mockup_feedback'],
    ],
]);
