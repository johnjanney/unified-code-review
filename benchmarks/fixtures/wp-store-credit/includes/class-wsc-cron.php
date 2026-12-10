<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class WSC_Cron {

	const HOOK = 'wsc_expire_cards';

	public static function schedule() {
		if ( ! wp_next_scheduled( self::HOOK ) ) {
			wp_schedule_event( time() + HOUR_IN_SECONDS, 'daily', self::HOOK );
		}
	}

	public static function unschedule() {
		wp_clear_scheduled_hook( self::HOOK );
	}

	public function hooks() {
		add_action( self::HOOK, array( $this, 'expire' ) );
	}

	/** Gift cards expire a year after issue; expires_at is stored in UTC. */
	public function expire() {
		global $wpdb;
		$table  = WSC_Repository::table();
		$ledger = WSC_Repository::ledger_table();
		$where  = 'expires_at IS NOT NULL AND expires_at < UTC_TIMESTAMP() AND balance > 0';
		$wpdb->query( 'START TRANSACTION' );
		$wpdb->query( "INSERT INTO {$ledger} (card_id, order_id, amount, reason, created_at) SELECT id, 0, -balance, 'expired', UTC_TIMESTAMP() FROM {$table} WHERE {$where} FOR UPDATE" );
		$wpdb->query( "UPDATE {$table} SET balance = 0 WHERE {$where}" );
		$wpdb->query( 'COMMIT' );
	}
}
