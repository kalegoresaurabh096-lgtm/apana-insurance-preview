<?php
/**
 * SEO layer for the Apana child theme (works with Yoast SEO).
 *
 * - Search titles and meta descriptions per page (a description set in Yoast still wins).
 * - One branded share image (Open Graph / X) for every page instead of the old stock photo.
 * - Yoast's Organization node becomes a full InsuranceAgency (address, geo, hours, towns served,
 *   founder, licensed agents), replacing the separate home-page schema block.
 * - Person nodes for the three licensed agents on the About page.
 * - Site icon, robots.txt sitemap line, and tidy titles for blog posts.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }

const APANA_SITE = 'https://apanainsurance.com';

/** Slug => [search title (brand is added), meta description or '']. */
function apana_seo_pages() {
	return array(
		'home'                       => array( 'Medicare Agents in Broward and Palm Beach', '' ),
		'about'                      => array( 'About Our Medicare Agents in Boca Raton', '' ),
		'contact'                    => array( 'Contact a Medicare Agent in Boca Raton', '' ),
		'turning-65'                 => array( 'Turning 65 in Broward or Palm Beach', '' ),
		'medicare-advantage'         => array( 'Medicare Advantage in Broward and Palm Beach', '' ),
		'medicare-supplement'        => array( 'Medicare Supplement (Medigap) Plans in Florida', '' ),
		'prescription-costs'         => array( 'Medicare Drug Costs in 2027: The $2,400 Cap', '' ),
		'working-past-65'            => array( 'Working Past 65: When to Sign Up for Medicare', '' ),
		'what-medicare-doesnt-cover' => array( 'What Medicare Doesn’t Cover: Your Options', '' ),
		'medicare-and-medicaid'      => array( 'Medicare and Medicaid in Florida: Using Both', '' ),
		'medicare-plan-review'       => array( 'Medicare Plan Review in Broward and Palm Beach', '' ),
		'veterans'                   => array( 'Medicare for Veterans in Broward and Palm Beach', '' ),
		'seminars'                   => array( 'Free Medicare Seminars in Broward and Palm Beach', '' ),
		'faq'                        => array( 'Ask a Medicare Question: Answers for 2027', '' ),
		'articles'                   => array( 'Medicare Articles and Guides', 'Medicare articles from licensed agents in Boca Raton, reviewed and dated: enrollment, costs, Medicaid and more for Broward and Palm Beach residents.' ),
		'other-insurance'            => array( 'Long-Term Care, Life and Critical Illness Insurance', '' ),
		'retirement-income'          => array( 'Retirement Income and Annuities in Florida', '' ),
		'privacy-policy'             => array( 'Privacy Policy', 'How Apana Insurance collects, uses and protects your personal information when you use this website, call us or ask for help with Medicare.' ),
		'terms-and-conditions'       => array( 'Terms and Conditions', 'The terms and conditions for using the Apana Insurance website and its services.' ),
		'cookie-policy'              => array( 'Cookie Policy', 'Which cookies the Apana Insurance website uses, why we use them, and how to change your cookie choices.' ),
		'disclaimer'                 => array( 'Disclaimer', 'The disclaimers that apply to the information on the Apana Insurance website.' ),
		'accessibility'              => array( 'Accessibility Statement', 'How Apana Insurance works to keep this website accessible to everyone, and how to tell us about any barrier you meet.' ),
	);
}

/** Old blog posts: descriptions where Yoast has none. Slug => description. */
function apana_seo_posts() {
	return array(
		'memorize-these-4-things-about-medicare-fraud'                          => 'Check your Medicare Summary Notice for signs of fraud. The 4 R’s of Medicare fraud: how to recognize, refuse, record and report it.',
		'how-broward-county-residents-can-apply-online-for-medicaid-in-florida' => 'Step by step: how Broward County residents can apply online for Florida Medicaid and Medicare Savings Programs, with income and resource limits.',
	);
}

function apana_seo_slug() {
	if ( is_front_page() ) { return 'home'; }
	$o = get_queried_object();
	return ( $o instanceof WP_Post ) ? $o->post_name : '';
}

function apana_seo_entry() {
	if ( ! is_singular( 'page' ) && ! is_front_page() ) { return null; }
	$map = apana_seo_pages();
	$s   = apana_seo_slug();
	return isset( $map[ $s ] ) ? $map[ $s ] : null;
}

/* ---------- Titles ---------- */
function apana_seo_title( $title ) {
	$e = apana_seo_entry();
	if ( $e ) { return $e[0] . ' | Apana Insurance'; }
	if ( is_singular( 'post' ) ) { return single_post_title( '', false ) . ' | Apana Insurance'; }
	return $title;
}
add_filter( 'pre_get_document_title', 'apana_seo_title', 120 );
add_filter( 'wpseo_title', 'apana_seo_title', 120 );
add_filter( 'wpseo_opengraph_title', 'apana_seo_title', 120 );
add_filter( 'wpseo_twitter_title', 'apana_seo_title', 120 );

/* ---------- Descriptions (only where Yoast has none) ---------- */
function apana_seo_desc( $desc ) {
	if ( '' !== trim( (string) $desc ) ) { return $desc; }
	$e = apana_seo_entry();
	if ( $e && $e[1] ) { return $e[1]; }
	if ( is_singular( 'post' ) ) {
		$p = apana_seo_posts();
		$s = apana_seo_slug();
		if ( isset( $p[ $s ] ) ) { return $p[ $s ]; }
	}
	return $desc;
}
add_filter( 'wpseo_metadesc', 'apana_seo_desc', 120 );
add_filter( 'wpseo_opengraph_desc', 'apana_seo_desc', 120 );
add_filter( 'wpseo_twitter_description', 'apana_seo_desc', 120 );

/* ---------- Share image: replace Yoast's image tags with the branded card ---------- */
add_filter( 'wpseo_frontend_presenter_classes', function ( $classes ) {
	return array_values( array_filter( $classes, function ( $c ) {
		return false === strpos( $c, 'Open_Graph\Image_Presenter' ) && false === strpos( $c, 'Twitter\Image_Presenter' );
	} ) );
} );
add_action( 'wpseo_head', function () {
	$img = get_stylesheet_directory_uri() . '/assets/apana-og.jpg';
	$alt = 'Apana Insurance: licensed Medicare agents in Broward and Palm Beach';
	printf( "<meta property=\"og:image\" content=\"%s\" />\n", esc_url( $img ) );
	echo "<meta property=\"og:image:width\" content=\"1200\" />\n<meta property=\"og:image:height\" content=\"630\" />\n<meta property=\"og:image:type\" content=\"image/jpeg\" />\n";
	printf( "<meta property=\"og:image:alt\" content=\"%s\" />\n", esc_attr( $alt ) );
	printf( "<meta name=\"twitter:image\" content=\"%s\" />\n", esc_url( $img ) );
}, 40 );

/* ---------- Schema ---------- */
function apana_seo_towns() {
	return array( 'Boca Raton', 'Boynton Beach', 'Delray Beach', 'Wellington', 'Greenacres', 'Lake Worth Beach', 'Palm Springs', 'Boca Del Mar', 'Sandalfoot Cove', 'Lantana', 'Kings Point', 'Hamptons at Boca Raton', 'Century Village', 'Whisper Walk', 'Villages at Oriole' );
}

/** The three licensed agents, as shown on the About page. */
function apana_seo_people() {
	$dir = get_stylesheet_directory_uri() . '/assets/';
	return array(
		'christopher-apana' => array( 'Christopher Apana', 'Founder and licensed insurance agent', 'W197973', '17317513', '' ),
		'aaron-gonzalez'    => array( 'Aaron Gonzalez', 'Licensed insurance agent', 'W955369', '20628036', $dir . 'aaron-apana.jpg' ),
		'ray-apana'         => array( 'Ray Apana', 'Licensed insurance agent', 'W727910', '19834321', $dir . 'bheesham-apana.jpg' ),
	);
}

function apana_seo_person_node( $key, $p ) {
	$org  = APANA_SITE . '/#organization';
	$node = array(
		'@type'         => 'Person',
		'@id'           => APANA_SITE . '/about/#' . $key,
		'name'          => $p[0],
		'jobTitle'      => $p[1],
		'worksFor'      => array( '@id' => $org ),
		'url'           => APANA_SITE . '/about/',
		'hasCredential' => array(
			array(
				'@type'              => 'EducationalOccupationalCredential',
				'credentialCategory' => 'license',
				'name'               => 'Florida insurance agent license ' . $p[2],
				'identifier'         => $p[2],
				'recognizedBy'       => array( '@type' => 'GovernmentOrganization', 'name' => 'Florida Department of Financial Services' ),
			),
		),
		'identifier'    => array( '@type' => 'PropertyValue', 'propertyID' => 'NPN', 'value' => $p[3] ),
	);
	if ( $p[4] ) { $node['image'] = $p[4]; }
	return $node;
}

add_filter( 'wpseo_schema_organization', function ( $data ) {
	$dir  = get_stylesheet_directory_uri() . '/assets/';
	$area = array(
		array( '@type' => 'AdministrativeArea', 'name' => 'Palm Beach County, Florida' ),
		array( '@type' => 'AdministrativeArea', 'name' => 'Broward County, Florida' ),
	);
	$cities = array( 'Boca Raton', 'Boynton Beach', 'Delray Beach', 'Wellington', 'Greenacres', 'Lake Worth Beach', 'Palm Springs', 'Lantana' );
	foreach ( apana_seo_towns() as $t ) {
		$area[] = array( '@type' => in_array( $t, $cities, true ) ? 'City' : 'Place', 'name' => $t . ', Florida' );
	}
	$people = array();
	foreach ( array_keys( apana_seo_people() ) as $k ) {
		$people[] = array( '@id' => APANA_SITE . '/about/#' . $k );
	}
	$logo = array(
		'@type'      => 'ImageObject',
		'@id'        => APANA_SITE . '/#/schema/logo/image/',
		'url'        => $dir . 'apana-logo-600.png',
		'contentUrl' => $dir . 'apana-logo-600.png',
		'width'      => 600,
		'height'     => 600,
		'caption'    => 'Apana Insurance',
	);
	$sameas = isset( $data['sameAs'] ) && is_array( $data['sameAs'] ) ? $data['sameAs'] : array();
	$sameas[] = 'https://www.bbb.org/us/fl/boca-raton/profile/medicare-advantage/apana-insurance-inc-0633-92032430';
	return array_merge( $data, array(
		'@type'                     => 'InsuranceAgency',
		'name'                      => 'Apana Insurance',
		'legalName'                 => 'Apana Insurance, Inc.',
		'alternateName'             => 'Apana Insurance, Inc.',
		'url'                       => APANA_SITE . '/',
		'logo'                      => $logo,
		'image'                     => array( $dir . 'apana-og.jpg', $dir . 'apana-logo-600.png' ),
		'telephone'                 => '+1-561-918-2999',
		'email'                     => 'info@apanainsurance.com',
		'address'                   => array(
			'@type'           => 'PostalAddress',
			'streetAddress'   => '20283 State Road 7, Suite 400',
			'addressLocality' => 'Boca Raton',
			'addressRegion'   => 'FL',
			'postalCode'      => '33498',
			'addressCountry'  => 'US',
		),
		'hasMap'                    => 'https://www.google.com/maps/search/?api=1&query=Apana+Insurance+20283+State+Road+7+Suite+400+Boca+Raton+FL+33498',
		'openingHoursSpecification' => array(
			array(
				'@type'     => 'OpeningHoursSpecification',
				'dayOfWeek' => array( 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday' ),
				'opens'     => '09:00',
				'closes'    => '17:00',
			),
		),
		'areaServed'                => $area,
		'knowsAbout'                => array( 'Medicare', 'Medicare Advantage', 'Medicare Supplement Insurance', 'Medicare Part D', 'Medicaid', 'Long-term care insurance', 'Life insurance', 'Annuities' ),
		'founder'                   => array( '@id' => APANA_SITE . '/about/#christopher-apana' ),
		'employee'                  => $people,
		'foundingDate'              => '2023',
		'foundingLocation'          => array( '@type' => 'Place', 'name' => 'Boca Raton, Florida' ),
		'sameAs'                    => array_values( array_unique( $sameas ) ),
		'contactPoint'              => array(
			'@type'             => 'ContactPoint',
			'telephone'         => '+1-561-918-2999',
			'contactType'       => 'customer service',
			'areaServed'        => 'US-FL',
			'availableLanguage' => 'English',
		),
	) );
}, 20 );

/* Person nodes for the agents, added to the graph on every page (the organization points to them). */
add_filter( 'wpseo_schema_graph', function ( $graph ) {
	if ( ! is_array( $graph ) ) { return $graph; }
	foreach ( apana_seo_people() as $k => $p ) {
		$graph[] = apana_seo_person_node( $k, $p );
	}
	foreach ( $graph as &$node ) {
		if ( isset( $node['@type'] ) && 'WebPage' === $node['@type'] && ( is_singular( 'page' ) || is_front_page() ) ) {
			$e = apana_seo_entry();
			if ( $e ) { $node['name'] = $e[0] . ' | Apana Insurance'; }
			if ( 'about' === apana_seo_slug() ) { $node['@type'] = array( 'WebPage', 'AboutPage' ); }
			if ( 'contact' === apana_seo_slug() ) { $node['@type'] = array( 'WebPage', 'ContactPage' ); }
		}
	}
	return $graph;
}, 20 );

/* ---------- Site icon (browser tab, Google results, phone home screen) ---------- */
add_filter( 'get_site_icon_url', function ( $url, $size ) {
	return get_stylesheet_directory_uri() . '/assets/apana-icon-512.png';
}, 20, 2 );

/* ---------- robots.txt: point crawlers at the Yoast sitemap ---------- */
add_filter( 'robots_txt', function ( $out ) {
	if ( false === stripos( $out, 'sitemap:' ) ) {
		$out = rtrim( $out ) . "\n\nSitemap: " . APANA_SITE . "/sitemap_index.xml\n";
	}
	return $out;
}, 99 );
