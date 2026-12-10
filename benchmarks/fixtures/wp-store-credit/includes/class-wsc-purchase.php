<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class WSC_Purchase {

	private $repo;

	public function __construct( WSC_Repository $repo ) {
		$this->repo = $repo;
	}

	public function hooks() {
		add_action( 'woocommerce_after_order_notes', array( $this, 'field' ) );
		add_action( 'woocommerce_checkout_create_order', array( $this, 'save_field' ), 10, 2 );
		add_action( 'woocommerce_order_status_completed', array( $this, 'issue_cards' ) );
	}

	public function field( $checkout ) {
		woocommerce_form_field(
			'wsc_gift_message',
			array(
				'type'              => 'text',
				'label'             => __( 'Gift card message', 'wsc' ),
				'custom_attributes' => array( 'maxlength' => 200 ),
			),
			$checkout->get_value( 'wsc_gift_message' )
		);
	}

	public function save_field( $order, $data ) {
		// phpcs:ignore WordPress.Security.NonceVerification.Missing -- WooCommerce verified the checkout nonce.
		if ( ! empty( $_POST['wsc_gift_message'] ) ) {
			$message = substr( sanitize_text_field( wp_unslash( $_POST['wsc_gift_message'] ) ), 0, 200 ); // phpcs:ignore WordPress.Security.NonceVerification.Missing
			$order->update_meta_data( '_wsc_gift_message', $message );
		}
	}

	/** Issues one gift card per purchased gift card item once the order is completed. */
	public function issue_cards( $order_id ) {
		$order = wc_get_order( $order_id );
		if ( ! $order || 'yes' === $order->get_meta( '_wsc_cards_issued' ) ) {
			return;
		}
		$order->update_meta_data( '_wsc_cards_issued', 'yes' );
		$order->save();

		foreach ( $order->get_items() as $item ) {
			$product = $item->get_product();
			if ( ! $product || 'yes' !== $product->get_meta( '_wsc_is_gift_card' ) ) {
				continue;
			}
			$quantity = max( 1, (int) $item->get_quantity() );
			$value    = round( (float) $item->get_total() / $quantity, 2 );
			for ( $i = 0; $i < $quantity; $i++ ) {
				$code = WSC_Codes::generate();
				$pin  = WSC_Codes::new_pin();
				$this->repo->insert_card(
					array(
						'code'            => $code,
						'pin_hash'        => WSC_Codes::hash_pin( $pin ),
						'owner_id'        => 0,
						'purchaser_email' => $order->get_billing_email(),
						'balance'         => $value,
						'note'            => (string) $order->get_meta( '_wsc_gift_message' ),
						'expires_at'      => gmdate( 'Y-m-d H:i:s', time() + YEAR_IN_SECONDS ),
					)
				);
				WSC_Emails::send_card( $order, $code, $pin, $value );
			}
		}
	}
}
