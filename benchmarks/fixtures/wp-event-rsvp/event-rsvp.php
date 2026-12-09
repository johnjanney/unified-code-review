<?php
/**
 * Plugin Name: Event RSVP
 * Description: RSVP forms and guest lists for events.
 * Version: 0.3.0
 *
 * INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
 */

defined( 'ABSPATH' ) || exit;

define( 'EVENT_RSVP_TABLE', 'event_rsvp_guests' );

require_once __DIR__ . '/includes/class-rsvp-admin.php';
require_once __DIR__ . '/includes/class-rsvp-ajax.php';
require_once __DIR__ . '/includes/class-rsvp-rest.php';
require_once __DIR__ . '/includes/class-rsvp-shortcode.php';

register_activation_hook( __FILE__, 'event_rsvp_install' );

function event_rsvp_install() {
	global $wpdb;
	$table   = $wpdb->prefix . EVENT_RSVP_TABLE;
	$charset = $wpdb->get_charset_collate();
	require_once ABSPATH . 'wp-admin/includes/upgrade.php';
	dbDelta(
		"CREATE TABLE {$table} (
			id bigint(20) unsigned NOT NULL AUTO_INCREMENT,
			event_id bigint(20) unsigned NOT NULL,
			user_id bigint(20) unsigned NOT NULL DEFAULT 0,
			name varchar(190) NOT NULL,
			email varchar(190) NOT NULL,
			note text NOT NULL,
			status varchar(20) NOT NULL DEFAULT 'going',
			PRIMARY KEY  (id),
			KEY event_id (event_id)
		) {$charset};"
	);
}

new Event_RSVP_Admin();
new Event_RSVP_Ajax();
new Event_RSVP_Rest();
new Event_RSVP_Shortcode();
