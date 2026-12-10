<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class WSC_Plugin {

	public static function activate() {
		WSC_Repository::install();
		WSC_Cron::schedule();
	}

	public static function boot() {
		if ( ! class_exists( 'WooCommerce' ) ) {
			return;
		}
		$repo = new WSC_Repository();
		( new WSC_Checkout( $repo ) )->hooks();
		( new WSC_Refunds( $repo ) )->hooks();
		( new WSC_Transfer( $repo ) )->hooks();
		( new WSC_Rest( $repo ) )->hooks();
		( new WSC_Pos_Webhook( $repo ) )->hooks();
		( new WSC_Account( $repo ) )->hooks();
		( new WSC_Purchase( $repo ) )->hooks();
		( new WSC_Admin_Report() )->hooks();
		( new WSC_Cron() )->hooks();
	}
}
