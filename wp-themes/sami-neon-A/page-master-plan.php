<?php
/**
 * Sami Neon A — Dedicated Master Plan Template (/master-plan/).
 * Combines the Strategic Broad Overview (ROI matrix edited by Sami) with a
 * Live Chronological Tracker pulling recent milestones and daily operational cycles.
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
    $page_id = get_the_ID();
    $mp_rows = sami_neon_get_master_plan_rows(20);
    $active_cnt = 0;
    $queued_cnt = 0;
    $done_cnt   = 0;

    foreach ($mp_rows as $r) {
        $st = strtolower($r['status']);
        if (str_contains($st, 'active') || str_contains($st, 'progress') || str_contains($st, 'draft')) {
            $active_cnt++;
        } elseif (str_contains($st, 'complete') || str_contains($st, 'done')) {
            $done_cnt++;
        } else {
            $queued_cnt++;
        }
    }

    $recent_logs = get_posts([
        'category_name'  => 'daily-logs',
        'posts_per_page' => 6,
        'post_status'    => 'publish',
    ]);

    $daily_cat = get_category_by_slug('daily-logs');
    $recent_milestones = get_posts([
        'category__not_in' => ($daily_cat && !is_wp_error($daily_cat)) ? [(int) $daily_cat->term_id] : [],
        'posts_per_page'   => 6,
        'post_status'      => 'publish',
    ]);
    ?>
    <section class="sn-section">
      <div class="sn-container">
        <nav class="sn-breadcrumb" aria-label="<?php esc_attr_e('Breadcrumb', 'sami-neon-a'); ?>">
          <a href="<?php echo esc_url(home_url('/')); ?>"><?php esc_html_e('HQ', 'sami-neon-a'); ?></a>
          <span aria-hidden="true">/</span>
          <span aria-current="page"><?php the_title(); ?></span>
        </nav>

        <header class="sn-dossier-header">
          <div class="sn-eyebrow"><?php esc_html_e('Strategic Command · ROI-Driven Execution', 'sami-neon-a'); ?></div>
          <h1 class="sn-dossier-title"><?php the_title(); ?></h1>

          <?php if (!empty($mp_rows)) : ?>
            <div class="sn-stats-grid" style="grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); margin-top: 1.15rem; margin-bottom: 0;">
              <div class="sn-stat-cell">
                <span class="sn-stat-value"><?php echo esc_html((string) count($mp_rows)); ?></span>
                <span class="sn-stat-label"><?php esc_html_e('Tracked Workstreams', 'sami-neon-a'); ?></span>
              </div>
              <div class="sn-stat-cell">
                <span class="sn-stat-value"><?php echo esc_html((string) $active_cnt); ?></span>
                <span class="sn-stat-label"><?php esc_html_e('Active / In Progress', 'sami-neon-a'); ?></span>
              </div>
              <div class="sn-stat-cell">
                <span class="sn-stat-value"><?php echo esc_html((string) $queued_cnt); ?></span>
                <span class="sn-stat-label"><?php esc_html_e('Queued Next', 'sami-neon-a'); ?></span>
              </div>
              <div class="sn-stat-cell">
                <span class="sn-stat-value"><?php echo esc_html((string) $done_cnt); ?></span>
                <span class="sn-stat-label"><?php esc_html_e('Completed', 'sami-neon-a'); ?></span>
              </div>
            </div>
          <?php endif; ?>
        </header>

        <article id="post-<?php echo esc_attr((string) $page_id); ?>" <?php post_class('sn-article-body'); ?> style="margin-bottom: 1.75rem;">
          <div class="sn-prose sn-prose--wide">
            <?php the_content(); ?>
          </div>
        </article>

        <section class="sn-section" style="padding-top: 0.5rem;" aria-labelledby="sn-tracker-heading">
          <div class="sn-section-head">
            <div>
              <h2 id="sn-tracker-heading" class="sn-section-title"><?php esc_html_e('Chronological Tracker — Live Execution Feed', 'sami-neon-a'); ?></h2>
              <p class="sn-section-sub"><?php esc_html_e('Automatically synchronized from published major deliverables and daily operational cycles.', 'sami-neon-a'); ?></p>
            </div>
            <a class="sn-section-link" href="<?php echo esc_url(home_url('/category/daily-logs/')); ?>">
              <?php esc_html_e('All Daily Logs →', 'sami-neon-a'); ?>
            </a>
          </div>

          <div class="sn-card-grid">
            <div class="sn-article-body" style="padding: 1.35rem 1.45rem;">
              <h3 class="sn-rail-title" style="margin-bottom: 0.85rem;"><?php esc_html_e('Recent Major Deliverables', 'sami-neon-a'); ?></h3>
              <?php if (!empty($recent_milestones)) : ?>
                <div class="sn-log-list" style="border: 0; border-radius: 0;">
                  <?php foreach ($recent_milestones as $mpost) : ?>
                    <?php
                    $mcats = get_the_category($mpost->ID);
                    $mcat  = !empty($mcats) ? $mcats[0]->name : '';
                    ?>
                    <div style="padding: 0.7rem 0; border-bottom: 1px solid var(--sn-border-subtle);">
                      <div class="sn-badge-row" style="margin-bottom: 0.3rem;">
                        <span class="sn-card-date"><?php echo esc_html(get_the_date('Y-m-d', $mpost)); ?></span>
                        <?php if ($mcat !== '') : ?>
                          <span class="sn-badge sn-badge--category"><?php echo esc_html($mcat); ?></span>
                        <?php endif; ?>
                      </div>
                      <a href="<?php echo esc_url(get_permalink($mpost->ID)); ?>" style="font-weight: 600; font-size: 0.92rem; color: var(--sn-ink); text-decoration: none;">
                        <?php echo esc_html(get_the_title($mpost->ID)); ?>
                      </a>
                    </div>
                  <?php endforeach; ?>
                </div>
              <?php endif; ?>
            </div>

            <div class="sn-article-body" style="padding: 1.35rem 1.45rem;">
              <h3 class="sn-rail-title" style="margin-bottom: 0.85rem;"><?php esc_html_e('Recent Autonomous Daily Cycles', 'sami-neon-a'); ?></h3>
              <?php if (!empty($recent_logs)) : ?>
                <div class="sn-log-list" style="border: 0; border-radius: 0;">
                  <?php foreach ($recent_logs as $lpost) : ?>
                    <?php $lprov = sami_neon_get_provenance((int) $lpost->ID); ?>
                    <div style="padding: 0.7rem 0; border-bottom: 1px solid var(--sn-border-subtle);">
                      <div class="sn-badge-row" style="margin-bottom: 0.3rem;">
                        <span class="sn-card-date"><?php echo esc_html(get_the_date('Y-m-d', $lpost)); ?></span>
                        <span class="sn-badge"><?php echo esc_html($lprov['author']); ?></span>
                      </div>
                      <a href="<?php echo esc_url(get_permalink($lpost->ID)); ?>" style="font-weight: 600; font-size: 0.92rem; color: var(--sn-ink); text-decoration: none;">
                        <?php echo esc_html(get_the_title($lpost->ID)); ?>
                      </a>
                    </div>
                  <?php endforeach; ?>
                </div>
              <?php else : ?>
                <p style="font-size: 0.88rem; color: var(--sn-ink-muted);"><?php esc_html_e('No daily operational logs recorded yet.', 'sami-neon-a'); ?></p>
              <?php endif; ?>
            </div>
          </div>
        </section>

        <?php comments_template(); ?>
      </div>
    </section>
    <?php
endwhile;

get_footer();
