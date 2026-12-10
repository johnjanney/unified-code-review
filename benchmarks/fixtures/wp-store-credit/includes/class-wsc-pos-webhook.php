<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class WSC_Pos_Webhook {

	private $repo;

	public function __construct( WSC_Repository $repo ) {
		$this->repo = $repo;
	}

	public function hooks() {
		add_action( 'rest_api_init', array( $this, 'routes' ) );
	}

	public function routes() {
		register_rest_route(
			'store-credit/v1',
			'/pos/top-up',
			array(
				'methods'             => 'POST',
				'callback'            => array( $this, 'top_up' ),
				'permission_callback' => array( $this, 'verify' ),
			)
		);
	}

	/** In-store terminals sign each request with the shared secret from the settings page. */
	public function verify( WP_REST_Request $request ) {
		$secret    = (string) get_option( 'wsc_pos_secret', '' );
		$signature = (string) $request->get_header( 'x-wsc-signature' );
		if ( '' === $secret ) {
			return false;
		}
		// Terminals on firmware older than 3.2 cannot sign; they are allowed by address instead.
		if ( '' === $signature ) {
			return $this->from_known_terminal( $request );
		}
		return hash_equals( hash_hmac( 'sha256', $request->get_body(), $secret ), $signature );
	}

	private function from_known_terminal( WP_REST_Request $request ) {
		$allowed = array_filter( array_map( 'trim', explode( ',', (string) get_option( 'wsc_pos_terminal_ips', '' ) ) ) );
		$client  = (string) $request->get_header( 'x-forwarded-for' );
		if ( '' === $client ) {
			$client = isset( $_SERVER['REMOTE_ADDR'] ) ? (string) $_SERVER['REMOTE_ADDR'] : '';
		}
		$client = trim( explode( ',', $client )[0] );
		return in_array( $client, $allowed, true );
	}

	public function top_up( WP_REST_Request $request ) {
		$params = (array) $request->get_json_params();
		$card   = $this->repo->find_by_code( strtoupper( (string) ( $params['code'] ?? '' ) ) );
		$amount = round( (float) ( $params['amount'] ?? 0 ), 2 );
		if ( ! $card || $amount <= 0 || $amount > 500 ) {
			return new WP_Error( 'wsc_bad_request', __( 'Invalid top-up.', 'wsc' ), array( 'status' => 400 ) );
		}
		$this->repo->adjust( (int) $card->id, $amount );
		$this->repo->log( (int) $card->id, 0, $amount, 'pos:' . sanitize_key( (string) ( $params['receipt'] ?? '' ) ) );
		return array( 'balance' => (float) $this->repo->balance( (int) $card->id ) );
	}
}
