<?php
/**
 * Apana Insurance child theme for Astra.
 * Every page renders with the Apana shell (strip, header, footer, call bar) around its own content.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }

define( 'APANA_VER', '1.1.7' );
require_once __DIR__ . '/inc/leads.php';

/** Page slug => view key used by the site script (only where they differ). */
function apana_view_for( $post ) {
	$map  = array( 'home' => 'home', 'medicare-plan-review' => 'plan-review', 'privacy-policy' => 'privacy', 'terms-and-conditions' => 'terms' );
	$slug = $post ? $post->post_name : '';
	if ( is_front_page() ) { return 'home'; }
	return isset( $map[ $slug ] ) ? $map[ $slug ] : $slug;
}

function apana_is_shell() {
	return is_page() || is_front_page() || apana_is_blog();
}

/** Posts, post archives, search and 404 use the Apana blog template. */
function apana_is_blog() {
	return is_singular( 'post' ) || is_home() || is_archive() || is_search() || is_404();
}

/** Card text: a page's lede (pages are Custom HTML, so their auto excerpt is the breadcrumb), else the post excerpt. */
function apana_card_excerpt( $post ) {
	if ( 'page' === $post->post_type && preg_match( '/<p class="lede">(.*?)<\/p>/s', $post->post_content, $m ) ) {
		return wp_trim_words( wp_strip_all_tags( $m[1] ), 26 );
	}
	return wp_trim_words( wp_strip_all_tags( get_the_excerpt( $post ) ), 26 );
}

/* Archive headings read "Medicare Advantage", not "Category: Medicare Advantage". */
add_filter( 'get_the_archive_title_prefix', '__return_empty_string' );

add_filter( 'template_include', function ( $template ) {
	if ( apana_is_blog() ) {
		$t = get_stylesheet_directory() . '/apana-blog.php';
		if ( file_exists( $t ) ) { return $t; }
	}
	if ( apana_is_shell() ) {
		$t = get_stylesheet_directory() . '/apana-page.php';
		if ( file_exists( $t ) ) { return $t; }
	}
	return $template;
}, 1000 );

add_action( 'wp_enqueue_scripts', function () {
	if ( ! apana_is_shell() ) { return; }
	wp_enqueue_style( 'apana-fonts', 'https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400..700&display=swap', array(), null );
	wp_enqueue_style( 'apana', get_stylesheet_directory_uri() . '/assets/apana.css', array(), APANA_VER );
	wp_enqueue_script( 'apana', get_stylesheet_directory_uri() . '/assets/apana.js', array(), APANA_VER, true );
}, 20 );

/* Keep Astra's and the block library's global styles off Apana pages so the design renders as built. */
add_action( 'wp_enqueue_scripts', function () {
	if ( ! apana_is_shell() ) { return; }
	foreach ( array( 'astra-theme-css', 'astra-addon-css', 'global-styles', 'wp-block-library', 'wp-block-library-theme', 'classic-theme-styles' ) as $h ) {
		wp_dequeue_style( $h );
	}
}, 100 );

add_action( 'wp_head', function () {
	if ( ! is_front_page() ) { return; }
	$f = get_stylesheet_directory() . '/parts/schema.json';
	if ( file_exists( $f ) ) {
		echo "<script type=\"application/ld+json\">\n" . file_get_contents( $f ) . "\n</script>\n"; // phpcs:ignore
	}
}, 5 );

add_action( 'after_setup_theme', function () {
	add_theme_support( 'title-tag' );
}, 20 );

/* Old URLs from the previous site: send them to the new pages. */
add_action( 'template_redirect', function () {
	if ( ! is_404() ) { return; }
	$map  = array( 'connect' => '/contact/', 'home-2' => '/', 'about-2' => '/about/', 'articles-2' => '/articles/' );
	$path = trim( wp_parse_url( $_SERVER['REQUEST_URI'], PHP_URL_PATH ), '/' );
	if ( isset( $map[ $path ] ) ) {
		wp_safe_redirect( home_url( $map[ $path ] ), 301 );
		exit;
	}
} );

/* Page <title> = the view's data-title (same as the browser shows after the JS runs). */
function apana_view_title( $title ) {
	if ( ! is_singular( 'page' ) && ! is_front_page() ) { return $title; }
	$post = get_queried_object();
	if ( $post && isset( $post->post_content ) && preg_match( '/data-title="([^"]+)"/', $post->post_content, $m ) ) {
		return html_entity_decode( $m[1], ENT_QUOTES ) . ' | Apana Insurance';
	}
	return $title;
}
add_filter( 'pre_get_document_title', 'apana_view_title', 99 );
add_filter( 'wpseo_title', 'apana_view_title', 99 );
add_filter( 'wpseo_opengraph_title', 'apana_view_title', 99 );

/* WP Rocket: run the site script straight away (its "delay JS" left forms blank until the visitor moved the mouse). */
add_filter( 'rocket_delay_js_exclusions', function ( $list ) {
	$list[] = '/apana-astra-child/assets/apana.js';
	$list[] = 'APANA_FORMS';
	return $list;
} );
