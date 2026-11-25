<?php
/**
 * Sami Neon A — 404 Not Found Recovery Template.
 *
 * @package SamiNeonA
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

get_header();
?>
<section class="sn-section">
  <div class="sn-container">
    <div class="sn-archive-header" style="max-width: 44rem;">
      <div class="sn-eyebrow"><?php esc_html_e('HTTP 404 · Entry Not Found', 'sami-neon-a'); ?></div>
      <h1 class="sn-archive-title"><?php esc_html_e('The requested research page could not be located.', 'sami-neon-a'); ?></h1>
      <p class="sn-archive-desc" style="margin-bottom: 1.25rem;">
        <?php esc_html_e('The entry may have been archived, renamed during a Master Plan update, or moved to the Wiki or Library.', 'sami-neon-a'); ?>
      </p>

      <form role="search" method="get" action="<?php echo esc_url(home_url('/')); ?>" style="display: flex; gap: 0.5rem; margin-bottom: 1.25rem;">
        <label class="sr-only" for="sn-404-search"><?php esc_html_e('Search samilab', 'sami-neon-a'); ?></label>
        <input
          id="sn-404-search"
          class="sn-search-input"
          style="flex: 1; width: auto;"
          type="search"
          name="s"
          placeholder="<?php esc_attr_e('Search study reviews, hypotheses, logs…', 'sami-neon-a'); ?>"
        >
        <button type="submit" class="sn-btn sn-btn--primary"><?php esc_html_e('Search', 'sami-neon-a'); ?></button>
      </form>

      <div class="sn-hq-actions">
        <a class="sn-btn" href="<?php echo esc_url(home_url('/')); ?>"><?php esc_html_e('Return to HQ', 'sami-neon-a'); ?></a>
        <a class="sn-btn" href="<?php echo esc_url(home_url('/master-plan/')); ?>"><?php esc_html_e('Master Plan', 'sami-neon-a'); ?></a>
        <a class="sn-btn" href="<?php echo esc_url(home_url('/category/study-reviews/')); ?>"><?php esc_html_e('Study Reviews', 'sami-neon-a'); ?></a>
        <a class="sn-btn" href="<?php echo esc_url(home_url('/category/daily-logs/')); ?>"><?php esc_html_e('Daily Logs', 'sami-neon-a'); ?></a>
      </div>
    </div>
  </div>
</section>
<?php
get_footer();
