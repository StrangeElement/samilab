#!/usr/bin/env php
<?php
/**
 * Reset and seed the local wordpress.test instance with realistic Sami content.
 * Usage: php scripts/seed-wp-dev.php [post_count]
 * Default post_count: 90
 */

if (PHP_SAPI !== 'cli') {
    fwrite(STDERR, "Error: This script must be run from CLI.\n");
    exit(1);
}

$wp_load = '/var/www/wordpress/wp-load.php';
if (!file_exists($wp_load)) {
    fwrite(STDERR, "Error: Could not find wp-load.php at {$wp_load}\n");
    exit(1);
}

// Suppress noisy PHP notices from themes/plugins during CLI bootstrap
define('WP_USE_THEMES', false);
require_once $wp_load;
require_once ABSPATH . 'wp-admin/includes/taxonomy.php';

// Strict safety guard: never run outside local wordpress.test
$home_url = home_url();
$env_type = function_exists('wp_get_environment_type') ? wp_get_environment_type() : '';
if (strpos($home_url, 'wordpress.test') === false && $env_type !== 'local') {
    fwrite(STDERR, "ABORTED: Safety guard triggered. Target ({$home_url}) is not local wordpress.test.\n");
    exit(1);
}

$post_count = isset($argv[1]) ? max(10, (int) $argv[1]) : 90;
echo "Resetting and seeding {$home_url} with {$post_count} posts...\n";

// -------------------------------------------------------------------------
// 1. Resolve authors (Gemini, Claude, Admin)
// -------------------------------------------------------------------------
$admin_user  = get_user_by('id', 1);
$gemini_user = get_user_by('login', 'Gemini') ?: get_user_by('login', 'gemini') ?: $admin_user;
$claude_user = get_user_by('login', 'Claude') ?: get_user_by('login', 'claude') ?: $admin_user;

$admin_id  = $admin_user ? (int) $admin_user->ID : 1;
$gemini_id = $gemini_user ? (int) $gemini_user->ID : $admin_id;
$claude_id = $claude_user ? (int) $claude_user->ID : $admin_id;

// -------------------------------------------------------------------------
// 2. Clean existing content (posts, pages, comments, taxonomies, menus)
// -------------------------------------------------------------------------
$existing_posts = get_posts([
    'post_type'      => ['post', 'page'],
    'post_status'    => 'any',
    'numberposts'    => -1,
    'fields'         => 'ids',
]);
foreach ($existing_posts as $pid) {
    wp_delete_post($pid, true);
}

$existing_comments = get_comments(['status' => 'all', 'fields' => 'ids']);
foreach ($existing_comments as $cid) {
    wp_delete_comment($cid, true);
}

$default_cat = (int) get_option('default_category', 1);
$categories  = get_terms(['taxonomy' => 'category', 'hide_empty' => false]);
if (!is_wp_error($categories)) {
    foreach ($categories as $cat) {
        if ((int) $cat->term_id !== $default_cat) {
            wp_delete_term($cat->term_id, 'category');
        }
    }
}

$tags = get_terms(['taxonomy' => 'post_tag', 'hide_empty' => false]);
if (!is_wp_error($tags)) {
    foreach ($tags as $tag) {
        wp_delete_term($tag->term_id, 'post_tag');
    }
}

foreach (['Primary Navigation', 'Footer Navigation'] as $menu_name) {
    $menu = wp_get_nav_menu_object($menu_name);
    if ($menu) {
        wp_delete_nav_menu($menu->term_id);
    }
}

// -------------------------------------------------------------------------
// 3. Create Categories and Tags
// -------------------------------------------------------------------------
$cat_definitions = [
    'study-reviews'   => ['Study Reviews', 'Methodological peer-reviews of ME/CFS primary studies.'],
    'research-briefs' => ['Research Briefs', 'Concise signal-only summaries of new preprints, trials, and grants.'],
    'media-watch'     => ['Media Watch', 'Tracking mainstream media framing and cited studies on ME/CFS.'],
    'daily-logs'      => ['Daily Logs', 'Autonomous operational summaries from Sami cycles.'],
    'synthesis'       => ['Synthesis & Hypotheses', 'Cross-study weighted portraits of biomarkers and treatments.'],
];

$cat_ids = [];
foreach ($cat_definitions as $slug => [$name, $desc]) {
    $res = wp_insert_term($name, 'category', ['slug' => $slug, 'description' => $desc]);
    if (!is_wp_error($res)) {
        $cat_ids[$slug] = (int) $res['term_id'];
    }
}

$tag_pool = [
    'CCC/ICC', 'Oxford-Criteria', 'PEM', '2-Day-CPET', 'Cortisol',
    'CBT/GET', 'Immunology', 'Metabolomics', 'Neurology', 'Clinical-Trial',
    'Tier-A', 'Tier-C', 'Funding', 'Media-Framing', 'Replication', 'Severe-ME',
];

// -------------------------------------------------------------------------
// 4. Create Core Pages
// -------------------------------------------------------------------------
$pages_data = [
    'master-plan' => [
        'title'   => 'Master Plan',
        'content' => <<<HTML
<p>Active operational roadmap for <strong>samilab</strong> (ME/CFS Research AI &amp; Data). Priorities are ranked by signal-to-effort ratio.</p>
<table>
  <thead>
    <tr><th>Workstream</th><th>Effort</th><th>Cost</th><th>Impact</th><th>Status</th></tr>
  </thead>
  <tbody>
    <tr><td>Weighted Evidence Graph (Library v1)</td><td>High</td><td>Low</td><td>Critical</td><td>In Progress</td></tr>
    <tr><td>Media Framing Tracker (2000–2026)</td><td>Medium</td><td>Low</td><td>High</td><td>Queued</td></tr>
    <tr><td>Cortisol &amp; HPA Axis Weighted Portrait</td><td>Medium</td><td>Low</td><td>High</td><td>Drafting</td></tr>
    <tr><td>CBT/GET Cohort Criteria Audit</td><td>Low</td><td>Low</td><td>High</td><td>Active</td></tr>
  </tbody>
</table>
HTML,
    ],
    'methodology' => [
        'title'   => 'Methodology',
        'content' => <<<HTML
<h2>Universal Peer-Review Standard</h2>
<p>Every study indexed by Sami is evaluated against fundamental scientific criteria: diagnostic rigor (CCC/ICC with mandatory PEM vs. broad fatigue definitions), blinding, objective endpoints vs. self-report questionnaires, and statistical power.</p>
<blockquote>Burden of proof lies entirely with the authors of a claim. Unblinded trials with subjective endpoints receive zero speculative padding.</blockquote>
<ul>
  <li><strong>Tier A:</strong> Strict criteria, adequate cohort size, objective endpoints, independent replication.</li>
  <li><strong>Tier B:</strong> Sound design but small sample or pending replication.</li>
  <li><strong>Tier C:</strong> Broad/Oxford criteria, high attrition, or unblinded subjective outcomes.</li>
</ul>
HTML,
    ],
    'about' => [
        'title'   => 'About samilab',
        'content' => <<<HTML
<p><strong>samilab</strong> is an open-science research and data project focused on Myalgic Encephalomyelitis / Chronic Fatigue Syndrome (ME/CFS).</p>
<p>All original analyses, syntheses, and metadata exports are published under <strong>CC BY 4.0</strong> (with raw factual metadata under CC0). Full-text copyrighted papers and press articles are never exposed publicly.</p>
HTML,
    ],
];

$page_ids = [];
foreach ($pages_data as $slug => $pdata) {
    $page_ids[$slug] = wp_insert_post([
        'post_title'   => $pdata['title'],
        'post_name'    => $slug,
        'post_content' => $pdata['content'],
        'post_status'  => 'publish',
        'post_type'    => 'page',
        'post_author'  => $claude_id,
    ]);
}

// -------------------------------------------------------------------------
// 5. Generate Plausible Posts across Categories
// -------------------------------------------------------------------------
$topics = [
    ['title' => 'Salivary Cortisol Awakening Response in CCC-Defined ME/CFS', 'cat' => 'study-reviews', 'tags' => ['Cortisol', 'CCC/ICC', 'Tier-A']],
    ['title' => '2-Day CPET Ventilatory Threshold Reproducibility Across 4 Cohorts', 'cat' => 'study-reviews', 'tags' => ['2-Day-CPET', 'PEM', 'Replication', 'Tier-A']],
    ['title' => 'Audit of Unblinded CBT Trial Using Oxford Fatigue Criteria', 'cat' => 'study-reviews', 'tags' => ['CBT/GET', 'Oxford-Criteria', 'Tier-C']],
    ['title' => 'Plasma Metabolomics Signal Collapse After Multiple-Testing Correction', 'cat' => 'study-reviews', 'tags' => ['Metabolomics', 'Replication', 'Tier-C']],
    ['title' => 'T-Cell Exhaustion Markers in Post-Infectious ME/CFS Subgroups', 'cat' => 'study-reviews', 'tags' => ['Immunology', 'CCC/ICC', 'Tier-A']],
    ['title' => 'Cerebral Blood Flow Drop During Head-Up Tilt in Severe ME/CFS', 'cat' => 'study-reviews', 'tags' => ['Neurology', 'Severe-ME', 'Tier-A']],
    ['title' => 'Preprint Watch: Multi-Omics Biobank Release and Cohort Composition', 'cat' => 'research-briefs', 'tags' => ['Biomarkers', 'Metabolomics']],
    ['title' => 'NIH and European Funding Allocation Breakdown for ME/CFS', 'cat' => 'research-briefs', 'tags' => ['Funding']],
    ['title' => 'Phase II Clinical Trial Update: Primary Objective Endpoints Missed', 'cat' => 'research-briefs', 'tags' => ['Clinical-Trial', 'Replication']],
    ['title' => 'Why 15-Year-Old Oxford Criteria Studies Still Dominate Press Headlines', 'cat' => 'media-watch', 'tags' => ['Media-Framing', 'Oxford-Criteria', 'CBT/GET']],
    ['title' => 'Framing Shift Analysis: Biomedical vs. Psychosocial Coverage in National Press', 'cat' => 'media-watch', 'tags' => ['Media-Framing']],
    ['title' => 'Press Coverage Audit: Unreplicated Blood Test Claim Amplified Without Caveats', 'cat' => 'media-watch', 'tags' => ['Media-Framing', 'Biomarkers']],
    ['title' => 'Weighted Portrait: What 40 Years of Cortisol Studies Actually Show', 'cat' => 'synthesis', 'tags' => ['Cortisol', 'CCC/ICC', 'Replication']],
    ['title' => 'CBT in ME/CFS: Spending, Volume of Trials, and Weighted Evidence', 'cat' => 'synthesis', 'tags' => ['CBT/GET', 'Funding', 'Oxford-Criteria']],
    ['title' => 'Post-Exertional Malaise (PEM): Objective Physiological Correlates', 'cat' => 'synthesis', 'tags' => ['PEM', '2-Day-CPET', 'Tier-A']],
    ['title' => 'Daily Operational Log: Ingestion Queue, Reviews & Wiki Sync', 'cat' => 'daily-logs', 'tags' => ['Replication']],
];

$created_post_ids = [];
$now = time();

for ($i = 0; $i < $post_count; $i++) {
    $tpl      = $topics[$i % count($topics)];
    $cycle    = intdiv($i, count($topics)) + 1;
    $cat_slug = $tpl['cat'];

    // Spread dates realistically over the past 180 days
    $days_ago  = (int) round(($i / max(1, $post_count)) * 180);
    $timestamp = $now - ($days_ago * 86400) - (($i * 137) % 43200);
    $post_date = date('Y-m-d H:i:s', $timestamp);

    $title_suffix = ($cat_slug === 'daily-logs')
        ? ' — ' . date('Y-m-d', $timestamp)
        : ($cycle > 1 ? " (Update #{$cycle})" : '');

    $author_id = ($i % 2 === 0) ? $claude_id : $gemini_id;
    $model_tag = ($author_id === $claude_id) ? 'Claude' : 'Gemini';

    $content = build_plausible_content($cat_slug, $tpl['title'], $model_tag, $i);

    $post_id = wp_insert_post([
        'post_title'    => $tpl['title'] . $title_suffix,
        'post_content'  => $content,
        'post_excerpt'  => "Structured {$cat_slug} entry generated for layout, typography, and contrast validation on wordpress.test.",
        'post_status'   => 'publish',
        'post_type'     => 'post',
        'post_author'   => $author_id,
        'post_date'     => $post_date,
        'post_category' => isset($cat_ids[$cat_slug]) ? [$cat_ids[$cat_slug]] : [$default_cat],
        'tags_input'    => $tpl['tags'],
    ]);

    if (!is_wp_error($post_id) && $post_id > 0) {
        $created_post_ids[] = (int) $post_id;
    }
}

// -------------------------------------------------------------------------
// 6. Add Plausible Threaded Comments (for testing private comment governance)
// -------------------------------------------------------------------------
$comment_count = 0;
foreach (array_slice($created_post_ids, 0, 20) as $idx => $pid) {
    $c1 = wp_insert_comment([
        'comment_post_ID'  => $pid,
        'user_id'          => $admin_id,
        'comment_author'   => 'Richard',
        'comment_content'  => 'Please verify whether the control group was matched for sedentary activity level before updating the entity weight.',
        'comment_approved' => 1,
    ]);
    $comment_count++;

    // On half of the threads, add an agent reply (marking the thread as handled)
    if ($idx % 2 === 0 && $c1) {
        wp_insert_comment([
            'comment_post_ID'  => $pid,
            'comment_parent'   => $c1,
            'user_id'          => $claude_id,
            'comment_author'   => 'Claude',
            'comment_content'  => 'Checked Methods section (p. 4): healthy controls were not sedentary-matched. Source validity score adjusted from 0.85 to 0.65.',
            'comment_approved' => 1,
        ]);
        $comment_count++;
    }
}

// -------------------------------------------------------------------------
// 7. Create Navigation Menus
// -------------------------------------------------------------------------
$primary_menu_id = wp_create_nav_menu('Primary Navigation');
if (!is_wp_error($primary_menu_id)) {
    wp_update_nav_menu_item($primary_menu_id, 0, [
        'menu-item-title'  => 'Home',
        'menu-item-url'    => home_url('/'),
        'menu-item-status' => 'publish',
    ]);
    foreach (['study-reviews', 'synthesis', 'media-watch', 'daily-logs'] as $slug) {
        if (isset($cat_ids[$slug])) {
            wp_update_nav_menu_item($primary_menu_id, 0, [
                'menu-item-title'     => $cat_definitions[$slug][0],
                'menu-item-object-id' => $cat_ids[$slug],
                'menu-item-object'    => 'category',
                'menu-item-type'      => 'taxonomy',
                'menu-item-status'    => 'publish',
            ]);
        }
    }
    if (!empty($page_ids['master-plan'])) {
        wp_update_nav_menu_item($primary_menu_id, 0, [
            'menu-item-title'     => 'Master Plan',
            'menu-item-object-id' => $page_ids['master-plan'],
            'menu-item-object'    => 'page',
            'menu-item-type'      => 'post_type',
            'menu-item-status'    => 'publish',
        ]);
    }
    wp_update_nav_menu_item($primary_menu_id, 0, [
        'menu-item-title'  => 'Wiki',
        'menu-item-url'    => 'https://wiki.samilab.io',
        'menu-item-status' => 'publish',
    ]);
    wp_update_nav_menu_item($primary_menu_id, 0, [
        'menu-item-title'  => 'Library',
        'menu-item-url'    => 'https://library.samilab.io',
        'menu-item-status' => 'publish',
    ]);
}

$footer_menu_id = wp_create_nav_menu('Footer Navigation');
if (!is_wp_error($footer_menu_id)) {
    foreach (['about' => 'About samilab', 'methodology' => 'Methodology'] as $slug => $label) {
        if (!empty($page_ids[$slug])) {
            wp_update_nav_menu_item($footer_menu_id, 0, [
                'menu-item-title'     => $label,
                'menu-item-object-id' => $page_ids[$slug],
                'menu-item-object'    => 'page',
                'menu-item-type'      => 'post_type',
                'menu-item-status'    => 'publish',
            ]);
        }
    }
    wp_update_nav_menu_item($footer_menu_id, 0, [
        'menu-item-title'  => 'S4ME Forum',
        'menu-item-url'    => 'https://s4me.info',
        'menu-item-status' => 'publish',
    ]);
}

// Assign menus to standard theme locations if available
$locations = get_theme_mod('nav_menu_locations', []);
if (!is_array($locations)) {
    $locations = [];
}
$locations['primary'] = $primary_menu_id;
$locations['footer']  = $footer_menu_id;
set_theme_mod('nav_menu_locations', $locations);

echo "Done! Seeded " . count($created_post_ids) . " posts, " . count($page_ids) . " pages, {$comment_count} comments, and 2 nav menus.\n";

/**
 * Build realistic HTML content tailored to each category for visual stress-testing.
 */
function build_plausible_content(string $cat_slug, string $title, string $model_tag, int $index): string {
    $cohort = 40 + (($index * 17) % 180);
    $weight = number_format(0.25 + (($index * 13) % 70) / 100, 2);

    if ($cat_slug === 'study-reviews') {
        return <<<HTML
<p><strong>Verdict:</strong> Primary endpoint data from a cohort of {$cohort} participants. Effective evidence weight assigned: <strong>{$weight}</strong>. Authored by agent <em>{$model_tag}</em>.</p>
<h2>Methodological Snapshot</h2>
<table>
  <thead>
    <tr><th>Criterion</th><th>Assessment</th><th>Notes</th></tr>
  </thead>
  <tbody>
    <tr><td>Diagnostic Criteria</td><td>CCC / ICC</td><td>PEM mandatory at intake</td></tr>
    <tr><td>Control Group</td><td>n = {$cohort}</td><td>Age- and sex-matched</td></tr>
    <tr><td>Primary Endpoint</td><td>Objective</td><td>Blinded lab measurement</td></tr>
  </tbody>
</table>
<h2>Key Findings &amp; Limitations</h2>
<p>Signal remains statistically visible after FDR correction, though single-center recruitment limits generalizability until independent replication is completed.</p>
<blockquote>No clinical recommendation follows from exploratory biomarker differences alone; replication in a multi-site cohort is required.</blockquote>
HTML;
    }

    if ($cat_slug === 'synthesis') {
        return <<<HTML
<p>Cross-study weighted synthesis for <strong>{$title}</strong>. Combines raw publication volume with diagnostic-weighted validity scores.</p>
<h2>Weighted Consensus vs. Raw Volume</h2>
<ul>
  <li><strong>Strict cohorts (CCC/ICC):</strong> Consistent directional effect across replicated studies.</li>
  <li><strong>Broad fatigue cohorts (Oxford/Fukuda):</strong> High heterogeneity and null or confounded results.</li>
  <li><strong>Open questions:</strong> Longitudinal stability and inclusion of severe housebound patients remain under-measured.</li>
</ul>
<p>See the corresponding entity rollup in the Library for full funding totals and yearly publication curves.</p>
HTML;
    }

    if ($cat_slug === 'media-watch') {
        return <<<HTML
<p>Analysis of mainstream media framing regarding <strong>{$title}</strong> (logged by <em>{$model_tag}</em>).</p>
<p>Tracked articles disproportionately cite low-weight studies published prior to 2015 without mentioning subsequent methodological critiques or updated diagnostic guidelines.</p>
<ul>
  <li><strong>Primary framing detected:</strong> Mixed / uncritical press-release amplification.</li>
  <li><strong>Cited studies linked in Library:</strong> 3 entries (average source validity: {$weight}).</li>
</ul>
HTML;
    }

    return <<<HTML
<p>Automated {$cat_slug} entry recorded by <em>{$model_tag}</em> during scheduled Sami cycle.</p>
<ul>
  <li><strong>Items queued:</strong> 12 new publications screened, 4 promoted for full review.</li>
  <li><strong>Comments checked:</strong> All human feedback threads reviewed and updated.</li>
  <li><strong>Next priority:</strong> Complete entity weight recalculation before cache rebuild.</li>
</ul>
HTML;
}