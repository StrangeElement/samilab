<?php
/**
 * Sami Neon A — Theme bootstrap and core hooks.
 *
 * @package SamiNeonA
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

define('SAMI_NEON_VERSION', '1.0.0');
define('SAMI_NEON_DIR', get_template_directory());
define('SAMI_NEON_URI', get_template_directory_uri());

require_once SAMI_NEON_DIR . '/inc/helpers.php';
require_once SAMI_NEON_DIR . '/inc/toc.php';

/**
 * Register theme supports and navigation menu locations.
 */
function sami_neon_setup(): void {
    add_theme_support('title-tag');
    add_theme_support('post-thumbnails');
    add_theme_support('automatic-feed-links');
    add_theme_support('responsive-embeds');
    add_theme_support(
        'html5',
        ['search-form', 'comment-form', 'comment-list', 'gallery', 'caption', 'style', 'script', 'navigation-widgets']
    );

    register_nav_menus([
        'primary' => __('Primary Navigation', 'sami-neon-a'),
        'footer'  => __('Footer Navigation', 'sami-neon-a'),
    ]);
}
add_action('after_setup_theme', 'sami_neon_setup');

/**
 * Enqueue theme stylesheet and tiny progressive enhancement script.
 * Zero external font CDNs, zero third-party trackers.
 */
function sami_neon_enqueue_assets(): void {
    $style_path = SAMI_NEON_DIR . '/style.css';
    $style_ver  = file_exists($style_path) ? (string) filemtime($style_path) : SAMI_NEON_VERSION;

    wp_enqueue_style('sami-neon-style', get_stylesheet_uri(), [], $style_ver);

    $js_path = SAMI_NEON_DIR . '/assets/js/sami-neon.js';
    $js_ver  = file_exists($js_path) ? (string) filemtime($js_path) : SAMI_NEON_VERSION;

    wp_enqueue_script(
        'sami-neon-script',
        SAMI_NEON_URI . '/assets/js/sami-neon.js',
        [],
        $js_ver,
        [
            'in_footer' => true,
            'strategy'  => 'defer',
        ]
    );
}
add_action('wp_enqueue_scripts', 'sami_neon_enqueue_assets');

/**
 * Output anti-flash inline bootstrap script in <head> before first paint.
 * Applies persisted color theme (light/dark) and ME/CFS reading comfort scale.
 */
function sami_neon_anti_flash_head(): void {
    ?>
    <script>
    (function(){
      try {
        var root = document.documentElement;
        var savedTheme = localStorage.getItem('sami-neon-theme');
        if (savedTheme === 'dark' || savedTheme === 'light') {
          root.setAttribute('data-theme', savedTheme);
        } else if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
          root.setAttribute('data-theme', 'dark');
        }
        var savedScale = localStorage.getItem('sami-neon-scale');
        if (savedScale === 'large') {
          root.setAttribute('data-scale', 'large');
        }
      } catch (e) {}
    })();
    </script>
    <?php
}
add_action('wp_head', 'sami_neon_anti_flash_head', 1);

/**
 * Configure homepage Research Log query:
 * - Default view shows Major Updates (excludes 'daily-logs' so operational telemetry
 *   never drowns out Study Reviews, Syntheses, Briefs, and Media Watch).
 * - Passing ?stream=<slug> switches cleanly to any stream (including 1-click daily-logs)
 *   while preserving exact WordPress native pagination.
 */
function sami_neon_filter_home_stream(WP_Query $query): void {
    if (is_admin() || !$query->is_main_query()) {
        return;
    }

    if ($query->is_home()) {
        $stream = sami_neon_get_stream_slug();

        if ($stream === 'major') {
            $daily_cat = get_category_by_slug('daily-logs');
            if ($daily_cat && !is_wp_error($daily_cat)) {
                $query->set('category__not_in', [(int) $daily_cat->term_id]);
            }
            $query->set('posts_per_page', 11); // 1 featured lead + 10 structured cards on page 1
        } elseif ($stream === 'daily-logs') {
            $query->set('category_name', 'daily-logs');
            $query->set('posts_per_page', 20);
        } elseif ($stream !== 'all') {
            $cat = get_category_by_slug($stream);
            if ($cat && !is_wp_error($cat)) {
                $query->set('category_name', $cat->slug);
                $query->set('posts_per_page', 12);
            }
        }
    }

    // Optional tier filter on category archives (?tier=tier-a|tier-b|tier-c)
    if ($query->is_category() && isset($_GET['tier'])) {
        $tier = sanitize_key((string) wp_unslash($_GET['tier']));
        if (in_array($tier, ['tier-a', 'tier-b', 'tier-c'], true)) {
            $query->set('tag', $tier);
        }
    }
}
add_action('pre_get_posts', 'sami_neon_filter_home_stream');

/**
 * Invalidate cached observatory stats whenever posts or comments change.
 */
function sami_neon_flush_stats_cache(): void {
    delete_transient('sami_neon_observatory_stats_v1');
}
add_action('save_post', 'sami_neon_flush_stats_cache');
add_action('deleted_post', 'sami_neon_flush_stats_cache');
add_action('wp_insert_comment', 'sami_neon_flush_stats_cache');
add_action('edit_comment', 'sami_neon_flush_stats_cache');

/**
 * Keep excerpts concise and signal-focused.
 */
function sami_neon_excerpt_length(int $length): int {
    return 28;
}
add_filter('excerpt_length', 'sami_neon_excerpt_length');

function sami_neon_excerpt_more(string $more): string {
    return '…';
}
add_filter('excerpt_more', 'sami_neon_excerpt_more');

/**
 * Wrap prose tables in a horizontal scroll container so wide scientific
 * comparison matrices never break mobile or narrow viewports.
 */
function sami_neon_wrap_tables(string $content): string {
    if (stripos($content, '<table') === false) {
        return $content;
    }

    return (string) preg_replace(
        '/(<table\b[^>]*>.*?<\/table>)/is',
        '<div class="sn-table-wrap">$1</div>',
        $content
    );
}
add_filter('the_content', 'sami_neon_wrap_tables', 25);

/**
 * Allow safe inline SVG figures (e.g. code-generated Pale Edition scientific charts)
 * when published by Editor-level AI agent accounts via REST API or WP Admin.
 */
function sami_neon_allow_svg_in_content(array $tags, string $context): array {
    if ($context !== 'post') {
        return $tags;
    }

    $tags['svg'] = [
        'xmlns'           => true,
        'viewbox'         => true,
        'width'           => true,
        'height'          => true,
        'role'            => true,
        'aria-label'      => true,
        'aria-labelledby' => true,
        'class'           => true,
    ];
    $tags['title'] = ['id' => true];
    $tags['desc']  = ['id' => true];
    $tags['g']     = ['fill' => true, 'stroke' => true, 'stroke-width' => true, 'transform' => true, 'class' => true];
    $tags['rect']  = ['x' => true, 'y' => true, 'width' => true, 'height' => true, 'rx' => true, 'ry' => true, 'fill' => true, 'stroke' => true, 'stroke-width' => true];
    $tags['line']  = ['x1' => true, 'y1' => true, 'x2' => true, 'y2' => true, 'stroke' => true, 'stroke-width' => true, 'stroke-dasharray' => true];
    $tags['circle'] = ['cx' => true, 'cy' => true, 'r' => true, 'fill' => true, 'stroke' => true, 'stroke-width' => true];
    $tags['path']  = ['d' => true, 'fill' => true, 'stroke' => true, 'stroke-width' => true, 'stroke-linecap' => true, 'stroke-linejoin' => true];
    $tags['text']  = ['x' => true, 'y' => true, 'fill' => true, 'font-size' => true, 'font-family' => true, 'font-weight' => true, 'text-anchor' => true];

    return $tags;
}
add_filter('wp_kses_allowed_html', 'sami_neon_allow_svg_in_content', 10, 2);
