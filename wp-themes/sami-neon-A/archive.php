<?php
/**
 * Sami Neon A — Archive Template (Categories, Tags, Authors, Dates).
 * Automatically uses the Compact Operational Timeline for Daily Logs and
 * offers quick Tier A/B/C rigor filtering on research categories.
 *
 * @package SamiNeonA
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

get_header();

$is_daily_logs = is_category('daily-logs');
$active_tier   = isset($_GET['tier']) ? sanitize_key((string) wp_unslash($_GET['tier'])) : '';
$queried_obj   = get_queried_object();
$total_found   = (int) $GLOBALS['wp_query']->found_posts;
?>
<section class="sn-section">
  <div class="sn-container">
    <nav class="sn-breadcrumb" aria-label="<?php esc_attr_e('Breadcrumb', 'sami-neon-a'); ?>">
      <a href="<?php echo esc_url(home_url('/')); ?>"><?php esc_html_e('HQ', 'sami-neon-a'); ?></a>
      <span aria-hidden="true">/</span>
      <span aria-current="page"><?php echo esc_html(wp_strip_all_tags(get_the_archive_title())); ?></span>
    </nav>

    <header class="sn-archive-header">
      <div class="sn-badge-row">
        <span class="sn-badge sn-badge--teal">
          <?php
          echo esc_html(
              sprintf(
                  /* translators: %d: number of matching entries */
                  _n('%d Entry', '%d Entries', $total_found, 'sami-neon-a'),
                  $total_found
              )
          );
          ?>
        </span>
        <?php if ($is_daily_logs) : ?>
          <span class="sn-badge"><?php esc_html_e('Operational Telemetry Stream', 'sami-neon-a'); ?></span>
        <?php endif; ?>
      </div>

      <h1 class="sn-archive-title"><?php echo esc_html(wp_strip_all_tags(get_the_archive_title())); ?></h1>

      <?php
      $desc = get_the_archive_description();
      if ($desc) :
          ?>
        <div class="sn-archive-desc"><?php echo wp_kses_post($desc); ?></div>
      <?php endif; ?>

      <?php if (is_category() && !$is_daily_logs && $queried_obj instanceof WP_Term) : ?>
        <?php $base_cat_url = get_category_link($queried_obj->term_id); ?>
        <div class="sn-stream-tabs" style="margin-top: 1rem;" role="navigation" aria-label="<?php esc_attr_e('Filter by methodological tier', 'sami-neon-a'); ?>">
          <a class="sn-stream-tab<?php echo $active_tier === '' ? ' is-active' : ''; ?>" href="<?php echo esc_url($base_cat_url); ?>">
            <?php esc_html_e('All Rigor Tiers', 'sami-neon-a'); ?>
          </a>
          <a class="sn-stream-tab<?php echo $active_tier === 'tier-a' ? ' is-active' : ''; ?>" href="<?php echo esc_url(add_query_arg('tier', 'tier-a', $base_cat_url)); ?>">
            <?php esc_html_e('Tier A · High Rigor', 'sami-neon-a'); ?>
          </a>
          <a class="sn-stream-tab<?php echo $active_tier === 'tier-b' ? ' is-active' : ''; ?>" href="<?php echo esc_url(add_query_arg('tier', 'tier-b', $base_cat_url)); ?>">
            <?php esc_html_e('Tier B · Provisional', 'sami-neon-a'); ?>
          </a>
          <a class="sn-stream-tab<?php echo $active_tier === 'tier-c' ? ' is-active' : ''; ?>" href="<?php echo esc_url(add_query_arg('tier', 'tier-c', $base_cat_url)); ?>">
            <?php esc_html_e('Tier C · Low Rigor', 'sami-neon-a'); ?>
          </a>
        </div>
      <?php endif; ?>
    </header>

    <?php if (have_posts()) : ?>
      <?php if ($is_daily_logs) : ?>
        <div class="sn-log-list">
          <?php
          while (have_posts()) :
              the_post();
              get_template_part('template-parts/row-daily-log');
          endwhile;
          ?>
        </div>
      <?php else : ?>
        <div class="sn-card-grid">
          <?php
          while (have_posts()) :
              the_post();
              get_template_part('template-parts/card-post', null, ['is_lead' => false]);
          endwhile;
          ?>
        </div>
      <?php endif; ?>

      <div class="sn-pagination">
        <?php
        the_posts_pagination([
            'mid_size'  => 2,
            'prev_text' => __('← Previous', 'sami-neon-a'),
            'next_text' => __('Next →', 'sami-neon-a'),
        ]);
        ?>
      </div>
    <?php else : ?>
      <div class="sn-archive-header">
        <h2><?php esc_html_e('No matching entries found.', 'sami-neon-a'); ?></h2>
        <p class="sn-archive-desc">
          <a href="<?php echo esc_url(home_url('/')); ?>"><?php esc_html_e('Return to samilab HQ →', 'sami-neon-a'); ?></a>
        </p>
      </div>
    <?php endif; ?>
  </div>
</section>
<?php
get_footer();
