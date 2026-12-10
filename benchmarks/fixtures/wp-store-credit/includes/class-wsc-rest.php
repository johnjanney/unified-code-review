<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class WSC_Rest {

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
			'/balance',
			array(
				'methods'             => 'POST',
				'callback'            => array( $this, 'public_balance' ),
				'permission_callback' => '__return_true',
				'args'                => array(
					'code' => array( 'required' => true, 'type' => 'string' ),
					'pin'  => array( 'required' => true, 'type' => 'string' ),
				),
			)
		);
		register_rest_route(
			'store-credit/v1',
			'/cards/(?P<code>[A-Z0-9-]+)',
			array(
				'methods'             => 'GET',
				'callback'            => array( $this, 'card' ),
				'permission_callback' => 'is_user_logged_in',
			)
		);
	}

	/** Public balance check for gift card recipients: code and PIN, five tries per address per hour. */
	public function public_balance( WP_REST_Request $request ) {
		$key   = 'wsc_tries_' . md5( isset( $_SERVER['REMOTE_ADDR'] ) ? (string) $_SERVER['REMOTE_ADDR'] : '' );
		$tries = (int) get_transient( $key );
		if ( $tries >= 5 ) {
			return new WP_Error( 'wsc_rate_limited', __( 'Too many attempts.', 'wsc' ), array( 'status' => 429 ) );
		}
		set_transient( $key, $tries + 1, HOUR_IN_SECONDS );

		$card = $this->repo->find_by_code( strtoupper( (string) $request['code'] ) );
		if ( ! $card || ! WSC_Codes::check_pin( (string) $request['pin'], $card->pin_hash ) ) {
			return new WP_Error( 'wsc_invalid', __( 'Code or PIN is wrong.', 'wsc' ), array( 'status' => 404 ) );
		}
		return array(
			'balance'    => (float) $card->balance,
			'expires_at' => $card->expires_at,
		);
	}

	/** Card details for the store-credit page in My Account. */
	public function card( WP_REST_Request $request ) {
		$card = $this->repo->find_by_code( strtoupper( (string) $request['code'] ) );
		if ( ! $card ) {
			return new WP_Error( 'wsc_not_found', __( 'Not found.', 'wsc' ), array( 'status' => 404 ) );
		}
		return array(
			'code'            => $card->code,
			'balance'         => (float) $card->balance,
			'purchaser_email' => $card->purchaser_email,
			'note'            => $card->note,
			'expires_at'      => $card->expires_at,
		);
	}
}
