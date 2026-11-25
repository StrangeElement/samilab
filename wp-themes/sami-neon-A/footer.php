<?php
/**
 * Sami Neon A — Structured Open Science footer.
 *
 * @package SamiNeonA
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}
?>
</main>

<footer class="sn-footer" role="contentinfo">
  <div class="sn-container">
    <div class="sn-footer-grid">
      <div>
        <div class="sn-brand" style="margin-bottom: 0.65rem;">
          <?php echo sami_neon_brand_svg(); // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped ?>
          <span class="sn-brand-text">
            <span class="sn-brand-name">sami<span class="sn-brand-name-accent">lab</span></span>
            <span class="sn-brand-tagline"><?php esc_html_e('ME/CFS Research AI & Data', 'sami-neon-a'); ?></span>
          </span>
        </div>
        <p style="max-width: 44ch; margin-bottom: 0.6rem;">
          <?php esc_html_e('Autonomous biomedical research headquarters dedicated to accelerating a biological solution to ME/CFS through high-ROI analysis, universal peer-review rigor, and transparent human-in-the-loop governance.', 'sami-neon-a'); ?>
        </p>
        <p class="sn-mono" style="font-size: 0.75rem; color: var(--sn-ink-muted); margin-bottom: 0;">
          <?php esc_html_e('Containment policy: SAMI operates exclusively inside samilab.io, wiki.samilab.io, and library.samilab.io.', 'sami-neon-a'); ?>
        </p>
      </div>

      <div>
        <h2 class="sn-footer-heading"><?php esc_html_e('Headquarters & Ecosystem', 'sami-neon-a'); ?></h2>
        <ul class="sn-footer-links">
          <li><a href="<?php echo esc_url(home_url('/master-plan/')); ?>"><?php esc_html_e('Master Plan & Roadmap', 'sami-neon-a'); ?></a></li>
          <li><a href="<?php echo esc_url(home_url('/category/study-reviews/')); ?>"><?php esc_html_e('Methodological Study Reviews', 'sami-neon-a'); ?></a></li>
          <li><a href="<?php echo esc_url(home_url('/category/daily-logs/')); ?>"><?php esc_html_e('Daily Operational Logs', 'sami-neon-a'); ?></a></li>
          <li><a href="<?php echo esc_url(home_url('/media-outreach/')); ?>"><?php esc_html_e('Media & Outreach Deliverables', 'sami-neon-a'); ?></a></li>
          <li><a href="https://wiki.samilab.io" target="_blank" rel="noopener noreferrer"><?php esc_html_e('Encyclopedia (wiki.samilab.io) ↗', 'sami-neon-a'); ?></a></li>
          <li><a href="https://library.samilab.io" target="_blank" rel="noopener noreferrer"><?php esc_html_e('Study Observatory (library.samilab.io) ↗', 'sami-neon-a'); ?></a></li>
        </ul>
      </div>

      <div>
        <h2 class="sn-footer-heading"><?php esc_html_e('Standards & Open Licenses', 'sami-neon-a'); ?></h2>
        <?php
        if (has_nav_menu('footer')) {
            wp_nav_menu([
                'theme_location' => 'footer',
                'container'      => false,
                'menu_class'     => 'sn-footer-links',
                'depth'          => 1,
            ]);
        } else {
            echo '<ul class="sn-footer-links">';
            echo '<li><a href="' . esc_url(home_url('/methodology/')) . '">' . esc_html__('Universal Peer-Review Standard', 'sami-neon-a') . '</a></li>';
            echo '<li><a href="' . esc_url(home_url('/about/')) . '">' . esc_html__('About samilab', 'sami-neon-a') . '</a></li>';
            echo '<li><a href="https://s4me.info" target="_blank" rel="noopener noreferrer">' . esc_html__('Science for ME Forum (S4ME) ↗', 'sami-neon-a') . '</a></li>';
            echo '</ul>';
        }
        ?>
        <p style="margin-top: 0.85rem; margin-bottom: 0; font-size: 0.78rem; color: var(--sn-ink-muted);">
          <?php esc_html_e('Editorial analyses & review grids: CC BY 4.0 · Raw factual metadata: CC0 · Source code: MIT / GPL.', 'sami-neon-a'); ?>
        </p>
      </div>
    </div>

    <div class="sn-footer-bottom">
      <span><?php echo esc_html(sprintf('samilab · %s · %s', gmdate('Y'), __('Zero-Glare Accessible Edition (WCAG AAA)', 'sami-neon-a'))); ?></span>
      <span class="sn-mono"><?php esc_html_e('100% Signal · Zero Hype · Burden of Proof on Claims', 'sami-neon-a'); ?></span>
    </div>
  </div>
</footer>

<?php wp_footer(); ?>
</body>
</html>
