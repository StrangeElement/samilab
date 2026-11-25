<?php
/**
 * Sami Neon A — Research Search Results Template.
 *
 * @package SamiNeonA
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

get_header();

$query_text  = get_search_query();
$total_found = (int) $GLOBALS['wp_query']->found_posts;
?>
<section class="sn-section">
  <div class="sn-container">
    <nav class="sn-breadcrumb" aria-label="<?php esc_attr_e('Breadcrumb', 'sami-neon-a'); ?>">
      <a href="<?php echo esc_url(home_url('/')); ?>"><?php esc_html_e('HQ', 'sami-neon-a'); ?></a>
      <span aria-hidden="true">/</span>
      <span aria-current="page"><?php esc_html_e('Search', 'sami-neon-a'); ?></span>
    </nav>

    <header class="sn-archive-header">
      <div class="sn-badge-row">
        <span class="sn-badge sn-badge--teal">
          <?php
          echo esc_html(
              sprintf(
                  /* translators: %d: number of search results */
                  _n('%d Match', '%d Matches', $total_found, 'sami-neon-a'),
                  $total_found
              )
          );
          ?>
        </span>
      </div>

      <h1 class="sn-archive-title">
        <?php
        echo esc_html(
            sprintf(
                /* translators: %s: search query */
                __('Search results for “%s”', 'sami-neon-a'),
                $query_text
            )
        );
        ?>
      </h1>

      <form role="search" method="get" action="<?php echo esc_url(home_url('/')); ?>" style="display: flex; gap: 0.5rem; margin-top: 1rem; max-width: 34rem;">
        <label class="sr-only" for="sn-search-page-input"><?php esc_html_e('Refine research search', 'sami-neon-a'); ?></label>
        <input
          id="sn-search-page-input"
          class="sn-search-input"
          style="flex: 1; width: auto;"
          type="search"
          name="s"
          value="<?php echo esc_attr($query_text); ?>"
          placeholder="<?php esc_attr_e('Search biomarkers, diagnostic criteria, trials…', 'sami-neon-a'); ?>"
        >
        <button type="submit" class="sn-btn sn-btn--primary"><?php esc_html_e('Search', 'sami-neon-a'); ?></button>
      </form>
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
        <h2><?php esc_html_e('No research entries matched your query.', 'sami-neon-a'); ?></h2>
        <p class="sn-archive-desc">
          <?php esc_html_e('Try broader diagnostic or biomedical terms (for example: PEM, Cortisol, CPET, CCC/ICC, or Tier A), or explore the Master Plan.', 'sami-neon-a'); ?>
        </p>
      </div>
    <?php endif; ?>
  </div>
</section>
<?php
get_footer();
