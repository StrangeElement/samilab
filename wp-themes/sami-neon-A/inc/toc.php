<?php
/**
 * Sami Neon A — Server-side heading anchor injection and Table of Contents extractor.
 * Works with zero JavaScript and zero layout shift.
 *
 * @package SamiNeonA
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

/**
 * Inject deterministic IDs into <h2> and <h3> headings in singular post/page content.
 */
function sami_neon_inject_heading_ids(string $content): string {
    if (!is_singular(['post', 'page']) || stripos($content, '<h') === false) {
        return $content;
    }

    $used_ids = [];

    return (string) preg_replace_callback(
        '/<h([23])([^>]*)>(.*?)<\/h\1>/is',
        static function (array $matches) use (&$used_ids): string {
            $level = $matches[1];
            $attrs = $matches[2];
            $inner = $matches[3];

            if (preg_match('/\bid\s*=\s*["\']([^"\']+)["\']/i', $attrs)) {
                return $matches[0];
            }

            $base = sanitize_title(wp_strip_all_tags($inner));
            if ($base === '') {
                $base = 'section';
            }

            $id = $base;
            $n  = 2;
            while (isset($used_ids[$id])) {
                $id = $base . '-' . $n;
                $n++;
            }
            $used_ids[$id] = true;

            return '<h' . $level . $attrs . ' id="' . esc_attr($id) . '">' . $inner . '</h' . $level . '>';
        },
        $content
    );
}
add_filter('the_content', 'sami_neon_inject_heading_ids', 15);

/**
 * Extract Table of Contents items from a post's raw content.
 *
 * @return array<int, array{id: string, text: string, level: int}>
 */
function sami_neon_extract_toc(int $post_id): array {
    $raw = (string) get_post_field('post_content', $post_id);
    if (stripos($raw, '<h') === false) {
        return [];
    }

    $items    = [];
    $used_ids = [];

    if (preg_match_all('/<h([23])([^>]*)>(.*?)<\/h\1>/is', $raw, $matches, PREG_SET_ORDER)) {
        foreach ($matches as $m) {
            $level = (int) $m[1];
            $attrs = $m[2];
            $text  = trim(html_entity_decode(wp_strip_all_tags($m[3]), ENT_QUOTES, 'UTF-8'));
            if ($text === '') {
                continue;
            }

            if (preg_match('/\bid\s*=\s*["\']([^"\']+)["\']/i', $attrs, $id_match)) {
                $id = $id_match[1];
            } else {
                $base = sanitize_title($text) ?: 'section';
                $id   = $base;
                $n    = 2;
                while (isset($used_ids[$id])) {
                    $id = $base . '-' . $n;
                    $n++;
                }
            }
            $used_ids[$id] = true;

            $items[] = [
                'id'    => $id,
                'text'  => $text,
                'level' => $level,
            ];
        }
    }

    return $items;
}
