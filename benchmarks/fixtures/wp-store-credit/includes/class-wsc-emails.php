<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class WSC_Emails {

	public static function send_card( WC_Order $order, $code, $pin, $amount ) {
		$to      = $order->get_billing_email();
		$subject = sprintf( __( 'Your %s gift card', 'wsc' ), wp_specialchars_decode( get_bloginfo( 'name' ), ENT_QUOTES ) );
		$body    = sprintf(
			"%s\n\n%s: %s\n%s: %s\n%s: %s\n",
			__( 'Thank you for your purchase.', 'wsc' ),
			__( 'Code', 'wsc' ),
			$code,
			__( 'PIN', 'wsc' ),
			$pin,
			__( 'Value', 'wsc' ),
			wp_strip_all_tags( wc_price( $amount ) )
		);
		$sent = wp_mail( $to, $subject, $body );

		wc_get_logger()->info(
			sprintf( 'Gift card email for order %d: %s', $order->get_id(), $sent ? 'sent' : 'failed' ),
			array( 'source' => 'store-credit' )
		);
		return $sent;
	}
}
