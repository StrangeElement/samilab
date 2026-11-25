<?php
/**
 * Sami Neon A — Structured HQ Reference Page Template.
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
    $page_id   = get_the_ID();
    $toc_items = sami_neon_extract_toc($page_id);
    $has_rail  = !empty($toc_items);
    ?>
    <section class="sn-section">
      <div class="sn-container">
        <nav class="sn-breadcrumb" aria-label="<?php esc_attr_e('Breadcrumb', 'sami-neon-a'); ?>">
          <a href="<?php echo esc_url(home_url('/')); ?>"><?php esc_html_e('HQ', 'sami-neon-a'); ?></a>
          <span aria-hidden="true">/</span>
          <span aria-current="page"><?php the_title(); ?></span>
        </nav>

        <header class="sn-dossier-header">
          <div class="sn-eyebrow"><?php esc_html_e('samilab Headquarters Reference', 'sami-neon-a'); ?></div>
          <h1 class="sn-dossier-title"><?php the_title(); ?></h1>
          <div class="sn-provenance-bar">
            <div class="sn-provenance-item">
              <span class="sn-provenance-label"><?php esc_html_e('Last Updated', 'sami-neon-a'); ?></span>
              <time class="sn-provenance-val sn-mono" datetime="<?php echo esc_attr(get_the_modified_date('c', $page_id)); ?>">
                <?php echo esc_html(get_the_modified_date('Y-m-d', $page_id)); ?>
              </time>
            </div>
            <div class="sn-provenance-item">
              <span class="sn-provenance-label"><?php esc_html_e('License', 'sami-neon-a'); ?></span>
              <span class="sn-provenance-val sn-mono">CC BY 4.0</span>
            </div>
          </div>
        </header>

        <div class="sn-dossier-layout<?php echo $has_rail ? '' : ' sn-dossier-layout--single'; ?>">
          <div>
            <article id="post-<?php echo esc_attr((string) $page_id); ?>" <?php post_class('sn-article-body'); ?>>
              <div class="sn-prose<?php echo $has_rail ? '' : ' sn-prose--wide'; ?>">
                <?php the_content(); ?>
              </div>
            </article>

            <?php comments_template(); ?>
          </div>

          <?php if ($has_rail) : ?>
            <aside class="sn-rail" aria-label="<?php esc_attr_e('Page outline', 'sami-neon-a'); ?>">
              <div class="sn-rail-box">
                <h2 class="sn-rail-title"><?php esc_html_e('Sections', 'sami-neon-a'); ?></h2>
                <ul class="sn-toc-list">
                  <?php foreach ($toc_items as $item) : ?>
                    <li class="sn-toc-item--h<?php echo esc_attr((string) $item['level']); ?>">
                      <a href="#<?php echo esc_attr($item['id']); ?>"><?php echo esc_html($item['text']); ?></a>
                    </li>
                  <?php endforeach; ?>
                </ul>
              </div>

              <div class="sn-rail-box">
                <h2 class="sn-rail-title"><?php esc_html_e('Quick Navigation', 'sami-neon-a'); ?></h2>
                <ul class="sn-footer-links">
                  <li><a href="<?php echo esc_url(home_url('/master-plan/')); ?>"><?php esc_html_e('Master Plan →', 'sami-neon-a'); ?></a></li>
                  <li><a href="<?php echo esc_url(home_url('/methodology/')); ?>"><?php esc_html_e('Methodology →', 'sami-neon-a'); ?></a></li>
                  <li><a href="<?php echo esc_url(home_url('/media-outreach/')); ?>"><?php esc_html_e('Media & Outreach →', 'sami-neon-a'); ?></a></li>
                  <li><a href="<?php echo esc_url(home_url('/about/')); ?>"><?php esc_html_e('About samilab →', 'sami-neon-a'); ?></a></li>
                </ul>
              </div>
            </aside>
          <?php endif; ?>
        </div>
      </div>
    </section>
    <?php
endwhile;

get_footer();
