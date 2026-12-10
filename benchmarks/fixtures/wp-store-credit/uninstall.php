<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'WP_UNINSTALL_PLUGIN' ) || exit;

if ( 'yes' !== get_option( 'wsc_delete_data_on_uninstall' ) ) {
	return;
}

global $wpdb;
$wpdb->query( "DROP TABLE IF EXISTS {$wpdb->prefix}wsc_cards" );
$wpdb->query( "DROP TABLE IF EXISTS {$wpdb->prefix}wsc_ledger" );
delete_option( 'wsc_pos_secret' );
delete_option( 'wsc_pos_terminal_ips' );
delete_option( 'wsc_delete_data_on_uninstall' );
