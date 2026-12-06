<?php
/**
 * Apana shell for blog posts, post archives (category, tag, author, date, search) and the 404 page.
 * Same strip, header, closing band, footer and call bar as the pages; the body is built here.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }
$apana_dir = get_stylesheet_directory() . '/parts/';
$apana_phone = '(561) 918-2999';

if ( is_404() ) {
	$apana_title = 'Page not found';
} elseif ( is_singular() ) {
	$apana_title = single_post_title( '', false );
} elseif ( is_search() ) {
	$apana_title = 'Search results for “' . get_search_query( false ) . '”';
} elseif ( is_home() ) {
	$apana_title = 'Articles';
} else {
	$apana_title = wp_strip_all_tags( get_the_archive_title() );
}
?><!doctype html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#090c2b">
<meta name="color-scheme" content="only light">
<?php wp_head(); ?>
</head>
<body <?php body_class( 'apana' ); ?> data-apana-view="blog">
<?php
wp_body_open();
echo file_get_contents( $apana_dir . 'shell-top.html' ); // phpcs:ignore
?>
<main data-view="blog" data-title="<?php echo esc_attr( $apana_title ); ?>">
<?php if ( is_404() ) : ?>
  <section class="page-head"><div class="wrap">
    <p class="crumbs"><a href="/">Home</a> / Page not found</p>
    <h1>We couldn't find that page.</h1>
    <p class="lede">It may have moved when we rebuilt the site. Our guides below cover the questions we hear most, or you can call a licensed agent.</p>
  </div></section>
  <section class="band"><div class="wrap stack-lg">
    <p class="links-line"><a class="link-cta" href="/turning-65/"><b>Turning 65 <span class="arrow">→</span></b></a><a class="link-cta" href="/medicare-plan-review/"><b>Already on Medicare <span class="arrow">→</span></b></a><a class="link-cta" href="/medicare-advantage/"><b>Medicare Advantage <span class="arrow">→</span></b></a><a class="link-cta" href="/medicare-supplement/"><b>Medicare Supplement <span class="arrow">→</span></b></a><a class="link-cta" href="/faq/"><b>Medicare questions <span class="arrow">→</span></b></a></p>
    <div class="cta-line"><p>Prefer to talk it through? Call us Monday to Friday, 9 AM to 5 PM.</p><a class="btn btn-primary" href="tel:+15619182999">Call <?php echo esc_html( $apana_phone ); ?></a></div>
  </div></section>
<?php elseif ( is_singular() ) : ?>
<?php while ( have_posts() ) : the_post(); ?>
  <section class="page-head"><div class="wrap">
    <p class="crumbs"><a href="/">Home</a> / <a href="/articles/">Articles</a> / <span><?php echo esc_html( get_the_title() ); ?></span></p>
    <h1><?php the_title(); ?></h1>
    <p class="byline">By <?php echo esc_html( get_the_author() ); ?>. Published <?php echo esc_html( get_the_date( 'F j, Y' ) ); ?>.</p>
  </div></section>
  <section class="band"><div class="wrap article">
    <div class="article-main post-body"><?php the_content(); ?></div>
    <aside class="aside"><div data-form="stub"></div></aside>
  </div></section>
<?php endwhile; ?>
<?php else : ?>
  <section class="page-head"><div class="wrap">
    <p class="crumbs"><a href="/">Home</a> / <a href="/articles/">Articles</a> / <span><?php echo esc_html( $apana_title ); ?></span></p>
    <h1><?php echo esc_html( $apana_title ); ?></h1>
    <?php $apana_desc = is_search() ? '' : wp_strip_all_tags( get_the_archive_description() ); if ( $apana_desc ) : ?><p class="lede"><?php echo esc_html( $apana_desc ); ?></p><?php endif; ?>
  </div></section>
  <section class="band"><div class="wrap stack-lg">
  <?php if ( have_posts() ) : ?>
    <div class="post-grid">
    <?php while ( have_posts() ) : the_post(); ?>
      <article class="cost post-card">
        <?php $apana_is_page = ( 'page' === get_post_type() ); ?>
        <span class="post-date"><?php echo $apana_is_page ? 'Page' : esc_html( get_the_date( 'F j, Y' ) ); ?></span>
        <h2><a href="<?php the_permalink(); ?>"><?php the_title(); ?></a></h2>
        <p><?php echo esc_html( apana_card_excerpt( get_post() ) ); ?></p>
        <a class="link-cta" href="<?php the_permalink(); ?>" aria-hidden="true" tabindex="-1"><b><?php echo $apana_is_page ? 'Open the page' : 'Read the article'; ?> <span class="arrow">→</span></b></a>
      </article>
    <?php endwhile; ?>
    </div>
    <?php
    $apana_pages = paginate_links( array( 'type' => 'list', 'prev_text' => 'Newer', 'next_text' => 'Older' ) );
    if ( $apana_pages ) { echo '<nav class="post-pages" aria-label="More articles">' . $apana_pages . '</nav>'; } // phpcs:ignore
    ?>
  <?php else : ?>
    <p class="notice"><b>Nothing here yet.</b> Our guides answer the questions we hear most.</p>
    <p class="links-line"><a class="link-cta" href="/turning-65/"><b>Turning 65 <span class="arrow">→</span></b></a><a class="link-cta" href="/medicare-plan-review/"><b>Already on Medicare <span class="arrow">→</span></b></a><a class="link-cta" href="/faq/"><b>Medicare questions <span class="arrow">→</span></b></a></p>
  <?php endif; ?>
  </div></section>
<?php endif; ?>
</main>
<?php
echo file_get_contents( $apana_dir . 'shell-bottom.html' ); // phpcs:ignore
wp_footer();
?>
</body>
</html>
