<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class Event_RSVP_Rest {

	public function __construct() {
		add_action( 'rest_api_init', array( $this, 'routes' ) );
	}

	public function routes() {
		register_rest_route(
			'event-rsvp/v1',
			'/events/(?P<id>\d+)/count',
			array(
				'methods'             => 'GET',
				'callback'            => array( $this, 'count' ),
				'permission_callback' => '__return_true',
			)
		);
		register_rest_route(
			'event-rsvp/v1',
			'/events/(?P<id>\d+)/guests',
			array(
				'methods'             => 'GET',
				'callback'            => array( $this, 'guests' ),
				'permission_callback' => '__return_true',
			)
		);
	}

	/** Public: number of guests going, shown on the event page. */
	public function count( WP_REST_Request $request ) {
		global $wpdb;
		$table = $wpdb->prefix . EVENT_RSVP_TABLE;
		$count = (int) $wpdb->get_var(
			$wpdb->prepare( "SELECT COUNT(*) FROM {$table} WHERE event_id = %d AND status = %s", absint( $request['id'] ), 'going' )
		);
		return rest_ensure_response( array( 'going' => $count ) );
	}

	/** Guest list export for organisers. */
	public function guests( WP_REST_Request $request ) {
		global $wpdb;
		$table = $wpdb->prefix . EVENT_RSVP_TABLE;
		$rows  = $wpdb->get_results(
			$wpdb->prepare( "SELECT name, email, note, status FROM {$table} WHERE event_id = %d", absint( $request['id'] ) )
		);
		return rest_ensure_response( $rows );
	}
}
