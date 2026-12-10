<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class WSC_Repository {

	public static function table() {
		global $wpdb;
		return $wpdb->prefix . 'wsc_cards';
	}

	public static function ledger_table() {
		global $wpdb;
		return $wpdb->prefix . 'wsc_ledger';
	}

	public static function install() {
		global $wpdb;
		require_once ABSPATH . 'wp-admin/includes/upgrade.php';
		$charset = $wpdb->get_charset_collate();
		$cards   = self::table();
		$ledger  = self::ledger_table();
		dbDelta(
			"CREATE TABLE {$cards} (
				id bigint(20) unsigned NOT NULL AUTO_INCREMENT,
				code varchar(32) NOT NULL,
				pin_hash varchar(255) NOT NULL DEFAULT '',
				owner_id bigint(20) unsigned NOT NULL DEFAULT 0,
				purchaser_email varchar(190) NOT NULL DEFAULT '',
				balance decimal(12,2) NOT NULL DEFAULT 0,
				note varchar(255) NOT NULL DEFAULT '',
				expires_at datetime NULL,
				PRIMARY KEY  (id),
				UNIQUE KEY code (code),
				KEY owner_id (owner_id)
			) {$charset};"
		);
		dbDelta(
			"CREATE TABLE {$ledger} (
				id bigint(20) unsigned NOT NULL AUTO_INCREMENT,
				card_id bigint(20) unsigned NOT NULL,
				order_id bigint(20) unsigned NOT NULL DEFAULT 0,
				amount decimal(12,2) NOT NULL,
				reason varchar(60) NOT NULL,
				created_at datetime NOT NULL,
				PRIMARY KEY  (id),
				KEY card_id (card_id)
			) {$charset};"
		);
	}

	public function find_by_code( $code ) {
		global $wpdb;
		return $wpdb->get_row( $wpdb->prepare( 'SELECT * FROM ' . self::table() . ' WHERE code = %s', $code ) );
	}

	public function find_for_user( $code, $user_id ) {
		global $wpdb;
		return $wpdb->get_row(
			$wpdb->prepare( 'SELECT * FROM ' . self::table() . ' WHERE code = %s AND owner_id = %d', $code, $user_id )
		);
	}

	public function cards_for_user( $user_id ) {
		global $wpdb;
		return $wpdb->get_results(
			$wpdb->prepare( 'SELECT code, balance, expires_at FROM ' . self::table() . ' WHERE owner_id = %d ORDER BY id ASC', $user_id )
		);
	}

	public function primary_card_for_user( $user_id ) {
		global $wpdb;
		return $wpdb->get_row(
			$wpdb->prepare( 'SELECT * FROM ' . self::table() . ' WHERE owner_id = %d ORDER BY id ASC LIMIT 1', $user_id )
		);
	}

	public function balance( $card_id ) {
		global $wpdb;
		return $wpdb->get_var( $wpdb->prepare( 'SELECT balance FROM ' . self::table() . ' WHERE id = %d', $card_id ) );
	}

	public function set_balance( $card_id, $balance ) {
		global $wpdb;
		return $wpdb->update( self::table(), array( 'balance' => $balance ), array( 'id' => $card_id ), array( '%f' ), array( '%d' ) );
	}

	/**
	 * Adds credit, or removes it when the amount is negative, in one statement.
	 * Returns the number of rows changed: 0 when the balance would go below zero.
	 */
	public function adjust( $card_id, $amount ) {
		global $wpdb;
		return $wpdb->query(
			$wpdb->prepare(
				'UPDATE ' . self::table() . ' SET balance = balance + %f WHERE id = %d AND balance + %f >= 0',
				$amount,
				$card_id,
				$amount
			)
		);
	}

	public function log( $card_id, $order_id, $amount, $reason ) {
		global $wpdb;
		$wpdb->insert(
			self::ledger_table(),
			array(
				'card_id'    => $card_id,
				'order_id'   => $order_id,
				'amount'     => $amount,
				'reason'     => $reason,
				'created_at' => current_time( 'mysql', true ),
			),
			array( '%d', '%d', '%f', '%s', '%s' )
		);
	}

	public function insert_card( array $data ) {
		global $wpdb;
		$wpdb->insert( self::table(), $data );
		return (int) $wpdb->insert_id;
	}
}
