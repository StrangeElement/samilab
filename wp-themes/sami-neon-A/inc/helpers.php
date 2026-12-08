<?php
/**
 * Sami Neon A — Domain helpers for research metadata, provenance,
 * live Master Plan syncing, and human-in-the-loop governance status.
 *
 * @package SamiNeonA
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

/**
 * Return the geometric inline SVG brand mark fusing:
 * "S" (Sami) + double helix (biomedical research) + neural/data nodes (AI).
 */
function sami_neon_brand_svg(): string {
    return '<svg class="sn-brand-mark" viewBox="0 0 36 36" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
        . '<rect x="1.5" y="1.5" width="33" height="33" rx="8" fill="var(--sn-surface-recessed)" stroke="var(--sn-border-strong)" stroke-width="1.5"/>'
        . '<path d="M24 9.5C24 7.8 21.5 7 18 7C14.2 7 11.5 8.5 11.5 11.2C11.5 15.2 24.5 15.2 24.5 21.8C24.5 25.5 21.5 28.5 17.5 28.5C14 28.5 11.8 27.4 11.5 25.6" stroke="var(--sn-ink)" stroke-width="2.2" stroke-linecap="round"/>'
        . '<path d="M12 10.5C15.5 12.2 20.5 13.5 24 16.5M12 19.5C15.5 22.5 20.5 23.8 24 25.5" stroke="var(--sn-teal)" stroke-width="1.8" stroke-linecap="round" opacity="0.9"/>'
        . '<circle cx="24" cy="9.5" r="2.2" fill="var(--sn-teal)"/>'
        . '<circle cx="11.8" cy="11.2" r="2" fill="var(--sn-ink)"/>'
        . '<circle cx="18" cy="17.8" r="2.1" fill="var(--sn-teal)"/>'
        . '<circle cx="24.2" cy="22.2" r="2" fill="var(--sn-ink)"/>'
        . '<circle cx="11.8" cy="25.6" r="2.2" fill="var(--sn-teal)"/>'
        . '</svg>';
}

/**
 * Determine active stream filter on the HQ front page.
 * Defaults to 'all' so Daily Radars and dedicated briefs appear together as main content.
 */
function sami_neon_get_stream_slug(): string {
    if (!isset($_GET['stream'])) {
        return 'all';
    }
    $raw = sanitize_key((string) wp_unslash($_GET['stream']));
    if ($raw === '' || $raw === 'all') {
        return 'all';
    }
    return $raw;
}

/**
 * Extract Evidence Tier badge metadata from post tags (tier-a, tier-b, tier-c).
 *
 * @return array{slug: string, label: string, description: string, class: string}|null
 */
function sami_neon_get_tier_meta(int $post_id): ?array {
    $tags = get_the_tags($post_id);
    if (!$tags || is_wp_error($tags)) {
        return null;
    }

    $map = [
        'tier-a' => [
            'slug'        => 'tier-a',
            'label'       => 'Tier A · High Rigor',
            'description' => 'Strict diagnostic criteria (CCC/ICC), objective endpoints, adequate power.',
            'class'       => 'sn-badge--tier-a',
        ],
        'tier-b' => [
            'slug'        => 'tier-b',
            'label'       => 'Tier B · Provisional',
            'description' => 'Sound methodology; small cohort or pending independent replication.',
            'class'       => 'sn-badge--tier-b',
        ],
        'tier-c' => [
            'slug'        => 'tier-c',
            'label'       => 'Tier C · Low Rigor',
            'description' => 'Broad fatigue criteria, unblinded subjective endpoints, or high risk of bias.',
            'class'       => 'sn-badge--tier-c',
        ],
    ];

    foreach ($tags as $tag) {
        $slug = strtolower($tag->slug);
        if (isset($map[$slug])) {
            return $map[$slug];
        }
    }

    return null;
}

/**
 * Extract model version attribution (from model-* tags) and author metadata.
 *
 * @return array{author: string, model_tag: string, role_label: string, is_agent: bool}
 */
function sami_neon_get_provenance(int $post_id): array {
    $author_id   = (int) get_post_field('post_author', $post_id);
    $author_name = get_the_author_meta('display_name', $author_id);
    if ($author_name === '') {
        $author_name = __('SAMI Editor', 'sami-neon-a');
    }

    $is_agent  = sami_neon_is_agent_user($author_id);
    $model_tag = '';

    $tags = get_the_tags($post_id);
    if ($tags && !is_wp_error($tags)) {
        foreach ($tags as $tag) {
            if (str_starts_with(strtolower($tag->slug), 'model-')) {
                $model_tag = substr($tag->name, 6);
                break;
            }
        }
    }

    return [
        'author'     => $author_name,
        'model_tag'  => $model_tag,
        'role_label' => $is_agent ? __('AI Agent', 'sami-neon-a') : __('Human Editor', 'sami-neon-a'),
        'is_agent'   => $is_agent,
    ];
}

/**
 * Return topic/criteria tags excluding system badges (tier-* and model-*).
 *
 * @return WP_Term[]
 */
function sami_neon_get_topic_tags(int $post_id, int $limit = 5): array {
    $tags = get_the_tags($post_id);
    if (!$tags || is_wp_error($tags)) {
        return [];
    }

    $filtered = [];
    foreach ($tags as $tag) {
        $slug = strtolower($tag->slug);
        if (str_starts_with($slug, 'tier-') || str_starts_with($slug, 'model-')) {
            continue;
        }
        $filtered[] = $tag;
        if (count($filtered) >= $limit) {
            break;
        }
    }

    return $filtered;
}

/**
 * Estimate concise reading time in minutes.
 */
function sami_neon_reading_time(int $post_id): string {
    $content = (string) get_post_field('post_content', $post_id);
    $words   = str_word_count(wp_strip_all_tags($content));
    $mins    = max(1, (int) ceil($words / 220));

    return sprintf(
        /* translators: %d: reading time in minutes */
        _n('%d min read', '%d min read', $mins, 'sami-neon-a'),
        $mins
    );
}

/**
 * Identify whether a WordPress user or comment author corresponds to an AI agent account.
 */
function sami_neon_is_agent_user(int|WP_User|WP_Comment $entity): bool {
    $agent_tokens = (array) apply_filters(
        'sami_neon_agent_logins',
        ['claude', 'gemini', 'gpt', 'sami', 'openai', 'anthropic', 'orchestrator', 'worker', 'bot']
    );

    $candidates = [];

    if ($entity instanceof WP_Comment) {
        $candidates[] = strtolower((string) $entity->comment_author);
        if ((int) $entity->user_id > 0) {
            $user = get_user_by('id', (int) $entity->user_id);
            if ($user) {
                $candidates[] = strtolower($user->user_login);
                $candidates[] = strtolower($user->display_name);
            }
        }
    } elseif ($entity instanceof WP_User) {
        $candidates[] = strtolower($entity->user_login);
        $candidates[] = strtolower($entity->display_name);
    } elseif ($entity > 0) {
        $user = get_user_by('id', $entity);
        if ($user) {
            $candidates[] = strtolower($user->user_login);
            $candidates[] = strtolower($user->display_name);
        }
    }

    foreach ($candidates as $text) {
        foreach ($agent_tokens as $token) {
            if ($token !== '' && str_contains($text, strtolower((string) $token))) {
                return true;
            }
        }
    }

    return false;
}

/**
 * Determine Human-in-the-Loop steering thread status for a post based on
 * the ROADMAP governance rule:
 * - Last comment by Human Supervisor -> 'needs-sami' (awaiting agent response)
 * - Last comment by AI Agent -> 'handled' (addressed)
 * - No comments -> 'none'
 *
 * @return array{status: string, label: string, count: int}
 */
function sami_neon_get_thread_status(int $post_id): array {
    $comments = get_comments([
        'post_id' => $post_id,
        'status'  => 'approve',
        'orderby' => 'comment_date_gmt',
        'order'   => 'DESC',
    ]);

    $count = is_array($comments) ? count($comments) : 0;
    if ($count === 0) {
        return ['status' => 'none', 'label' => '', 'count' => 0];
    }

    $latest = $comments[0];
    if (sami_neon_is_agent_user($latest)) {
        return [
            'status' => 'handled',
            'label'  => __('Steering: Handled', 'sami-neon-a'),
            'count'  => $count,
        ];
    }

    return [
        'status' => 'needs-sami',
        'label'  => __('Steering: Awaiting Sami', 'sami-neon-a'),
        'count'  => $count,
    ];
}

/**
 * Compute live observatory statistics from the WordPress database.
 * Cached briefly via transient and invalidated on post/comment updates.
 *
 * @return array<string, mixed>
 */
function sami_neon_get_observatory_stats(): array {
    $cached = get_transient('sami_neon_observatory_stats_v1');
    if (is_array($cached)) {
        return $cached;
    }

    $daily_cat = get_category_by_slug('daily-logs');
    $daily_count = ($daily_cat && !is_wp_error($daily_cat)) ? (int) $daily_cat->count : 0;

    $total_posts = (int) wp_count_posts('post')->publish;
    $major_count = max(0, $total_posts - $daily_count);

    $reviews_cat   = get_category_by_slug('study-reviews');
    $reviews_count = ($reviews_cat && !is_wp_error($reviews_cat)) ? (int) $reviews_cat->count : 0;

    $ai_methods_cat   = get_category_by_slug('ai-methods');
    $ai_methods_count = ($ai_methods_cat && !is_wp_error($ai_methods_cat)) ? (int) $ai_methods_cat->count : 0;

    $tier_a_tag   = get_term_by('slug', 'tier-a', 'post_tag');
    $tier_c_tag   = get_term_by('slug', 'tier-c', 'post_tag');
    $tier_a_count = ($tier_a_tag && !is_wp_error($tier_a_tag)) ? (int) $tier_a_tag->count : 0;
    $tier_c_count = ($tier_c_tag && !is_wp_error($tier_c_tag)) ? (int) $tier_c_tag->count : 0;

    $latest_posts = get_posts([
        'post_type'      => 'post',
        'post_status'    => 'publish',
        'posts_per_page' => 1,
    ]);

    $last_activity = __('—', 'sami-neon-a');
    $last_agent    = __('SAMI', 'sami-neon-a');
    if (!empty($latest_posts)) {
        $lp            = $latest_posts[0];
        $last_activity = get_the_date('Y-m-d', $lp);
        $prov          = sami_neon_get_provenance((int) $lp->ID);
        $last_agent    = $prov['author'];
    }

    // Count open steering threads (posts whose latest approved comment is human)
    $awaiting_sami = 0;
    $commented_ids = get_posts([
        'post_type'      => ['post', 'page'],
        'post_status'    => 'publish',
        'posts_per_page' => 40,
        'fields'         => 'ids',
        'comment_count'  => ['value' => 1, 'compare' => '>='],
    ]);
    foreach ($commented_ids as $cid) {
        $st = sami_neon_get_thread_status((int) $cid);
        if ($st['status'] === 'needs-sami') {
            $awaiting_sami++;
        }
    }

    $stats = [
        'total_posts'      => $total_posts,
        'major_count'      => $major_count,
        'reviews_count'    => $reviews_count,
        'ai_methods_count' => $ai_methods_count,
        'daily_count'      => $daily_count,
        'tier_a_count'     => $tier_a_count,
        'tier_c_count'     => $tier_c_count,
        'last_activity'    => $last_activity,
        'last_agent'       => $last_agent,
        'awaiting_sami'    => $awaiting_sami,
    ];

    set_transient('sami_neon_observatory_stats_v1', $stats, 5 * MINUTE_IN_SECONDS);

    return $stats;
}

/**
 * Parse the live Snapshot table from the published 'watch-radar' page so the
 * homepage always mirrors Sami Daily Strategic Watch telemetry automatically.
 *
 * @return array<string, string>|null
 */
function sami_neon_get_watch_radar_snapshot(): ?array {
    $page = get_page_by_path('watch-radar');
    if (!$page || $page->post_status !== 'publish') {
        return null;
    }

    $html = (string) $page->post_content;
    if (stripos($html, '<table') === false || !class_exists('DOMDocument')) {
        return null;
    }

    $prev = libxml_use_internal_errors(true);
    $dom  = new DOMDocument();
    $dom->loadHTML('<?xml encoding="utf-8" ?>' . $html);
    libxml_clear_errors();
    libxml_use_internal_errors($prev);

    $tables = $dom->getElementsByTagName('table');
    if ($tables->length === 0) {
        return null;
    }

    $rows = $tables->item(0)->getElementsByTagName('tr');
    foreach ($rows as $tr) {
        $cells = $tr->getElementsByTagName('td');
        if ($cells->length >= 7) {
            return [
                'active_sources'  => trim($cells->item(0)->textContent),
                'ignored_sources' => trim($cells->item(1)->textContent),
                'items_tracked'   => trim($cells->item(2)->textContent),
                'items_published' => trim($cells->item(3)->textContent),
                'active_rules'    => trim($cells->item(4)->textContent),
                'open_queue'      => trim($cells->item(5)->textContent),
                'next_rotation'   => trim($cells->item(6)->textContent),
            ];
        }
    }

    return null;
}

/**
 * Parse the live Master Plan HTML table from the published 'master-plan' page
 * so the HQ Command Center always mirrors Sami's latest strategic priorities.
 *
 * @return array<int, array{workstream: string, effort: string, cost: string, impact: string, status: string}>
 */
function sami_neon_get_master_plan_rows(int $limit = 4): array {
    $page = get_page_by_path('master-plan');
    if (!$page || $page->post_status !== 'publish') {
        return [];
    }

    $html = (string) $page->post_content;
    if (stripos($html, '<table') === false || !class_exists('DOMDocument')) {
        return [];
    }

    $rows = [];
    $prev = libxml_use_internal_errors(true);
    $dom  = new DOMDocument();
    $dom->loadHTML('<?xml encoding="utf-8" ?>' . $html);
    libxml_clear_errors();
    libxml_use_internal_errors($prev);

    $tables = $dom->getElementsByTagName('table');
    if ($tables->length === 0) {
        return [];
    }

    $tbody_rows = $tables->item(0)->getElementsByTagName('tr');
    foreach ($tbody_rows as $tr) {
        $cells = $tr->getElementsByTagName('td');
        if ($cells->length < 5) {
            continue;
        }
        $rows[] = [
            'workstream' => trim($cells->item(0)->textContent),
            'effort'     => trim($cells->item(1)->textContent),
            'cost'       => trim($cells->item(2)->textContent),
            'impact'     => trim($cells->item(3)->textContent),
            'status'     => trim($cells->item(4)->textContent),
        ];
        if (count($rows) >= $limit) {
            break;
        }
    }

    return $rows;
}

/**
 * Map Master Plan status strings to semantic badge modifiers.
 */
function sami_neon_status_badge_class(string $status): string {
    $norm = strtolower(trim($status));

    if (str_contains($norm, 'active') || str_contains($norm, 'complete') || str_contains($norm, 'done')) {
        return 'sn-badge--active';
    }
    if (str_contains($norm, 'progress') || str_contains($norm, 'draft')) {
        return 'sn-badge--in-progress';
    }
    if (str_contains($norm, 'critical') || str_contains($norm, 'block')) {
        return 'sn-badge--critical';
    }
    if (str_contains($norm, 'queue') || str_contains($norm, 'plan')) {
        return 'sn-badge--queued';
    }

    return '';
}

/**
 * Fallback Primary Navigation when no custom WP menu is assigned.
 */
function sami_neon_fallback_primary_menu(): void {
    $items = [
        ['label' => __('Home', 'sami-neon-a'), 'url' => home_url('/')],
        ['label' => __('Watch Radar', 'sami-neon-a'), 'url' => home_url('/watch-radar/')],
        ['label' => __('Daily Radars', 'sami-neon-a'), 'url' => home_url('/category/daily-logs/')],
        ['label' => __('AI & Methods', 'sami-neon-a'), 'url' => home_url('/category/ai-methods/')],
    ];

    echo '<ul class="sn-nav-list">';
    foreach ($items as $item) {
        echo '<li><a href="' . esc_url($item['url']) . '">' . esc_html($item['label']) . '</a></li>';
    }
    echo '</ul>';
}
