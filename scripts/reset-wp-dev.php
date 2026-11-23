#!/usr/bin/env php
<?php
/**
 * Wipe all content (posts, pages, comments, categories, tags, nav menus)
 * on the local wordpress.test instance while keeping users, settings, themes, and plugins.
 * Usage: php scripts/reset-wp-dev.php
 */

if (PHP_SAPI !== 'cli') {
    fwrite(STDERR, "Error: This script must be run from CLI.\n");
    exit(1);
}

$wp_load = '/var/www/wordpress/wp-load.php';
if (!file_exists($wp_load)) {
    fwrite(STDERR, "Error: Could not find wp-load.php at {$wp_load}\n");
    exit(1);
}

// Suppress noisy PHP notices from themes/plugins during CLI bootstrap
define('WP_USE_THEMES', false);
require_once $wp_load;
require_once ABSPATH . 'wp-admin/includes/taxonomy.php';

// Strict safety guard: never run outside local wordpress.test
$home_url = home_url();
$env_type = function_exists('wp_get_environment_type') ? wp_get_environment_type() : '';
if (strpos($home_url, 'wordpress.test') === false && $env_type !== 'local') {
    fwrite(STDERR, "ABORTED: Safety guard triggered. Target ({$home_url}) is not local wordpress.test.\n");
    exit(1);
}

echo "Cleaning content on {$home_url}...\n";

// 1. Delete all posts and pages (including drafts and trash)
$post_ids = get_posts([
    'post_type'   => ['post', 'page'],
    'post_status' => 'any',
    'numberposts' => -1,
    'fields'      => 'ids',
]);
foreach ($post_ids as $pid) {
    wp_delete_post($pid, true);
}

// 2. Delete all comments
$comment_ids = get_comments(['status' => 'all', 'fields' => 'ids']);
foreach ($comment_ids as $cid) {
    wp_delete_comment($cid, true);
}

// 3. Delete all categories except the default one
$default_cat = (int) get_option('default_category', 1);
$categories  = get_terms(['taxonomy' => 'category', 'hide_empty' => false]);
$cat_deleted = 0;
if (!is_wp_error($categories)) {
    foreach ($categories as $cat) {
        if ((int) $cat->term_id !== $default_cat) {
            wp_delete_term($cat->term_id, 'category');
            $cat_deleted++;
        }
    }
}

// 4. Delete all tags
$tags        = get_terms(['taxonomy' => 'post_tag', 'hide_empty' => false]);
$tag_deleted = 0;
if (!is_wp_error($tags)) {
    foreach ($tags as $tag) {
        wp_delete_term($tag->term_id, 'post_tag');
        $tag_deleted++;
    }
}

// 5. Delete all navigation menus and clear menu locations
$menus        = wp_get_nav_menus();
$menu_deleted = 0;
if (!is_wp_error($menus)) {
    foreach ($menus as $menu) {
        wp_delete_nav_menu($menu->term_id);
        $menu_deleted++;
    }
}
set_theme_mod('nav_menu_locations', []);

echo "Done! Removed " . count($post_ids) . " posts/pages, " . count($comment_ids)
    . " comments, {$cat_deleted} categories, {$tag_deleted} tags, and {$menu_deleted} menus.\n";