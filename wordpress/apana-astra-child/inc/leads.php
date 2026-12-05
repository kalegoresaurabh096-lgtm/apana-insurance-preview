<?php
/**
 * Website leads: every form submission is
 *  1. saved in WordPress (Leads menu, private, never public),
 *  2. emailed to the office,
 *  3. sent to Salesforce Web-to-Lead when an Org ID is set (Settings > Apana leads).
 *     Salesforce puts it in the work queue through a lead assignment rule.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }

add_action( 'init', function () {
	register_post_type( 'apana_lead', array(
		'labels'          => array( 'name' => 'Leads', 'singular_name' => 'Lead', 'menu_name' => 'Leads' ),
		'public'          => false,
		'show_ui'         => true,
		'show_in_menu'    => true,
		'menu_icon'       => 'dashicons-id',
		'menu_position'   => 25,
		'supports'        => array( 'title' ),
		'capability_type' => 'post',
		'capabilities'    => array( 'create_posts' => 'do_not_allow' ),
		'map_meta_cap'    => true,
	) );
} );

/** Form key => human name, Salesforce lead source detail. */
function apana_form_names() {
	return array(
		'hero'     => 'Home: free plan review',
		't65'      => 'Turning 65: free plan review',
		'veteran'  => 'Veterans: free plan review',
		'contact'  => 'Contact: call back',
		'stub'     => 'Guide: free plan review',
		'remind'   => 'Turning 65: send me my dates',
		'seminar'  => 'Seminars: save my seat',
		'host'     => 'Seminars: request a seminar (organization)',
		'ask'      => 'FAQ: question',
		'other'    => 'Other insurance: call back',
		'annuity'  => 'Retirement income: call back',
		'booking'  => 'Booking: picked a time',
	);
}

function apana_lead_settings() {
	return wp_parse_args( get_option( 'apana_leads', array() ), array(
		'email'    => '',
		'sf_oid'   => '00D5e0000011AY0',
		'sf_debug' => '',
	) );
}

add_action( 'wp_enqueue_scripts', function () {
	if ( wp_script_is( 'apana', 'enqueued' ) ) {
		wp_add_inline_script( 'apana', 'window.APANA_FORMS=' . wp_json_encode( array( 'url' => admin_url( 'admin-ajax.php' ) ) ) . ';', 'before' );
	}
}, 30 );

add_action( 'wp_ajax_apana_lead', 'apana_handle_lead' );
add_action( 'wp_ajax_nopriv_apana_lead', 'apana_handle_lead' );

function apana_handle_lead() {
	// Honeypot: bots fill the hidden "website" field. Pretend success.
	if ( ! empty( $_POST['website'] ) ) { wp_send_json_success(); }

	$forms = apana_form_names();
	$form  = isset( $_POST['form'] ) ? sanitize_key( wp_unslash( $_POST['form'] ) ) : '';
	if ( ! isset( $forms[ $form ] ) ) { wp_send_json_error( 'form', 400 ); }

	// Light flood limit: 8 submissions per IP per 10 minutes.
	$ip  = isset( $_SERVER['REMOTE_ADDR'] ) ? sanitize_text_field( wp_unslash( $_SERVER['REMOTE_ADDR'] ) ) : '';
	$key = 'apana_rl_' . md5( $ip );
	$n   = (int) get_transient( $key );
	if ( $n >= 8 ) { wp_send_json_error( 'slow down', 429 ); }
	set_transient( $key, $n + 1, 10 * MINUTE_IN_SECONDS );

	$skip = array( 'action', 'form', 'website' );
	$data = array();
	foreach ( $_POST as $k => $v ) { // phpcs:ignore WordPress.Security.NonceVerification
		$k = sanitize_key( $k );
		if ( in_array( $k, $skip, true ) || is_array( $v ) ) { continue; }
		$data[ $k ] = sanitize_textarea_field( wp_unslash( $v ) );
	}
	$name  = isset( $data['name'] ) ? $data['name'] : '';
	if ( '' === $name && 'booking' !== $form ) { wp_send_json_error( 'name', 400 ); }

	$data['submitted_at'] = current_time( 'mysql' ) . ' ' . wp_timezone_string();
	$data['ip']           = $ip;

	$id = wp_insert_post( array(
		'post_type'   => 'apana_lead',
		'post_status' => 'private',
		'post_title'  => $forms[ $form ] . ' - ' . ( $name ? $name : 'no name' ),
	) );
	if ( ! $id || is_wp_error( $id ) ) { wp_send_json_error( 'save', 500 ); }
	update_post_meta( $id, '_apana_form', $form );
	update_post_meta( $id, '_apana_data', $data );

	$s = apana_lead_settings();

	// Email the office.
	$lines = array();
	foreach ( $data as $k => $v ) { if ( '' !== $v ) { $lines[] = $k . ': ' . $v; } }
	$body = $forms[ $form ] . "\n\n" . implode( "\n", $lines ) . "\n\nSaved in WordPress: " . admin_url( 'post.php?post=' . $id . '&action=edit' );
	if ( $s['email'] ) {
		wp_mail( $s['email'], 'New website lead: ' . $forms[ $form ] . ( $name ? ' - ' . $name : '' ), $body );
	}

	// Salesforce Web-to-Lead (skip the booking follow-up and empty Org ID).
	if ( $s['sf_oid'] && 'booking' !== $form ) {
		$res = apana_send_to_salesforce( $s, $form, $forms[ $form ], $data );
		update_post_meta( $id, '_apana_sf', $res );
	}

	wp_send_json_success( array( 'id' => $id ) );
}

function apana_send_to_salesforce( $s, $form, $label, $data ) {
	$parts = preg_split( '/\s+/', trim( isset( $data['name'] ) ? $data['name'] : '' ) );
	$last  = count( $parts ) > 1 ? array_pop( $parts ) : ( $parts ? $parts[0] : 'Unknown' );
	$first = count( $parts ) >= 1 && $parts[0] !== $last ? implode( ' ', $parts ) : '';
	$desc  = array();
	foreach ( $data as $k => $v ) { if ( '' !== $v && 'ip' !== $k ) { $desc[] = $k . ': ' . $v; } }
	$body = array(
		'oid'         => $s['sf_oid'],
		'retURL'      => home_url( '/' ),
		'first_name'  => $first,
		'last_name'   => $last ? $last : 'Unknown',
		'email'       => isset( $data['email'] ) ? $data['email'] : '',
		'phone'       => isset( $data['phone'] ) ? $data['phone'] : '',
		'zip'         => isset( $data['zip'] ) ? $data['zip'] : '',
		'company'     => isset( $data['org'] ) ? $data['org'] : '',
		'lead_source' => 'Website',
		'description' => $label . "\n" . implode( "\n", $desc ),
	);
	if ( $s['sf_debug'] ) { $body['debug'] = 1; $body['debugEmail'] = $s['sf_debug']; }
	$r = wp_remote_post( 'https://webto.salesforce.com/servlet/servlet.WebToLead?encoding=UTF-8', array( 'body' => $body, 'timeout' => 15 ) );
	return is_wp_error( $r ) ? 'error: ' . $r->get_error_message() : 'http ' . wp_remote_retrieve_response_code( $r );
}

/* ---- Admin: lead details box and settings ---- */
add_action( 'add_meta_boxes_apana_lead', function () {
	add_meta_box( 'apana_lead_data', 'What they sent', function ( $post ) {
		$d  = (array) get_post_meta( $post->ID, '_apana_data', true );
		$sf = get_post_meta( $post->ID, '_apana_sf', true );
		echo '<table class="widefat striped"><tbody>';
		foreach ( $d as $k => $v ) {
			echo '<tr><th style="width:200px">' . esc_html( $k ) . '</th><td>' . nl2br( esc_html( $v ) ) . '</td></tr>';
		}
		echo '<tr><th>Salesforce</th><td>' . esc_html( $sf ? $sf : 'not sent (no Org ID set)' ) . '</td></tr>';
		echo '</tbody></table>';
	}, 'apana_lead', 'normal', 'high' );
} );

add_action( 'admin_menu', function () {
	add_options_page( 'Apana leads', 'Apana leads', 'manage_options', 'apana-leads', function () {
		if ( isset( $_POST['apana_leads_save'] ) && check_admin_referer( 'apana_leads' ) ) {
			update_option( 'apana_leads', array(
				'email'    => sanitize_text_field( wp_unslash( $_POST['email'] ?? '' ) ),
				'sf_oid'   => sanitize_text_field( wp_unslash( $_POST['sf_oid'] ?? '' ) ),
				'sf_debug' => sanitize_email( wp_unslash( $_POST['sf_debug'] ?? '' ) ),
			) );
			echo '<div class="updated"><p>Saved.</p></div>';
		}
		$s = apana_lead_settings();
		?>
		<div class="wrap"><h1>Apana leads</h1>
		<p>Every website form is saved under <a href="<?php echo esc_url( admin_url( 'edit.php?post_type=apana_lead' ) ); ?>">Leads</a>, emailed to the address below if one is set, and sent to Salesforce as a Lead when an Org ID is set.</p>
		<form method="post"><?php wp_nonce_field( 'apana_leads' ); ?>
		<table class="form-table">
		<tr><th><label for="email">Email new leads to</label></th><td><input class="regular-text" id="email" name="email" value="<?php echo esc_attr( $s['email'] ); ?>"><p class="description">Separate several addresses with commas.</p></td></tr>
		<tr><th><label for="sf_oid">Salesforce Org ID</label></th><td><input class="regular-text" id="sf_oid" name="sf_oid" value="<?php echo esc_attr( $s['sf_oid'] ); ?>"><p class="description">Salesforce Setup &gt; Company Information &gt; Salesforce.com Organization ID (starts with 00D). Web-to-Lead must be on.</p></td></tr>
		<tr><th><label for="sf_debug">Salesforce debug email</label></th><td><input class="regular-text" id="sf_debug" name="sf_debug" value="<?php echo esc_attr( $s['sf_debug'] ); ?>"><p class="description">Optional, for testing only. Leave empty in production.</p></td></tr>
		</table>
		<p><button class="button button-primary" name="apana_leads_save" value="1">Save</button></p>
		</form></div>
		<?php
	} );
} );
