<?php
/**
 * Template part: Compact operational telemetry row for Daily Logs.
 * Keeps routine autonomous cycle logs scannable without cluttering major analyses.
 *
 * @package SamiNeonA
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

$post_id   = get_the_ID();
$prov      = sami_neon_get_provenance($post_id);
$can_steer = current_user_can('edit_posts');
$thread    = $can_steer ? sami_neon_get_thread_status($post_id) : ['status' => 'none', 'label' => '', 'count' => 0];
?>
<article id="post-<?php echo esc_attr((string) $post_id); ?>" class="sn-log-row">
  <time class="sn-log-date" datetime="<?php echo esc_attr(get_the_date('c', $post_id)); ?>">
    <?php echo esc_html(get_the_date('Y-m-d', $post_id)); ?>
  </time>

  <div>
    <h3 class="sn-log-title">
      <a href="<?php the_permalink(); ?>"><?php the_title(); ?></a>
    </h3>
    <p class="sn-log-summary">
      <?php echo esc_html(wp_strip_all_tags(get_the_excerpt($post_id))); ?>
    </p>
  </div>

  <div class="sn-log-meta">
    <span class="sn-badge"><?php echo esc_html($prov['author']); ?></span>
    <?php if ($prov['model_tag'] !== '') : ?>
      <span class="sn-badge sn-badge--model"><?php echo esc_html($prov['model_tag']); ?></span>
    <?php endif; ?>
    <?php if ($can_steer && $thread['status'] !== 'none') : ?>
      <a class="sn-badge sn-badge--<?php echo esc_attr($thread['status']); ?>" href="<?php echo esc_url(get_permalink($post_id) . '#sn-governance'); ?>">
        <?php echo esc_html($thread['label']); ?>
      </a>
    <?php endif; ?>
  </div>
</article>
