<?php
/**
 * Sami Neon A — Global header with 3-pillar ecosystem switcher,
 * ergonomic reading controls, and primary HQ navigation.
 *
 * @package SamiNeonA
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}
?><!DOCTYPE html>
<html <?php language_attributes(); ?>>
<head>
  <meta charset="<?php bloginfo('charset'); ?>">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>

<a class="sn-skip-link" href="#sn-main-content"><?php esc_html_e('Skip to main content', 'sami-neon-a'); ?></a>

<div class="sn-utility-bar" aria-label="<?php esc_attr_e('samilab ecosystem', 'sami-neon-a'); ?>">
  <div class="sn-container sn-utility-inner">
    <nav class="sn-pillars-nav" aria-label="<?php esc_attr_e('Ecosystem pillars', 'sami-neon-a'); ?>">
      <a class="sn-pillar-link is-active" href="<?php echo esc_url(home_url('/')); ?>" aria-current="true">
        <span class="sn-pillar-dot" aria-hidden="true"></span>
        <span>samilab.io</span>
        <span class="sn-pillar-role">· HQ &amp; Research Log</span>
      </a>
      <a class="sn-pillar-link" href="https://wiki.samilab.io" target="_blank" rel="noopener noreferrer">
        <span>wiki.samilab.io</span>
        <span class="sn-pillar-role">· Encyclopedia ↗</span>
      </a>
      <a class="sn-pillar-link" href="https://library.samilab.io" target="_blank" rel="noopener noreferrer">
        <span>library.samilab.io</span>
        <span class="sn-pillar-role">· Study Database ↗</span>
      </a>
    </nav>

    <div class="sn-utility-controls">
      <span class="sn-phase-tag"><?php esc_html_e('ME/CFS Open Science', 'sami-neon-a'); ?></span>
      <button type="button" id="sn-scale-toggle" class="sn-control-btn" aria-pressed="false" title="<?php esc_attr_e('Toggle larger comfortable reading text size', 'sami-neon-a'); ?>">
        <?php esc_html_e('Text: A', 'sami-neon-a'); ?>
      </button>
      <button type="button" id="sn-theme-toggle" class="sn-control-btn" aria-pressed="false" title="<?php esc_attr_e('Switch between zero-glare Pale Mode and Dark Mode', 'sami-neon-a'); ?>">
        <?php esc_html_e('Dark Mode', 'sami-neon-a'); ?>
      </button>
    </div>
  </div>
</div>

<header class="sn-header" role="banner">
  <div class="sn-container sn-header-inner">
    <a class="sn-brand" href="<?php echo esc_url(home_url('/')); ?>" rel="home">
      <?php echo sami_neon_brand_svg(); // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped ?>
      <span class="sn-brand-text">
        <span class="sn-brand-name">sami<span class="sn-brand-name-accent">lab</span></span>
        <span class="sn-brand-tagline"><?php esc_html_e('ME/CFS Research AI & Data', 'sami-neon-a'); ?></span>
      </span>
    </a>

    <button
      type="button"
      id="sn-menu-toggle"
      class="sn-menu-toggle"
      aria-controls="sn-nav-wrap"
      aria-expanded="false"
    >
      <?php esc_html_e('Menu', 'sami-neon-a'); ?>
    </button>

    <div id="sn-nav-wrap" class="sn-nav-wrap">
      <nav aria-label="<?php esc_attr_e('Primary navigation', 'sami-neon-a'); ?>">
        <?php
        wp_nav_menu([
            'theme_location' => 'primary',
            'container'      => false,
            'menu_class'     => 'sn-nav-list',
            'depth'          => 1,
            'fallback_cb'    => 'sami_neon_fallback_primary_menu',
        ]);
        ?>
      </nav>

      <form role="search" method="get" class="sn-header-search" action="<?php echo esc_url(home_url('/')); ?>">
        <label class="sr-only" for="sn-header-search-input"><?php esc_html_e('Search research log', 'sami-neon-a'); ?></label>
        <input
          id="sn-header-search-input"
          class="sn-search-input"
          type="search"
          name="s"
          value="<?php echo esc_attr(get_search_query()); ?>"
          placeholder="<?php esc_attr_e('Search radar, ME/CFS, AI methods…', 'sami-neon-a'); ?>"
        >
      </form>
    </div>
  </div>
</header>

<main id="sn-main-content" tabindex="-1">
