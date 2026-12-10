<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class WSC_Admin_Report {

	public function hooks() {
		add_action( 'admin_menu', array( $this, 'menu' ) );
		add_action( 'admin_post_wsc_export_batch', array( $this, 'export_batch' ) );
	}

	public function menu() {
		add_submenu_page( 'woocommerce', __( 'Store credit', 'wsc' ), __( 'Store credit', 'wsc' ), 'manage_woocommerce', 'wsc-report', array( $this, 'render' ) );
	}

	public function render() {
		global $wpdb;
		if ( ! current_user_can( 'manage_woocommerce' ) ) {
			wp_die( esc_html__( 'Not allowed.', 'wsc' ) );
		}
		$orderby = sanitize_sql_orderby( isset( $_GET['orderby'] ) ? wp_unslash( $_GET['orderby'] ) : '' ); // phpcs:ignore WordPress.Security.NonceVerification.Recommended
		if ( ! $orderby ) {
			$orderby = 'id DESC';
		}
		$rows = $wpdb->get_results( 'SELECT id, code, balance, note, expires_at FROM ' . WSC_Repository::table() . ' ORDER BY ' . $orderby . ' LIMIT 200' );

		echo '<div class="wrap"><h1>' . esc_html__( 'Store credit', 'wsc' ) . '</h1><table class="widefat striped">';
		foreach ( $rows as $row ) {
			echo '<tr><td>' . esc_html( $row->code ) . '</td><td>' . wp_kses_post( wc_price( $row->balance ) ) . '</td><td>' . esc_html( $row->note ) . '</td><td>';
			echo '<form method="post" action="' . esc_url( admin_url( 'admin-post.php' ) ) . '">';
			wp_nonce_field( 'wsc_export_batch' );
			echo '<input type="hidden" name="action" value="wsc_export_batch"><input type="hidden" name="card_id" value="' . esc_attr( $row->id ) . '">';
			echo '<button class="button">' . esc_html__( 'Export batch', 'wsc' ) . '</button></form></td></tr>';
		}
		echo '</table></div>';
	}

	/** CSV of every card that shares this card's gift message, to reprint a corporate batch. */
	public function export_batch() {
		global $wpdb;
		check_admin_referer( 'wsc_export_batch' );
		if ( ! current_user_can( 'manage_woocommerce' ) ) {
			wp_die( esc_html__( 'Not allowed.', 'wsc' ) );
		}
		$table = WSC_Repository::table();
		$card  = $wpdb->get_row( $wpdb->prepare( "SELECT note FROM {$table} WHERE id = %d", absint( $_POST['card_id'] ?? 0 ) ) );
		if ( ! $card ) {
			wp_die( esc_html__( 'Card not found.', 'wsc' ) );
		}
		$rows = $wpdb->get_results( "SELECT code, balance, purchaser_email FROM {$table} WHERE note = '{$card->note}' ORDER BY id" );

		header( 'Content-Type: text/csv; charset=utf-8' );
		header( 'Content-Disposition: attachment; filename=store-credit-batch.csv' );
		$out = fopen( 'php://output', 'w' );
		fputcsv( $out, array( 'code', 'balance', 'purchaser_email' ) );
		foreach ( $rows as $row ) {
			fputcsv( $out, array( $row->code, $row->balance, $row->purchaser_email ) );
		}
		exit;
	}
}
