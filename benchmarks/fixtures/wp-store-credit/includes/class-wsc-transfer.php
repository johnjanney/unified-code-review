<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class WSC_Transfer {

	private $repo;

	public function __construct( WSC_Repository $repo ) {
		$this->repo = $repo;
	}

	public function hooks() {
		add_action( 'wp_ajax_wsc_transfer', array( $this, 'transfer' ) );
	}

	/** A signed-in customer sends part of their credit to another customer by email address. */
	public function transfer() {
		check_ajax_referer( 'wsc_transfer', 'nonce' );
		$user_id = get_current_user_id();
		$from    = $this->repo->primary_card_for_user( $user_id );
		$to_user = get_user_by( 'email', sanitize_email( wp_unslash( $_POST['email'] ?? '' ) ) );
		$amount  = round( (float) ( $_POST['amount'] ?? 0 ), 2 );

		if ( ! $from || ! $to_user || (int) $to_user->ID === $user_id ) {
			wp_send_json_error( array( 'message' => __( 'Transfer not possible.', 'wsc' ) ), 400 );
		}
		if ( $amount > (float) $from->balance ) {
			wp_send_json_error( array( 'message' => __( 'Not enough credit.', 'wsc' ) ), 400 );
		}
		$to = $this->repo->primary_card_for_user( $to_user->ID );
		if ( ! $to ) {
			wp_send_json_error( array( 'message' => __( 'The recipient has no store credit account.', 'wsc' ) ), 400 );
		}

		$this->repo->adjust( (int) $from->id, -$amount );
		$this->repo->adjust( (int) $to->id, $amount );
		$this->repo->log( (int) $from->id, 0, -$amount, 'transfer_out' );
		$this->repo->log( (int) $to->id, 0, $amount, 'transfer_in' );
		wp_send_json_success( array( 'sent' => $amount ) );
	}
}
