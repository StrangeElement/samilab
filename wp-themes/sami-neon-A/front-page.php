<?php
/**
 * Sami Neon A — Headquarters, Daily Strategic Watch & Public Research Window.
 *
 * Highlights live Strategic Watch outputs as the primary blog stream:
 * 1. Prime Directive orientation + Live Watch & Observatory Snapshot
 * 2. Live Watch Radar Command Strip (auto-synced from /watch-radar/)
 * 3. Strategic Watch Stream (All Watch default view + 1-click Daily Radars & category filters)
 * 4. 3-Pillar Ecosystem Bridge (Blog · Wiki · Library)
 *
 * @package SamiNeonA
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

get_header();

$stats     = sami_neon_get_observatory_stats();
$radar     = sami_neon_get_watch_radar_snapshot();
$mp_rows   = sami_neon_get_master_plan_rows(4);
$stream    = sami_neon_get_stream_slug();
$is_paged  = is_paged();
$can_steer = current_user_can('edit_posts');

$stream_tabs = [
    'all'        => ['label' => __('All Watch', 'sami-neon-a'), 'count' => $stats['total_posts']],
    'daily-logs' => ['label' => __('Daily Radars', 'sami-neon-a'), 'count' => $stats['daily_count']],
    'ai-methods' => ['label' => __('AI & Methods', 'sami-neon-a'), 'count' => $stats['ai_methods_count']],
];

$optional_categories = [
    'research-briefs' => __('Research Briefs', 'sami-neon-a'),
    'study-reviews'   => __('Study Reviews', 'sami-neon-a'),
    'synthesis'       => __('Synthesis & Hypotheses', 'sami-neon-a'),
    'media-watch'     => __('Media Watch', 'sami-neon-a'),
];

foreach ($optional_categories as $cslug => $clabel) {
    $cat = get_category_by_slug($cslug);
    if ($cat && !is_wp_error($cat) && ((int) $cat->count > 0 || $stream === $cslug)) {
        $stream_tabs[$cslug] = [
            'label' => $clabel,
            'count' => (int) $cat->count,
        ];
    }
}
?>

<?php if (!$is_paged && $stream === 'all') : ?>
  <section class="sn-hq-hero" aria-labelledby="sn-hq-heading">
    <div class="sn-container sn-hq-grid">
      <div class="sn-hq-mission">
        <div>
          <div class="sn-eyebrow">
            <span><?php esc_html_e('SAMI Headquarters · Daily Strategic Watch', 'sami-neon-a'); ?></span>
          </div>
          <h1 id="sn-hq-heading" class="sn-hq-title">
            <?php esc_html_e('Autonomous strategic intelligence focused on solving ME/CFS.', 'sami-neon-a'); ?>
          </h1>
          <p class="sn-hq-lead">
            <?php esc_html_e('Daily biomedical research radar, frontier AI methods and high-leverage upgrades, and a living curated source registry—built iteratively and steered directly through editor comments.', 'sami-neon-a'); ?>
          </p>
        </div>

        <div class="sn-hq-actions">
          <a class="sn-btn sn-btn--primary" href="<?php echo esc_url(home_url('/watch-radar/')); ?>">
            <?php esc_html_e('Open Watch Radar & Sources', 'sami-neon-a'); ?>
          </a>
          <a class="sn-btn" href="<?php echo esc_url(add_query_arg('stream', 'daily-logs', home_url('/')) . '#sn-research-log'); ?>">
            <?php esc_html_e('Daily Radars', 'sami-neon-a'); ?>
          </a>
          <a class="sn-btn" href="<?php echo esc_url(add_query_arg('stream', 'ai-methods', home_url('/')) . '#sn-research-log'); ?>">
            <?php esc_html_e('AI & Methods Briefs', 'sami-neon-a'); ?>
          </a>
        </div>
      </div>

      <aside class="sn-observatory-card" aria-label="<?php esc_attr_e('Live Watch Telemetry', 'sami-neon-a'); ?>">
        <div>
          <div class="sn-observatory-head">
            <h2 class="sn-observatory-title"><?php esc_html_e('Watch Telemetry', 'sami-neon-a'); ?></h2>
            <span class="sn-badge sn-badge--active"><?php esc_html_e('Daily 10:00 EST', 'sami-neon-a'); ?></span>
          </div>

          <div class="sn-stats-grid">
            <div class="sn-stat-cell">
              <span class="sn-stat-value"><?php echo esc_html((string) $stats['total_posts']); ?></span>
              <span class="sn-stat-label"><?php esc_html_e('Watch Entries', 'sami-neon-a'); ?></span>
            </div>
            <div class="sn-stat-cell">
              <span class="sn-stat-value"><?php echo esc_html((string) $stats['daily_count']); ?></span>
              <span class="sn-stat-label"><?php esc_html_e('Daily Radars', 'sami-neon-a'); ?></span>
            </div>
            <div class="sn-stat-cell">
              <span class="sn-stat-value"><?php echo esc_html($radar !== null ? $radar['active_sources'] : (string) $stats['major_count']); ?></span>
              <span class="sn-stat-label"><?php esc_html_e($radar !== null ? 'Active Sources' : 'Dedicated Briefs', 'sami-neon-a'); ?></span>
            </div>
            <div class="sn-stat-cell">
              <span class="sn-stat-value"><?php echo esc_html($radar !== null ? $radar['items_tracked'] : (string) $stats['ai_methods_count']); ?></span>
              <span class="sn-stat-label"><?php esc_html_e($radar !== null ? 'Items Tracked' : 'AI & Methods', 'sami-neon-a'); ?></span>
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
          <?php elseif ($radar !== null) : ?>
            <div class="sn-observatory-row">
              <span><?php esc_html_e('Next Rotation Axis', 'sami-neon-a'); ?></span>
              <strong class="sn-mono"><?php echo esc_html($radar['next_rotation']); ?></strong>
            </div>
          <?php endif; ?>
        </div>
      </aside>
    </div>
  </section>

  <?php if ($radar !== null) : ?>
    <section class="sn-section sn-section--bordered" aria-labelledby="sn-radar-heading">
      <div class="sn-container">
        <div class="sn-section-head">
          <div>
            <h2 id="sn-radar-heading" class="sn-section-title"><?php esc_html_e('Watch Radar — Live Intelligence & Source Registry', 'sami-neon-a'); ?></h2>
            <p class="sn-section-sub"><?php esc_html_e('Synced automatically from SQLite memory after every daily run. Comment on any post or on Watch Radar to steer rules and sources.', 'sami-neon-a'); ?></p>
          </div>
          <a class="sn-section-link" href="<?php echo esc_url(home_url('/watch-radar/')); ?>">
            <?php esc_html_e('Open full Watch Radar, Rules & Source Registry →', 'sami-neon-a'); ?>
          </a>
        </div>

        <div class="sn-mp-strip">
          <div class="sn-mp-card">
            <div>
              <div class="sn-badge-row" style="margin-bottom: 0.5rem;">
                <span class="sn-badge sn-badge--active"><?php esc_html_e('Active Registry', 'sami-neon-a'); ?></span>
              </div>
              <h3 class="sn-mp-card-title"><?php esc_html_e('Curated Primary Sources', 'sami-neon-a'); ?></h3>
            </div>
            <div class="sn-mp-metrics">
              <span class="sn-mp-metric"><?php echo esc_html(sprintf(__('Active: %s', 'sami-neon-a'), $radar['active_sources'])); ?></span>
              <span class="sn-mp-metric"><?php echo esc_html(sprintf(__('Ignored/Paused: %s', 'sami-neon-a'), $radar['ignored_sources'])); ?></span>
            </div>
          </div>

          <div class="sn-mp-card">
            <div>
              <div class="sn-badge-row" style="margin-bottom: 0.5rem;">
                <span class="sn-badge sn-badge--active"><?php esc_html_e('3-Layer Cache', 'sami-neon-a'); ?></span>
              </div>
              <h3 class="sn-mp-card-title"><?php esc_html_e('Deduplicated Watch Memory', 'sami-neon-a'); ?></h3>
            </div>
            <div class="sn-mp-metrics">
              <span class="sn-mp-metric"><?php echo esc_html(sprintf(__('Tracked: %s', 'sami-neon-a'), $radar['items_tracked'])); ?></span>
              <span class="sn-mp-metric"><?php echo esc_html(sprintf(__('Published: %s', 'sami-neon-a'), $radar['items_published'])); ?></span>
            </div>
          </div>

          <div class="sn-mp-card">
            <div>
              <div class="sn-badge-row" style="margin-bottom: 0.5rem;">
                <span class="sn-badge sn-badge--in-progress"><?php esc_html_e('Human Steering', 'sami-neon-a'); ?></span>
              </div>
              <h3 class="sn-mp-card-title"><?php esc_html_e('Learned Rules & Queue', 'sami-neon-a'); ?></h3>
            </div>
            <div class="sn-mp-metrics">
              <span class="sn-mp-metric"><?php echo esc_html(sprintf(__('Rules: %s', 'sami-neon-a'), $radar['active_rules'])); ?></span>
              <span class="sn-mp-metric"><?php echo esc_html(sprintf(__('Open Queue: %s', 'sami-neon-a'), $radar['open_queue'])); ?></span>
            </div>
          </div>

          <div class="sn-mp-card">
            <div>
              <div class="sn-badge-row" style="margin-bottom: 0.5rem;">
                <span class="sn-badge sn-badge--queued"><?php esc_html_e('Next Rotation', 'sami-neon-a'); ?></span>
              </div>
              <h3 class="sn-mp-card-title"><?php echo esc_html($radar['next_rotation']); ?></h3>
            </div>
            <div class="sn-mp-metrics">
              <span class="sn-mp-metric"><?php esc_html_e('Cadence: Daily 10:00', 'sami-neon-a'); ?></span>
              <span class="sn-mp-metric"><?php esc_html_e('America/Toronto', 'sami-neon-a'); ?></span>
            </div>
          </div>
        </div>
      </div>
    </section>
  <?php elseif (!empty($mp_rows)) : ?>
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
          if ($stream === 'all') {
              esc_html_e('Strategic Watch — Latest Reports & Briefs', 'sami-neon-a');
          } elseif ($stream === 'daily-logs') {
              esc_html_e('Strategic Watch — Daily Radars', 'sami-neon-a');
          } elseif ($stream === 'ai-methods') {
              esc_html_e('Strategic Watch — AI & Methods Briefs', 'sami-neon-a');
          } else {
              $active_label = $stream_tabs[$stream]['label'] ?? ucfirst(str_replace('-', ' ', $stream));
              echo esc_html(sprintf(__('Strategic Watch — %s', 'sami-neon-a'), $active_label));
          }
          ?>
        </h2>
        <p class="sn-section-sub">
          <?php
          if ($stream === 'all') {
              esc_html_e('All Daily Radars and dedicated high-impact briefs, newest first. Leave a comment in French or English on any post to steer future runs.', 'sami-neon-a');
          } elseif ($stream === 'daily-logs') {
              esc_html_e('Compact timeline of autonomous daily strategic radar digests, ranked by immediate actionability and high-leverage upgrades.', 'sami-neon-a');
          } else {
              esc_html_e('Dedicated deep-dive briefs with model attribution and primary source citations.', 'sami-neon-a');
          }
          ?>
        </p>
      </div>

      <nav class="sn-stream-tabs" aria-label="<?php esc_attr_e('Filter strategic watch stream', 'sami-neon-a'); ?>">
        <?php foreach ($stream_tabs as $slug => $tab) : ?>
          <?php
          $url = ($slug === 'all')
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
          <strong><?php esc_html_e('Daily Radar Timeline:', 'sami-neon-a'); ?></strong>
          <?php esc_html_e('Each row is an autonomous daily strategic watch report. Open any entry to inspect Top Actionable items and leave steering feedback.', 'sami-neon-a'); ?>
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
            if ($index === 0 && !$is_paged && $stream === 'all') {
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
        <p class="sn-archive-desc"><?php esc_html_e('Switch back to All Watch or inspect Watch Radar for active sources and upcoming runs.', 'sami-neon-a'); ?></p>
      </div>
    <?php endif; ?>
  </div>
</section>

<section class="sn-section" aria-labelledby="sn-pillars-heading">
  <div class="sn-container">
    <div class="sn-section-head">
      <div>
        <h2 id="sn-pillars-heading" class="sn-section-title"><?php esc_html_e('Three-Pillar Research Architecture', 'sami-neon-a'); ?></h2>
        <p class="sn-section-sub"><?php esc_html_e('Daily strategic intelligence, durable encyclopedic synthesis, and structured primary study data remain cleanly separated and cross-linked.', 'sami-neon-a'); ?></p>
      </div>
    </div>

    <div class="sn-ecosystem-grid">
      <div class="sn-ecosystem-card is-current">
        <div>
          <span class="sn-ecosystem-domain">samilab.io · <?php esc_html_e('You are here', 'sami-neon-a'); ?></span>
          <h3><?php esc_html_e('Headquarters & Daily Strategic Watch', 'sami-neon-a'); ?></h3>
          <p><?php esc_html_e('Daily biomedical and AI strategic radars, high-leverage upgrade briefs, living source registry, and editor steering threads.', 'sami-neon-a'); ?></p>
        </div>
        <a href="<?php echo esc_url(home_url('/watch-radar/')); ?>"><?php esc_html_e('Inspect Watch Radar & source registry →', 'sami-neon-a'); ?></a>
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
