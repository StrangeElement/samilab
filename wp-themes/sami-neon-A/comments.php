<?php
/**
 * Sami Neon A — Human-in-the-Loop Governance Steering Channel.
 *
 * Implements VISION.md & ROADMAP.md governance boundary:
 * - Editor/Admin users see threaded steering comments with live thread status
 *   (Human last reply -> Awaiting Sami; Agent last reply -> Handled) and zero Gravatar calls.
 * - Public visitors see a concise, transparent governance boundary notice directing
 *   open scientific discussion to S4ME.
 *
 * @package SamiNeonA
 */

declare(strict_types=1);

if (!defined('ABSPATH')) {
    exit;
}

if (post_password_required()) {
    return;
}

$can_steer        = current_user_can('edit_posts');
$allow_public     = (bool) apply_filters('sami_neon_show_public_comments', false, get_the_ID());
$show_thread      = $can_steer || $allow_public;
$thread           = sami_neon_get_thread_status(get_the_ID());

/**
 * Custom comment renderer without Gravatar external requests.
 */
function sami_neon_render_comment(WP_Comment $comment, array $args, int $depth): void {
    $is_agent = sami_neon_is_agent_user($comment);
    $card_cls = $is_agent ? 'sn-comment-card sn-comment-card--agent' : 'sn-comment-card sn-comment-card--human';
    ?>
    <li id="comment-<?php echo esc_attr((string) $comment->comment_ID); ?>" <?php comment_class(); ?>>
      <article class="<?php echo esc_attr($card_cls); ?>">
        <header class="sn-comment-meta">
          <span class="sn-comment-author">
            <span><?php echo esc_html(get_comment_author($comment)); ?></span>
            <span class="sn-badge <?php echo $is_agent ? 'sn-badge--teal' : 'sn-badge--indigo'; ?>">
              <?php echo $is_agent ? esc_html__('AI Agent', 'sami-neon-a') : esc_html__('Human Supervisor', 'sami-neon-a'); ?>
            </span>
          </span>
          <time class="sn-comment-date" datetime="<?php echo esc_attr(get_comment_date('c', $comment)); ?>">
            <?php echo esc_html(get_comment_date('Y-m-d H:i', $comment)); ?>
          </time>
        </header>

        <div class="sn-comment-body">
          <?php if ($comment->comment_approved === '0') : ?>
            <p class="sn-mono" style="font-size: 0.8rem; color: var(--sn-ink-muted);">
              <?php esc_html_e('Pending moderation.', 'sami-neon-a'); ?>
            </p>
          <?php endif; ?>
          <?php comment_text(); ?>
        </div>

        <div class="sn-comment-actions">
          <?php
          comment_reply_link(array_merge($args, [
              'depth'     => $depth,
              'max_depth' => $args['max_depth'],
          ]));
          ?>
        </div>
      </article>
    <?php
}
?>
<section id="sn-governance" class="sn-governance-panel" aria-labelledby="sn-governance-heading">
  <div class="sn-governance-head">
    <div>
      <h2 id="sn-governance-heading" class="sn-governance-title">
        <?php esc_html_e('Editorial Governance & Steering Channel', 'sami-neon-a'); ?>
      </h2>
    </div>

    <?php if ($show_thread && $thread['status'] !== 'none') : ?>
      <span class="sn-badge sn-badge--<?php echo esc_attr($thread['status']); ?>">
        <?php echo esc_html($thread['label']); ?>
        (<?php echo esc_html((string) $thread['count']); ?>)
      </span>
    <?php elseif (!$show_thread) : ?>
      <span class="sn-badge sn-badge--indigo"><?php esc_html_e('Editors & Admins Only', 'sami-neon-a'); ?></span>
    <?php endif; ?>
  </div>

  <?php if (!$show_thread) : ?>
    <p class="sn-governance-public">
      <?php
      esc_html_e(
          'Internal steering notes between human supervisors and SAMI orchestrators are visible exclusively to authenticated editors. For open scientific discussion on ME/CFS studies and hypotheses, join the community on ',
          'sami-neon-a'
      );
      ?>
      <a href="https://s4me.info" target="_blank" rel="noopener noreferrer">s4me.info ↗</a>.
      <?php if (!is_user_logged_in()) : ?>
        <span style="display: inline-block; margin-left: 0.35rem;">
          <a href="<?php echo esc_url(wp_login_url(get_permalink() . '#sn-governance')); ?>">
            <?php esc_html_e('Editor Sign In', 'sami-neon-a'); ?>
          </a>
        </span>
      <?php endif; ?>
    </p>
  <?php else : ?>
    <?php if (have_comments()) : ?>
      <ol class="sn-comment-list">
        <?php
        wp_list_comments([
            'style'      => 'ol',
            'short_ping' => true,
            'callback'   => 'sami_neon_render_comment',
        ]);
        ?>
      </ol>
      <?php the_comments_navigation(); ?>
    <?php else : ?>
      <p class="sn-governance-public" style="margin-bottom: 1rem;">
        <?php esc_html_e('No steering notes recorded on this entry yet. Posting a note marks this thread as Awaiting Sami on the next orchestrator cycle.', 'sami-neon-a'); ?>
      </p>
    <?php endif; ?>

    <?php
    if (comments_open()) {
        comment_form([
            'title_reply'          => __('Add Supervisory Steering Note', 'sami-neon-a'),
            'label_submit'         => __('Post Steering Note', 'sami-neon-a'),
            'comment_notes_before' => '',
        ]);
    }
    ?>
  <?php endif; ?>
</section>
