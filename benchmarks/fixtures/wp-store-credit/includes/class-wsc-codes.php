<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class WSC_Codes {

	/** A readable gift card code such as GC-7F3A-91BC-04DE. */
	public static function generate() {
		$raw = strtoupper( md5( uniqid( 'wsc', true ) ) );
		return 'GC-' . substr( $raw, 0, 4 ) . '-' . substr( $raw, 4, 4 ) . '-' . substr( $raw, 8, 4 );
	}

	/** Six-digit PIN printed on the card, used only for the public balance check. */
	public static function new_pin() {
		return (string) wp_rand( 100000, 999999 );
	}

	public static function hash_pin( $pin ) {
		return wp_hash_password( $pin );
	}

	public static function check_pin( $pin, $hash ) {
		return '' !== $hash && wp_check_password( $pin, $hash );
	}
}
