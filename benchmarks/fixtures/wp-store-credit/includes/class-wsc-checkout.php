<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class WSC_Checkout {

	const FEE_NAME = 'Store credit';

	private $repo;

	public function __construct( WSC_Repository $repo ) {
		$this->repo = $repo;
	}

	public function hooks() {
		add_action( 'wp_enqueue_scripts', array( $this, 'assets' ) );
		add_action( 'wp_ajax_wsc_apply_code', array( $this, 'apply_code' ) );
		add_action( 'wp_ajax_nopriv_wsc_apply_code', array( $this, 'apply_code' ) );
		add_action( 'woocommerce_cart_calculate_fees', array( $this, 'add_fee' ) );
		add_action( 'woocommerce_checkout_create_order', array( $this, 'remember_card' ), 10, 2 );
		add_action( 'woocommerce_payment_complete', array( $this, 'redeem' ) );
	}

	public function assets() {
		if ( ! is_checkout() ) {
			return;
		}
		wp_enqueue_script( 'wsc-checkout', plugins_url( 'assets/js/wsc-checkout.js', WSC_FILE ), array(), WSC_VERSION, true );
		wp_localize_script(
			'wsc-checkout',
			'wscCheckout',
			array(
				'ajaxUrl' => admin_url( 'admin-ajax.php' ),
				'nonce'   => wp_create_nonce( 'wsc_apply_code' ),
			)
		);
	}

	/** Checkout form: the shopper enters a gift card code. */
	public function apply_code() {
		check_ajax_referer( 'wsc_apply_code', 'nonce' );
		$code = isset( $_POST['code'] ) ? strtoupper( sanitize_text_field( wp_unslash( $_POST['code'] ) ) ) : '';
		$card = $this->repo->find_by_code( $code );
		if ( ! $card || (float) $card->balance <= 0 ) {
			wp_send_json_error( array( 'message' => __( 'That code is not valid.', 'wsc' ) ), 404 );
		}
		WC()->session->set( 'wsc_card_id', (int) $card->id );
		wp_send_json_success( array( 'balance' => wc_price( $card->balance ) ) );
	}

	public function add_fee( $cart ) {
		$card_id = WC()->session ? (int) WC()->session->get( 'wsc_card_id' ) : 0;
		if ( ! $card_id ) {
			return;
		}
		$balance = (float) $this->repo->balance( $card_id );
		$amount  = min( $balance, (float) $cart->get_subtotal() );
		if ( $amount > 0 ) {
			$cart->add_fee( self::FEE_NAME, -$amount, false );
		}
	}

	public function remember_card( $order, $data ) {
		$card_id = WC()->session ? (int) WC()->session->get( 'wsc_card_id' ) : 0;
		if ( $card_id ) {
			$order->update_meta_data( '_wsc_card_id', $card_id );
		}
	}

	/** Deducts the credit the order used once payment is complete. */
	public function redeem( $order_id ) {
		$order   = wc_get_order( $order_id );
		$card_id = $order ? (int) $order->get_meta( '_wsc_card_id' ) : 0;
		if ( ! $card_id || $order->get_meta( '_wsc_redeemed' ) ) {
			return;
		}
		$used = 0.0;
		foreach ( $order->get_fees() as $fee ) {
			if ( self::FEE_NAME === $fee->get_name() ) {
				$used += abs( (float) $fee->get_total() );
			}
		}
		$balance = (float) $this->repo->balance( $card_id );
		if ( $used > $balance ) {
			$order->update_status( 'on-hold', __( 'Store credit balance changed during checkout.', 'wsc' ) );
			return;
		}
		$this->repo->set_balance( $card_id, $balance - $used );
		$this->repo->log( $card_id, $order_id, -$used, 'redeem' );
		$order->update_meta_data( '_wsc_redeemed', 'yes' );
		$order->save();
		if ( WC()->session ) {
			WC()->session->set( 'wsc_card_id', 0 );
		}
	}
}
