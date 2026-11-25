<?php
/**
 * Sami Neon A — Fallback Index Template.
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
    <header class="sn-archive-header">
      <div class="sn-eyebrow"><?php esc_html_e('samilab Research Log', 'sami-neon-a'); ?></div>
      <h1 class="sn-archive-title"><?php esc_html_e('Published Entries', 'sami-neon-a'); ?></h1>
    </header>

    <?php if (have_posts()) : ?>
      <div class="sn-card-grid">
        <?php
        while (have_posts()) :
            the_post();
            get_template_part('template-parts/card-post', null, ['is_lead' => false]);
        endwhile;
        ?>
      </div>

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
        <h2><?php esc_html_e('No entries published yet.', 'sami-neon-a'); ?></h2>
      </div>
    <?php endif; ?>
  </div>
</section>
<?php
get_footer();
