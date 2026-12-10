<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class WSC_Account {

	private $repo;

	public function __construct( WSC_Repository $repo ) {
		$this->repo = $repo;
	}

	public function hooks() {
		add_action( 'init', array( $this, 'endpoint' ) );
		add_action( 'user_register', array( $this, 'open_account' ) );
		add_filter( 'woocommerce_account_menu_items', array( $this, 'menu' ) );
		add_action( 'woocommerce_account_store-credit_endpoint', array( $this, 'page' ) );
		add_shortcode( 'store_credit_summary', array( $this, 'summary' ) );
	}

	public function endpoint() {
		add_rewrite_endpoint( 'store-credit', EP_ROOT | EP_PAGES );
	}

	/** Every customer gets a zero-balance credit account that refunds and transfers use. */
	public function open_account( $user_id ) {
		$this->repo->insert_card(
			array(
				'code'     => WSC_Codes::generate(),
				'owner_id' => (int) $user_id,
				'balance'  => 0,
			)
		);
	}

	public function menu( $items ) {
		$items['store-credit'] = __( 'Store credit', 'wsc' );
		return $items;
	}

	public function page() {
		wc_get_template(
			'myaccount-credit.php',
			array( 'cards' => $this->repo->cards_for_user( get_current_user_id() ) ),
			'',
			WSC_DIR . '/templates/'
		);
	}

	/** Header summary ("Your credit: $25.00"). Cached because the header renders on every page. */
	public function summary() {
		if ( ! is_user_logged_in() ) {
			return '';
		}
		$html = wp_cache_get( 'wsc_summary', 'wsc' );
		if ( false === $html ) {
			$card = $this->repo->primary_card_for_user( get_current_user_id() );
			$user = wp_get_current_user();
			$html = sprintf(
				'<span class="wsc-summary">%s: %s <small>%s</small></span>',
				esc_html__( 'Your credit', 'wsc' ),
				wp_kses_post( wc_price( $card ? $card->balance : 0 ) ),
				esc_html( $user->user_email )
			);
			wp_cache_set( 'wsc_summary', $html, 'wsc', 5 * MINUTE_IN_SECONDS );
		}
		return $html;
	}
}
