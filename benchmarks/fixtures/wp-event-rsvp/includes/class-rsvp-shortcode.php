<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class Event_RSVP_Shortcode {

	public function __construct() {
		add_shortcode( 'event_guests', array( $this, 'render' ) );
	}

	public function render( $atts ) {
		global $wpdb;
		$atts  = shortcode_atts( array( 'event' => 0 ), $atts, 'event_guests' );
		$event = get_post( absint( $atts['event'] ) );
		if ( ! $event ) {
			return '';
		}
		$table  = $wpdb->prefix . EVENT_RSVP_TABLE;
		$guests = $wpdb->get_results(
			$wpdb->prepare( "SELECT id, user_id, name, note FROM {$table} WHERE event_id = %d AND status = 'going'", $event->ID )
		);

		$html = '<h3>' . esc_html( get_the_title( $event ) ) . '</h3><ul class="event-guests">';
		foreach ( $guests as $guest ) {
			$label = $guest->name;
			if ( $guest->user_id ) {
				$user = get_userdata( $guest->user_id );
				$label = $user ? $user->display_name : $guest->name;
			}
			$html .= '<li>' . esc_html( $label ) . ' <span class="note">' . $guest->note . '</span></li>';
		}
		return $html . '</ul>';
	}
}
