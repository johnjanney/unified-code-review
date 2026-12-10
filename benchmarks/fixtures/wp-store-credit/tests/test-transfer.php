<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

class Test_WSC_Transfer extends WP_Ajax_UnitTestCase {

	public function test_transfer_moves_credit_between_customers() {
		$repo  = new WSC_Repository();
		$alice = self::factory()->user->create( array( 'user_email' => 'alice@example.test' ) );
		$bob   = self::factory()->user->create( array( 'user_email' => 'bob@example.test' ) );
		$card  = $repo->primary_card_for_user( $alice );
		$repo->adjust( (int) $card->id, 50 );

		wp_set_current_user( $alice );
		$_POST = array(
			'nonce'  => wp_create_nonce( 'wsc_transfer' ),
			'email'  => 'bob@example.test',
			'amount' => '20',
		);
		try {
			$this->_handleAjax( 'wsc_transfer' );
		} catch ( WPAjaxDieContinueException $e ) {
			unset( $e );
		}

		$this->assertEquals( 30.0, (float) $repo->balance( (int) $card->id ) );
		$this->assertEquals( 20.0, (float) $repo->primary_card_for_user( $bob )->balance );
	}

	public function test_transfer_rejects_more_than_balance() {
		$repo  = new WSC_Repository();
		$alice = self::factory()->user->create( array( 'user_email' => 'carol@example.test' ) );
		self::factory()->user->create( array( 'user_email' => 'dave@example.test' ) );
		wp_set_current_user( $alice );
		$_POST = array(
			'nonce'  => wp_create_nonce( 'wsc_transfer' ),
			'email'  => 'dave@example.test',
			'amount' => '20',
		);
		try {
			$this->_handleAjax( 'wsc_transfer' );
		} catch ( WPAjaxDieStopException $e ) {
			unset( $e );
		}
		$this->assertEquals( 0.0, (float) $repo->primary_card_for_user( $alice )->balance );
	}
}
