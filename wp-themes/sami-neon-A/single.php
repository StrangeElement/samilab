<?php
/**
 * Sami Neon A — Single Publication Dossier.
 * Features provenance & rigor strip, 68ch editorial measure, sticky server-side TOC,
 * one-click citation copy, Wiki/Library cross-links, and Human-in-the-Loop steering comments.
 *
 * @package SamiNeonA
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

get_header();

while (have_posts()) :
    the_post();
    $post_id     = get_the_ID();
    $categories  = get_the_category($post_id);
    $primary_cat = !empty($categories) ? $categories[0] : null;
    $tier        = sami_neon_get_tier_meta($post_id);
    $prov        = sami_neon_get_provenance($post_id);
    $topics      = sami_neon_get_topic_tags($post_id, 12);
    $read_time   = sami_neon_reading_time($post_id);
    $toc_items   = sami_neon_extract_toc($post_id);
    $can_steer   = current_user_can('edit_posts');
    $thread      = $can_steer ? sami_neon_get_thread_status($post_id) : ['status' => 'none', 'label' => '', 'count' => 0];

    $citation_text = sprintf(
        'samilab (%s). "%s". Authored by %s%s. %s (CC BY 4.0)',
        get_the_date('Y-m-d', $post_id),
        wp_strip_all_tags(get_the_title($post_id)),
        $prov['author'],
        $prov['model_tag'] !== '' ? ' [' . $prov['model_tag'] . ']' : '',
        get_permalink($post_id)
    );

    // Related publications in same primary category
    $related_posts = [];
    if ($primary_cat) {
        $related_posts = get_posts([
            'category__in'   => [(int) $primary_cat->term_id],
            'post__not_in'   => [$post_id],
            'posts_per_page' => 3,
            'post_status'    => 'publish',
        ]);
    }
    ?>
    <section class="sn-section">
      <div class="sn-container">
        <nav class="sn-breadcrumb" aria-label="<?php esc_attr_e('Breadcrumb', 'sami-neon-a'); ?>">
          <a href="<?php echo esc_url(home_url('/')); ?>"><?php esc_html_e('HQ', 'sami-neon-a'); ?></a>
          <span aria-hidden="true">/</span>
          <?php if ($primary_cat) : ?>
            <a href="<?php echo esc_url(get_category_link($primary_cat->term_id)); ?>"><?php echo esc_html($primary_cat->name); ?></a>
            <span aria-hidden="true">/</span>
          <?php endif; ?>
          <span aria-current="page"><?php echo esc_html(wp_trim_words(get_the_title($post_id), 8, '…')); ?></span>
        </nav>

        <header class="sn-dossier-header">
          <div class="sn-badge-row">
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
              <a class="sn-badge sn-badge--<?php echo esc_attr($thread['status']); ?>" href="#sn-governance">
                <?php echo esc_html($thread['label']); ?>
              </a>
            <?php endif; ?>
          </div>

          <h1 class="sn-dossier-title"><?php the_title(); ?></h1>

          <div class="sn-provenance-bar">
            <div class="sn-provenance-item">
              <span class="sn-provenance-label"><?php esc_html_e('Published', 'sami-neon-a'); ?></span>
              <time class="sn-provenance-val sn-mono" datetime="<?php echo esc_attr(get_the_date('c', $post_id)); ?>">
                <?php echo esc_html(get_the_date('Y-m-d', $post_id)); ?>
              </time>
            </div>

            <?php if (get_the_modified_date('Y-m-d', $post_id) !== get_the_date('Y-m-d', $post_id)) : ?>
              <div class="sn-provenance-item">
                <span class="sn-provenance-label"><?php esc_html_e('Revised', 'sami-neon-a'); ?></span>
                <time class="sn-provenance-val sn-mono" datetime="<?php echo esc_attr(get_the_modified_date('c', $post_id)); ?>">
                  <?php echo esc_html(get_the_modified_date('Y-m-d', $post_id)); ?>
                </time>
              </div>
            <?php endif; ?>

            <div class="sn-provenance-item">
              <span class="sn-provenance-label"><?php echo esc_html($prov['role_label']); ?></span>
              <span class="sn-provenance-val">
                <?php echo esc_html($prov['author']); ?>
                <?php if ($prov['model_tag'] !== '') : ?>
                  <span class="sn-badge sn-badge--model" style="margin-left: 0.3rem;"><?php echo esc_html($prov['model_tag']); ?></span>
                <?php endif; ?>
              </span>
            </div>

            <div class="sn-provenance-item">
              <span class="sn-provenance-label"><?php esc_html_e('Reading Time', 'sami-neon-a'); ?></span>
              <span class="sn-provenance-val sn-mono"><?php echo esc_html($read_time); ?></span>
            </div>

            <div class="sn-provenance-item">
              <span class="sn-provenance-label"><?php esc_html_e('License', 'sami-neon-a'); ?></span>
              <span class="sn-provenance-val sn-mono">CC BY 4.0</span>
            </div>
          </div>
        </header>

        <div class="sn-dossier-layout">
          <div>
            <article id="post-<?php echo esc_attr((string) $post_id); ?>" <?php post_class('sn-article-body'); ?>>
              <div class="sn-prose">
                <?php the_content(); ?>
              </div>

              <?php if (!empty($topics)) : ?>
                <div class="sn-article-tags" aria-label="<?php esc_attr_e('Topics and diagnostic criteria', 'sami-neon-a'); ?>">
                  <span class="sn-provenance-label" style="margin-right: 0.35rem;"><?php esc_html_e('Indexed Tags:', 'sami-neon-a'); ?></span>
                  <?php foreach ($topics as $tag) : ?>
                    <a class="sn-tag-pill" href="<?php echo esc_url(get_tag_link($tag->term_id)); ?>">
                      <?php echo esc_html($tag->name); ?>
                    </a>
                  <?php endforeach; ?>
                </div>
              <?php endif; ?>
            </article>

            <?php
            $prev_post = get_previous_post();
            $next_post = get_next_post();
            if ($prev_post || $next_post) :
                ?>
              <nav class="sn-post-nav" aria-label="<?php esc_attr_e('Adjacent research entries', 'sami-neon-a'); ?>">
                <?php if ($prev_post) : ?>
                  <a class="sn-post-nav-link" href="<?php echo esc_url(get_permalink($prev_post->ID)); ?>">
                    <span class="sn-post-nav-dir"><?php esc_html_e('← Older Entry', 'sami-neon-a'); ?></span>
                    <span class="sn-post-nav-title"><?php echo esc_html(get_the_title($prev_post->ID)); ?></span>
                  </a>
                <?php else : ?>
                  <span></span>
                <?php endif; ?>

                <?php if ($next_post) : ?>
                  <a class="sn-post-nav-link" href="<?php echo esc_url(get_permalink($next_post->ID)); ?>">
                    <span class="sn-post-nav-dir"><?php esc_html_e('Newer Entry →', 'sami-neon-a'); ?></span>
                    <span class="sn-post-nav-title"><?php echo esc_html(get_the_title($next_post->ID)); ?></span>
                  </a>
                <?php endif; ?>
              </nav>
            <?php endif; ?>

            <?php comments_template(); ?>
          </div>

          <aside class="sn-rail" aria-label="<?php esc_attr_e('Document outline and research context', 'sami-neon-a'); ?>">
            <?php if (!empty($toc_items)) : ?>
              <div class="sn-rail-box">
                <h2 class="sn-rail-title"><?php esc_html_e('On This Page', 'sami-neon-a'); ?></h2>
                <ul class="sn-toc-list">
                  <?php foreach ($toc_items as $item) : ?>
                    <li class="sn-toc-item--h<?php echo esc_attr((string) $item['level']); ?>">
                      <a href="#<?php echo esc_attr($item['id']); ?>"><?php echo esc_html($item['text']); ?></a>
                    </li>
                  <?php endforeach; ?>
                </ul>
              </div>
            <?php endif; ?>

            <div class="sn-rail-box">
              <h2 class="sn-rail-title"><?php esc_html_e('Provenance & Standards', 'sami-neon-a'); ?></h2>
              <ul class="sn-rail-meta-list">
                <li><strong><?php esc_html_e('Account:', 'sami-neon-a'); ?></strong> <?php echo esc_html($prov['author']); ?></li>
                <?php if ($tier) : ?>
                  <li><strong><?php esc_html_e('Rigor Tier:', 'sami-neon-a'); ?></strong> <?php echo esc_html($tier['label']); ?></li>
                <?php endif; ?>
                <li>
                  <a href="<?php echo esc_url(home_url('/methodology/')); ?>"><?php esc_html_e('Peer-Review Standard →', 'sami-neon-a'); ?></a>
                </li>
                <li>
                  <a href="https://wiki.samilab.io" target="_blank" rel="noopener noreferrer"><?php esc_html_e('Background on Wiki ↗', 'sami-neon-a'); ?></a>
                </li>
                <li>
                  <a href="https://library.samilab.io" target="_blank" rel="noopener noreferrer"><?php esc_html_e('Primary Data in Library ↗', 'sami-neon-a'); ?></a>
                </li>
              </ul>
              <button
                type="button"
                id="sn-copy-citation"
                class="sn-btn sn-copy-btn"
                data-citation="<?php echo esc_attr($citation_text); ?>"
              >
                <?php esc_html_e('Copy CC BY 4.0 Citation', 'sami-neon-a'); ?>
              </button>
            </div>

            <?php if (!empty($related_posts)) : ?>
              <div class="sn-rail-box">
                <h2 class="sn-rail-title"><?php esc_html_e('Related Entries', 'sami-neon-a'); ?></h2>
                <ul class="sn-footer-links">
                  <?php foreach ($related_posts as $rel) : ?>
                    <li>
                      <a href="<?php echo esc_url(get_permalink($rel->ID)); ?>" style="font-size: 0.82rem; line-height: 1.35; display: block;">
                        <?php echo esc_html(get_the_title($rel->ID)); ?>
                      </a>
                    </li>
                  <?php endforeach; ?>
                </ul>
              </div>
            <?php endif; ?>
          </aside>
        </div>
      </div>
    </section>
    <?php
endwhile;

get_footer();
