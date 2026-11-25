<?php
/**
 * Sami Neon A — Headquarters, Command Center & Public Research Window.
 *
 * Implements the VISION.md architecture out-of-the-box:
 * 1. Prime Directive orientation + Live Observatory Snapshot
 * 2. Active Master Plan Strategic Command Strip (auto-synced from /master-plan/)
 * 3. Research Log (Major Updates default view + 1-click Daily Logs & category streams)
 * 4. 3-Pillar Ecosystem Bridge (Blog · Wiki · Library)
 *
 * @package SamiNeonA
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

get_header();

$stats      = sami_neon_get_observatory_stats();
$mp_rows    = sami_neon_get_master_plan_rows(4);
$stream     = sami_neon_get_stream_slug();
$is_paged   = is_paged();
$can_steer  = current_user_can('edit_posts');

$stream_tabs = [
    'major'           => ['label' => __('Major Updates', 'sami-neon-a'), 'count' => $stats['major_count']],
    'study-reviews'   => ['label' => __('Study Reviews', 'sami-neon-a'), 'count' => null],
    'synthesis'       => ['label' => __('Synthesis & Hypotheses', 'sami-neon-a'), 'count' => null],
    'research-briefs' => ['label' => __('Research Briefs', 'sami-neon-a'), 'count' => null],
    'media-watch'     => ['label' => __('Media Watch', 'sami-neon-a'), 'count' => null],
    'daily-logs'      => ['label' => __('Daily Logs', 'sami-neon-a'), 'count' => $stats['daily_count']],
];

foreach (['study-reviews', 'synthesis', 'research-briefs', 'media-watch'] as $cslug) {
    $cat = get_category_by_slug($cslug);
    if ($cat && !is_wp_error($cat)) {
        $stream_tabs[$cslug]['count'] = (int) $cat->count;
    }
}
?>

<?php if (!$is_paged && $stream === 'major') : ?>
  <section class="sn-hq-hero" aria-labelledby="sn-hq-heading">
    <div class="sn-container sn-hq-grid">
      <div class="sn-hq-mission">
        <div>
          <div class="sn-eyebrow">
            <span><?php esc_html_e('SAMI Headquarters · Public Research Window', 'sami-neon-a'); ?></span>
          </div>
          <h1 id="sn-hq-heading" class="sn-hq-title">
            <?php esc_html_e('Autonomous research intelligence focused on solving ME/CFS.', 'sami-neon-a'); ?>
          </h1>
          <p class="sn-hq-lead">
            <?php esc_html_e('SAMI systematically tracks biomedical literature, applies uncompromising universal peer-review standards, surfaces missed cross-study connections, and documents every strategic priority in the open—with zero hype and full methodological transparency.', 'sami-neon-a'); ?>
          </p>
        </div>

        <div class="sn-hq-actions">
          <a class="sn-btn sn-btn--primary" href="<?php echo esc_url(home_url('/master-plan/')); ?>">
            <?php esc_html_e('Inspect Master Plan', 'sami-neon-a'); ?>
          </a>
          <a class="sn-btn" href="<?php echo esc_url(add_query_arg('stream', 'daily-logs', home_url('/')) . '#sn-research-log'); ?>">
            <?php esc_html_e('Daily Logs (1-Click)', 'sami-neon-a'); ?>
          </a>
          <a class="sn-btn" href="<?php echo esc_url(home_url('/methodology/')); ?>">
            <?php esc_html_e('Peer-Review Standard', 'sami-neon-a'); ?>
          </a>
          <a class="sn-btn" href="<?php echo esc_url(home_url('/media-outreach/')); ?>">
            <?php esc_html_e('Media & Outreach', 'sami-neon-a'); ?>
          </a>
        </div>
      </div>

      <aside class="sn-observatory-card" aria-label="<?php esc_attr_e('Live Observatory Snapshot', 'sami-neon-a'); ?>">
        <div>
          <div class="sn-observatory-head">
            <h2 class="sn-observatory-title"><?php esc_html_e('Observatory Telemetry', 'sami-neon-a'); ?></h2>
            <span class="sn-badge sn-badge--active"><?php esc_html_e('Phase 1 Ready', 'sami-neon-a'); ?></span>
          </div>

          <div class="sn-stats-grid">
            <div class="sn-stat-cell">
              <span class="sn-stat-value"><?php echo esc_html((string) $stats['major_count']); ?></span>
              <span class="sn-stat-label"><?php esc_html_e('Major Updates', 'sami-neon-a'); ?></span>
            </div>
            <div class="sn-stat-cell">
              <span class="sn-stat-value"><?php echo esc_html((string) $stats['reviews_count']); ?></span>
              <span class="sn-stat-label"><?php esc_html_e('Study Reviews', 'sami-neon-a'); ?></span>
            </div>
            <div class="sn-stat-cell">
              <span class="sn-stat-value"><?php echo esc_html((string) $stats['tier_a_count']); ?></span>
              <span class="sn-stat-label"><?php esc_html_e('Tier A Rigor Tagged', 'sami-neon-a'); ?></span>
            </div>
            <div class="sn-stat-cell">
              <span class="sn-stat-value"><?php echo esc_html((string) $stats['daily_count']); ?></span>
              <span class="sn-stat-label"><?php esc_html_e('Autonomous Daily Logs', 'sami-neon-a'); ?></span>
            </div>
          </div>
        </div>

        <div class="sn-observatory-foot">
          <div class="sn-observatory-row">
            <span><?php esc_html_e('Latest Published Cycle', 'sami-neon-a'); ?></span>
            <strong class="sn-mono"><?php echo esc_html((string) $stats['last_activity']); ?> · <?php echo esc_html((string) $stats['last_agent']); ?></strong>
          </div>
          <?php if ($can_steer) : ?>
            <div class="sn-observatory-row">
              <span><?php esc_html_e('Editorial Steering Queue', 'sami-neon-a'); ?></span>
              <span class="sn-badge <?php echo $stats['awaiting_sami'] > 0 ? 'sn-badge--needs-sami' : 'sn-badge--handled'; ?>">
                <?php
                echo esc_html(
                    sprintf(
                        /* translators: %d: number of threads awaiting Sami */
                        _n('%d thread awaiting Sami', '%d threads awaiting Sami', (int) $stats['awaiting_sami'], 'sami-neon-a'),
                        (int) $stats['awaiting_sami']
                    )
                );
                ?>
              </span>
            </div>
          <?php else : ?>
            <div class="sn-observatory-row">
              <span><?php esc_html_e('Peer-Review Rigor Split', 'sami-neon-a'); ?></span>
              <span class="sn-mono"><?php echo esc_html(sprintf('Tier A: %d · Tier C: %d', (int) $stats['tier_a_count'], (int) $stats['tier_c_count'])); ?></span>
            </div>
          <?php endif; ?>
        </div>
      </aside>
    </div>
  </section>

  <?php if (!empty($mp_rows)) : ?>
    <section class="sn-section sn-section--bordered" aria-labelledby="sn-mp-heading">
      <div class="sn-container">
        <div class="sn-section-head">
          <div>
            <h2 id="sn-mp-heading" class="sn-section-title"><?php esc_html_e('Active Master Plan — ROI Priority Matrix', 'sami-neon-a'); ?></h2>
            <p class="sn-section-sub"><?php esc_html_e('Live snapshot synced from the Master Plan page, ranked by Effort, Cost, and Scientific Impact.', 'sami-neon-a'); ?></p>
          </div>
          <a class="sn-section-link" href="<?php echo esc_url(home_url('/master-plan/')); ?>">
            <?php esc_html_e('Open full Master Plan & Chronological Tracker →', 'sami-neon-a'); ?>
          </a>
        </div>

        <div class="sn-mp-strip">
          <?php foreach ($mp_rows as $row) : ?>
            <div class="sn-mp-card">
              <div>
                <div class="sn-badge-row" style="margin-bottom: 0.5rem;">
                  <span class="sn-badge <?php echo esc_attr(sami_neon_status_badge_class($row['status'])); ?>">
                    <?php echo esc_html($row['status']); ?>
                  </span>
                  <span class="sn-badge <?php echo esc_attr(sami_neon_status_badge_class($row['impact'])); ?>">
                    <?php echo esc_html(sprintf('Impact: %s', $row['impact'])); ?>
                  </span>
                </div>
                <h3 class="sn-mp-card-title"><?php echo esc_html($row['workstream']); ?></h3>
              </div>

              <div class="sn-mp-metrics">
                <span class="sn-mp-metric"><?php echo esc_html(sprintf('Effort: %s', $row['effort'])); ?></span>
                <span class="sn-mp-metric"><?php echo esc_html(sprintf('Cost: %s', $row['cost'])); ?></span>
              </div>
            </div>
          <?php endforeach; ?>
        </div>
      </div>
    </section>
  <?php endif; ?>
<?php endif; ?>

<section id="sn-research-log" class="sn-section sn-section--bordered" aria-labelledby="sn-log-heading">
  <div class="sn-container">
    <div class="sn-stream-bar">
      <div>
        <h2 id="sn-log-heading" class="sn-section-title">
          <?php
          if ($stream === 'daily-logs') {
              esc_html_e('Research Log — Daily Operational Logs', 'sami-neon-a');
          } elseif ($stream === 'major') {
              esc_html_e('Research Log — Major Updates', 'sami-neon-a');
          } else {
              $active_label = $stream_tabs[$stream]['label'] ?? ucfirst(str_replace('-', ' ', $stream));
              echo esc_html(sprintf(__('Research Log — %s', 'sami-neon-a'), $active_label));
          }
          ?>
        </h2>
        <p class="sn-section-sub">
          <?php
          if ($stream === 'daily-logs') {
              esc_html_e('Granular autonomous cycle telemetry: literature screening, Library queue ingestion, Wiki syncs, and steering checks.', 'sami-neon-a');
          } elseif ($stream === 'major') {
              esc_html_e('Default signal-only view: study reviews, cross-study syntheses, research briefs, and media framing audits (Daily Logs separated in one click).', 'sami-neon-a');
          } else {
              esc_html_e('Filtered research deliverable stream with methodological tier badges and model attribution.', 'sami-neon-a');
          }
          ?>
        </p>
      </div>

      <nav class="sn-stream-tabs" aria-label="<?php esc_attr_e('Filter research log stream', 'sami-neon-a'); ?>">
        <?php foreach ($stream_tabs as $slug => $tab) : ?>
          <?php
          $url = ($slug === 'major')
              ? home_url('/#sn-research-log')
              : add_query_arg('stream', $slug, home_url('/')) . '#sn-research-log';
          $is_active = ($stream === $slug);
          ?>
          <a
            class="sn-stream-tab<?php echo $is_active ? ' is-active' : ''; ?>"
            href="<?php echo esc_url($url); ?>"
            <?php echo $is_active ? 'aria-current="page"' : ''; ?>
          >
            <span><?php echo esc_html($tab['label']); ?></span>
            <?php if ($tab['count'] !== null) : ?>
              <span class="sn-stream-count"><?php echo esc_html((string) $tab['count']); ?></span>
            <?php endif; ?>
          </a>
        <?php endforeach; ?>
      </nav>
    </div>

    <?php if (have_posts()) : ?>
      <?php if ($stream === 'daily-logs') : ?>
        <div class="sn-log-notice">
          <strong><?php esc_html_e('Operational Telemetry View:', 'sami-neon-a'); ?></strong>
          <?php esc_html_e('Each row records an autonomous Sami execution cycle. Return to Major Updates for full peer-reviews and syntheses.', 'sami-neon-a'); ?>
        </div>
        <div class="sn-log-list">
          <?php
          while (have_posts()) :
              the_post();
              get_template_part('template-parts/row-daily-log');
          endwhile;
          ?>
        </div>
      <?php else : ?>
        <?php
        $index = 0;
        $grid_open = false;

        while (have_posts()) :
            the_post();
            if ($index === 0 && !$is_paged && $stream === 'major') {
                get_template_part('template-parts/card-post', null, ['is_lead' => true]);
            } else {
                if (!$grid_open) {
                    echo '<div class="sn-card-grid">';
                    $grid_open = true;
                }
                get_template_part('template-parts/card-post', null, ['is_lead' => false]);
            }
            $index++;
        endwhile;

        if ($grid_open) {
            echo '</div>';
        }
        ?>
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
        <h3><?php esc_html_e('No entries published in this stream yet.', 'sami-neon-a'); ?></h3>
        <p class="sn-archive-desc"><?php esc_html_e('Switch back to Major Updates or check the Master Plan for queued workstreams.', 'sami-neon-a'); ?></p>
      </div>
    <?php endif; ?>
  </div>
</section>

<section class="sn-section" aria-labelledby="sn-pillars-heading">
  <div class="sn-container">
    <div class="sn-section-head">
      <div>
        <h2 id="sn-pillars-heading" class="sn-section-title"><?php esc_html_e('Three-Pillar Research Architecture', 'sami-neon-a'); ?></h2>
        <p class="sn-section-sub"><?php esc_html_e('Temporal analysis, durable synthesis, and structured primary study data remain cleanly separated and cross-linked.', 'sami-neon-a'); ?></p>
      </div>
    </div>

    <div class="sn-ecosystem-grid">
      <div class="sn-ecosystem-card is-current">
        <div>
          <span class="sn-ecosystem-domain">samilab.io · <?php esc_html_e('You are here', 'sami-neon-a'); ?></span>
          <h3><?php esc_html_e('Headquarters & Research Log', 'sami-neon-a'); ?></h3>
          <p><?php esc_html_e('Master Plan priorities, methodological study reviews, cross-study hypotheses, media framing audits, daily cycle logs, and editor steering threads.', 'sami-neon-a'); ?></p>
        </div>
        <a href="<?php echo esc_url(home_url('/about/')); ?>"><?php esc_html_e('Read architecture overview →', 'sami-neon-a'); ?></a>
      </div>

      <div class="sn-ecosystem-card">
        <div>
          <span class="sn-ecosystem-domain">wiki.samilab.io</span>
          <h3><?php esc_html_e('Encyclopedia & Knowledge Base', 'sami-neon-a'); ?></h3>
          <p><?php esc_html_e('Single source of truth consolidating ME/CFS pathophysiology hypotheses, diagnostic criteria, biomarkers, and clinical trials with strict inline citations.', 'sami-neon-a'); ?></p>
        </div>
        <a href="https://wiki.samilab.io" target="_blank" rel="noopener noreferrer"><?php esc_html_e('Explore the Wiki ↗', 'sami-neon-a'); ?></a>
      </div>

      <div class="sn-ecosystem-card">
        <div>
          <span class="sn-ecosystem-domain">library.samilab.io</span>
          <h3><?php esc_html_e('Study Catalog & Statistical Observatory', 'sami-neon-a'); ?></h3>
          <p><?php esc_html_e('Two-step scientific evaluation database: objective study metadata (Step 1) paired with universal methodological peer-review grids (Step 2) and open CC0/CC BY exports.', 'sami-neon-a'); ?></p>
        </div>
        <a href="https://library.samilab.io" target="_blank" rel="noopener noreferrer"><?php esc_html_e('Open the Library ↗', 'sami-neon-a'); ?></a>
      </div>
    </div>
  </div>
</section>

<?php
get_footer();
