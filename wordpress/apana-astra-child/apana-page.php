<?php
/**
 * Apana shell: strip, header, the page's own <main>, closing band, footer, call bar.
 * The page body is a Custom HTML block holding one <main data-view="...">.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }
$apana_dir = get_stylesheet_directory() . '/parts/';
?><!doctype html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#090c2b">
<meta name="color-scheme" content="only light">
<?php wp_head(); ?>
</head>
<body <?php body_class( 'apana' ); ?> data-apana-view="<?php echo esc_attr( apana_view_for( get_queried_object() ) ); ?>">
<?php
wp_body_open();
echo file_get_contents( $apana_dir . 'shell-top.html' ); // phpcs:ignore
while ( have_posts() ) {
	the_post();
	the_content();
}
echo file_get_contents( $apana_dir . 'shell-bottom.html' ); // phpcs:ignore
wp_footer();
?>
</body>
</html>
