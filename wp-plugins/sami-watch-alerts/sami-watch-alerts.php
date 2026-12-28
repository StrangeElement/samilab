<?php
/**
 * Plugin Name: Sami Watch Alerts & Protection
 * Description: Theme-independent unread notification bell (Reddit/Gmail style) for protected Strategic Watch alerts and accidental-deletion protection during theme/design iterations.
 * Version: 1.0.0
 * Author: samilab (Open Source — MIT License)
 * Requires PHP: 8.3
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

define('SAMI_WATCH_ALERTS_VERSION', '1.0.0');
define('SAMI_WATCH_ALERTS_URL', plugin_dir_url(__FILE__));
define('SAMI_WATCH_ALERTS_DIR', plugin_dir_path(__FILE__));

const SAMI_WATCH_READ_META_KEY      = '_sami_watch_read_ids';
const SAMI_WATCH_PROTECTED_META_KEY = '_sami_watch_protected';
const SAMI_WATCH_PROTECTED_CATS     = ['watch-alerts', 'daily-logs'];
const SAMI_WATCH_PROTECTED_TAG      = 'watch-protected';
const SAMI_WATCH_PROTECTED_PAGES    = ['watch-radar'];

/**
 * Determine whether a post or page is protected Strategic Watch content.
 */
function sami_watch_is_protected_post(int $post_id): bool {
    if ($post_id <= 0) {
        return false;
    }

    if (get_post_meta($post_id, SAMI_WATCH_PROTECTED_META_KEY, true) === '1') {
        return true;
    }

    $post = get_post($post_id);
    if (!$post instanceof WP_Post) {
        return false;
    }

    if ($post->post_type === 'page' && in_array($post->post_name, SAMI_WATCH_PROTECTED_PAGES, true)) {
        return true;
    }

    if ($post->post_type === 'post') {
        if (has_category(SAMI_WATCH_PROTECTED_CATS, $post)) {
            return true;
        }
        if (has_tag(SAMI_WATCH_PROTECTED_TAG, $post)) {
            return true;
        }
    }

    return false;
}

/**
 * Persist explicit protection metadata whenever a watch post or /watch-radar/ page is saved.
 */
function sami_watch_sync_protection_meta(int $post_id, WP_Post $post): void {
    if (wp_is_post_revision($post_id) || wp_is_post_autosave($post_id)) {
        return;
    }
    if (!in_array($post->post_type, ['post', 'page'], true)) {
        return;
    }
    if (sami_watch_is_protected_post($post_id)) {
        update_post_meta($post_id, SAMI_WATCH_PROTECTED_META_KEY, '1');
    }
}
add_action('save_post', 'sami_watch_sync_protection_meta', 20, 2);

/**
 * Display a clear "Protected · Watch" state pill in WP Admin post/page lists.
 *
 * @param array<string, string> $states
 * @return array<string, string>
 */
function sami_watch_display_post_states(array $states, WP_Post $post): array {
    if (sami_watch_is_protected_post((int) $post->ID)) {
        $states['sami_watch_protected'] = __('Protected · Watch', 'sami-watch-alerts');
    }
    return $states;
}
add_filter('display_post_states', 'sami_watch_display_post_states', 10, 2);

/**
 * Guard against accidental trashing or deletion of protected Watch content during design/theme work.
 * Administrators may override explicitly by appending ?sami_force_delete=1 in WP Admin.
 *
 * @param mixed $check
 * @return mixed
 */
function sami_watch_guard_deletion($check, WP_Post $post) {
    if (!sami_watch_is_protected_post((int) $post->ID)) {
        return $check;
    }

    $force = is_admin()
        && current_user_can('manage_options')
        && isset($_REQUEST['sami_force_delete'])
        && (string) wp_unslash($_REQUEST['sami_force_delete']) === '1';

    if ($force) {
        return $check;
    }

    // Returning a non-null truthy/false value short-circuits wp_trash_post / wp_delete_post safely.
    return false;
}
add_filter('pre_trash_post', 'sami_watch_guard_deletion', 10, 2);
add_filter('pre_delete_post', 'sami_watch_guard_deletion', 10, 2);

/**
 * Return the list of Watch Alert post IDs already read by a given user.
 *
 * @return int[]
 */
function sami_watch_get_read_ids(int $user_id): array {
    $raw = get_user_meta($user_id, SAMI_WATCH_READ_META_KEY, true);
    if (!is_array($raw)) {
        return [];
    }
    return array_values(array_unique(array_map('intval', $raw)));
}

/**
 * Mark one or more Watch Alert post IDs as read for a given user.
 *
 * @param int[] $post_ids
 * @return int[]
 */
function sami_watch_mark_ids_read(int $user_id, array $post_ids): array {
    $existing = sami_watch_get_read_ids($user_id);
    $merged   = array_values(array_unique(array_merge($existing, array_map('intval', $post_ids))));
    if (count($merged) > 500) {
        $merged = array_slice($merged, -500);
    }
    update_user_meta($user_id, SAMI_WATCH_READ_META_KEY, $merged);
    return $merged;
}

/**
 * Query recent published Watch Alerts (protected high-signal category).
 *
 * @return WP_Post[]
 */
function sami_watch_get_recent_alerts(int $limit = 15): array {
    $cat = get_category_by_slug('watch-alerts');
    if (!$cat || is_wp_error($cat)) {
        return [];
    }

    $posts = get_posts([
        'post_type'      => 'post',
        'post_status'    => 'publish',
        'cat'            => (int) $cat->term_id,
        'posts_per_page' => $limit,
        'orderby'        => 'date',
        'order'          => 'DESC',
    ]);

    return is_array($posts) ? $posts : [];
}

/**
 * Build the alert payload for a logged-in editor/admin.
 *
 * @return array{unread_count: int, alerts: array<int, array<string, mixed>>, radar_url: string}
 */
function sami_watch_build_alerts_payload(int $user_id): array {
    $read_map = array_flip(sami_watch_get_read_ids($user_id));
    $posts    = sami_watch_get_recent_alerts(15);
    $items    = [];
    $unread   = 0;

    foreach ($posts as $p) {
        $pid     = (int) $p->ID;
        $is_read = isset($read_map[$pid]);
        if (!$is_read) {
            $unread++;
        }
        $excerpt = has_excerpt($pid)
            ? wp_strip_all_tags((string) $p->post_excerpt)
            : wp_trim_words(wp_strip_all_tags((string) $p->post_content), 22, '…');

        $items[] = [
            'id'      => $pid,
            'title'   => html_entity_decode(get_the_title($pid), ENT_QUOTES, 'UTF-8'),
            'url'     => get_permalink($pid),
            'date'    => get_the_date('Y-m-d', $pid),
            'excerpt' => $excerpt,
            'is_read' => $is_read,
        ];
    }

    return [
        'unread_count' => $unread,
        'alerts'       => $items,
        'radar_url'    => home_url('/watch-radar/'),
    ];
}

/**
 * Auto-mark a Watch Alert as read when an editor/admin opens its single post page.
 */
function sami_watch_auto_mark_read_on_view(): void {
    if (!is_singular('post') || !current_user_can('edit_posts')) {
        return;
    }
    $post_id = (int) get_queried_object_id();
    if ($post_id > 0 && has_category('watch-alerts', $post_id)) {
        sami_watch_mark_ids_read(get_current_user_id(), [$post_id]);
    }
}
add_action('template_redirect', 'sami_watch_auto_mark_read_on_view');

/**
 * Register REST endpoints for the theme-independent notification bell.
 */
function sami_watch_register_rest_routes(): void {
    register_rest_route('sami-watch/v1', '/alerts', [
        'methods'             => 'GET',
        'permission_callback' => static fn(): bool => current_user_can('edit_posts'),
        'callback'            => static function (): WP_REST_Response {
            return new WP_REST_Response(sami_watch_build_alerts_payload(get_current_user_id()), 200);
        },
    ]);

    register_rest_route('sami-watch/v1', '/mark-read', [
        'methods'             => 'POST',
        'permission_callback' => static fn(): bool => current_user_can('edit_posts'),
        'callback'            => static function (WP_REST_Request $request): WP_REST_Response {
            $user_id = get_current_user_id();
            $all     = (bool) $request->get_param('all');
            $post_id = (int) $request->get_param('post_id');

            if ($all) {
                $ids = array_map(static fn(WP_Post $p): int => (int) $p->ID, sami_watch_get_recent_alerts(50));
                sami_watch_mark_ids_read($user_id, $ids);
            } elseif ($post_id > 0) {
                sami_watch_mark_ids_read($user_id, [$post_id]);
            }

            return new WP_REST_Response(sami_watch_build_alerts_payload($user_id), 200);
        },
    ]);
}
add_action('rest_api_init', 'sami_watch_register_rest_routes');

/**
 * Enqueue lightweight assets for logged-in editors/admins only (zero impact on public visitors).
 */
function sami_watch_enqueue_bell_assets(): void {
    if (is_admin() || !current_user_can('edit_posts')) {
        return;
    }

    wp_enqueue_style(
        'sami-watch-alerts-css',
        SAMI_WATCH_ALERTS_URL . 'assets/alerts.css',
        [],
        SAMI_WATCH_ALERTS_VERSION
    );

    wp_enqueue_script(
        'sami-watch-alerts-js',
        SAMI_WATCH_ALERTS_URL . 'assets/alerts.js',
        [],
        SAMI_WATCH_ALERTS_VERSION,
        ['in_footer' => true, 'strategy' => 'defer']
    );

    wp_localize_script('sami-watch-alerts-js', 'SamiWatchAlerts', [
        'restBase' => esc_url_raw(rest_url('sami-watch/v1')),
        'nonce'    => wp_create_nonce('wp_rest'),
        'initial'  => sami_watch_build_alerts_payload(get_current_user_id()),
    ]);
}
add_action('wp_enqueue_scripts', 'sami_watch_enqueue_bell_assets');

/**
 * Render the theme-independent notification bell container in wp_footer (editors/admins only).
 */
function sami_watch_render_bell_markup(): void {
    if (is_admin() || !current_user_can('edit_posts')) {
        return;
    }

    $data   = sami_watch_build_alerts_payload(get_current_user_id());
    $unread = (int) $data['unread_count'];
    $has    = $unread > 0;
    ?>
    <div id="swa-root" class="swa-root<?php echo $has ? ' swa-has-unread' : ''; ?>" data-unread="<?php echo esc_attr((string) $unread); ?>">
      <button
        type="button"
        id="swa-bell-btn"
        class="swa-bell-btn"
        aria-haspopup="dialog"
        aria-expanded="false"
        aria-controls="swa-panel"
        title="<?php esc_attr_e('Strategic Watch Alerts', 'sami-watch-alerts'); ?>"
      >
        <svg class="swa-bell-icon" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"></path>
          <path d="M13.73 21a2 2 0 0 1-3.46 0"></path>
        </svg>
        <span class="swa-bell-label"><?php esc_html_e('Watch', 'sami-watch-alerts'); ?></span>
        <span id="swa-badge" class="swa-badge" aria-live="polite"<?php echo $has ? '' : ' hidden'; ?>>
          <?php echo esc_html((string) $unread); ?>
        </span>
      </button>

      <section id="swa-panel" class="swa-panel" role="dialog" aria-label="<?php esc_attr_e('Strategic Watch Alerts', 'sami-watch-alerts'); ?>" hidden>
        <header class="swa-panel-head">
          <strong><?php esc_html_e('Strategic Watch Alerts', 'sami-watch-alerts'); ?></strong>
          <div class="swa-panel-actions">
            <button type="button" id="swa-mark-all" class="swa-link-btn"<?php echo $has ? '' : ' hidden'; ?>>
              <?php esc_html_e('Mark all read', 'sami-watch-alerts'); ?>
            </button>
            <a class="swa-link-btn" href="<?php echo esc_url($data['radar_url']); ?>">
              <?php esc_html_e('Watch Radar →', 'sami-watch-alerts'); ?>
            </a>
          </div>
        </header>
        <div id="swa-list" class="swa-list"></div>
      </section>
    </div>
    <?php
}
add_action('wp_footer', 'sami_watch_render_bell_markup', 90);
