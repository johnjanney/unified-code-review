<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class WSC_Refunds {

	private $repo;

	public function __construct( WSC_Repository $repo ) {
		$this->repo = $repo;
	}

	public function hooks() {
		add_action( 'woocommerce_create_refund', array( $this, 'mark_method' ), 10, 2 );
		add_action( 'woocommerce_order_refunded', array( $this, 'credit_refund' ), 10, 2 );
		add_action( 'woocommerce_order_status_refunded', array( $this, 'credit_full_refund' ) );
	}

	/** The refund screen has a "Refund to store credit" checkbox. */
	public function mark_method( $refund, $args ) {
		// phpcs:ignore WordPress.Security.NonceVerification.Missing -- WooCommerce checked the refund nonce and edit_shop_orders before this action runs.
		if ( empty( $_POST['wsc_to_credit'] ) ) {
			return;
		}
		$refund->update_meta_data( '_wsc_refund_method', 'store_credit' );
		$order = wc_get_order( $refund->get_parent_id() );
		if ( $order ) {
			$order->update_meta_data( '_wsc_refund_method', 'store_credit' );
			$order->save();
		}
	}

	/** Each refund marked for store credit goes to the customer's credit account. */
	public function credit_refund( $order_id, $refund_id ) {
		$refund = wc_get_order( $refund_id );
		if ( ! $refund || 'store_credit' !== $refund->get_meta( '_wsc_refund_method' ) ) {
			return;
		}
		$this->credit( $order_id, (float) $refund->get_amount(), 'refund' );
	}

	/** Orders refunded in full from the order screen. */
	public function credit_full_refund( $order_id ) {
		$order = wc_get_order( $order_id );
		if ( ! $order || 'store_credit' !== $order->get_meta( '_wsc_refund_method' ) ) {
			return;
		}
		$this->credit( $order_id, (float) $order->get_total(), 'refund_full' );
	}

	private function credit( $order_id, $amount, $reason ) {
		$order = wc_get_order( $order_id );
		$card  = $order ? $this->repo->primary_card_for_user( $order->get_customer_id() ) : null;
		if ( ! $card || $amount <= 0 ) {
			return;
		}
		$this->repo->adjust( (int) $card->id, $amount );
		$this->repo->log( (int) $card->id, $order_id, $amount, $reason );
	}
}
