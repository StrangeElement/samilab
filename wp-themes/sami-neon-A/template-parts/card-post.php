<?php
/**
 * Template part: Structured research publication card.
 * Supports normal grid card and featured lead card variants.
 *
 * @package SamiNeonA
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

$post_id    = get_the_ID();
$is_lead    = !empty($args['is_lead']);
$categories = get_the_category($post_id);
$primary_cat = !empty($categories) ? $categories[0] : null;
$tier       = sami_neon_get_tier_meta($post_id);
$prov       = sami_neon_get_provenance($post_id);
$topics     = sami_neon_get_topic_tags($post_id, $is_lead ? 5 : 3);
$read_time  = sami_neon_reading_time($post_id);
$can_steer  = current_user_can('edit_posts');
$thread     = $can_steer ? sami_neon_get_thread_status($post_id) : ['status' => 'none', 'label' => '', 'count' => 0];
?>
<article id="post-<?php echo esc_attr((string) $post_id); ?>" <?php post_class($is_lead ? 'sn-lead-card' : 'sn-card'); ?>>
  <div>
    <div class="sn-card-meta-top">
      <div class="sn-badge-row">
        <?php if ($is_lead) : ?>
          <span class="sn-badge sn-badge--teal"><?php esc_html_e('Latest Major Update', 'sami-neon-a'); ?></span>
        <?php endif; ?>

        <?php if ($primary_cat) : ?>
          <a class="sn-badge sn-badge--category" href="<?php echo esc_url(get_category_link($primary_cat->term_id)); ?>">
            <?php echo esc_html($primary_cat->name); ?>
          </a>
        <?php endif; ?>

        <?php if ($tier) : ?>
          <a
            class="sn-badge <?php echo esc_attr($tier['class']); ?>"
            href="<?php echo esc_url(get_tag_link(get_term_by('slug', $tier['slug'], 'post_tag'))); ?>"
            title="<?php echo esc_attr($tier['description']); ?>"
          >
            <?php echo esc_html($tier['label']); ?>
          </a>
        <?php endif; ?>

        <?php if ($can_steer && $thread['status'] !== 'none') : ?>
          <a
            class="sn-badge sn-badge--<?php echo esc_attr($thread['status']); ?>"
            href="<?php echo esc_url(get_permalink($post_id) . '#sn-governance'); ?>"
          >
            <?php echo esc_html($thread['label']); ?>
          </a>
        <?php endif; ?>
      </div>

      <time class="sn-card-date" datetime="<?php echo esc_attr(get_the_date('c', $post_id)); ?>">
        <?php echo esc_html(get_the_date('Y-m-d', $post_id)); ?>
      </time>
    </div>

    <h3 class="<?php echo $is_lead ? 'sn-lead-title' : 'sn-card-title'; ?>">
      <a href="<?php the_permalink(); ?>"><?php the_title(); ?></a>
    </h3>

    <p class="<?php echo $is_lead ? 'sn-lead-excerpt' : 'sn-card-excerpt'; ?>">
      <?php echo esc_html(wp_strip_all_tags(get_the_excerpt($post_id))); ?>
    </p>
  </div>

  <div class="sn-card-footer">
    <div class="sn-badge-row">
      <?php foreach ($topics as $tag) : ?>
        <a class="sn-tag-pill" href="<?php echo esc_url(get_tag_link($tag->term_id)); ?>">
          <?php echo esc_html($tag->name); ?>
        </a>
      <?php endforeach; ?>
    </div>

    <div class="sn-provenance-inline">
      <span><?php echo esc_html($prov['author']); ?></span>
      <?php if ($prov['model_tag'] !== '') : ?>
        <span class="sn-badge sn-badge--model"><?php echo esc_html($prov['model_tag']); ?></span>
      <?php endif; ?>
      <span aria-hidden="true">·</span>
      <span><?php echo esc_html($read_time); ?></span>
    </div>
  </div>
</article>
