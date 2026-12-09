<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class Event_RSVP_Admin {

	public function __construct() {
		add_action( 'admin_menu', array( $this, 'menu' ) );
		add_action( 'admin_post_event_rsvp_settings', array( $this, 'save_settings' ) );
	}

	public function menu() {
		add_menu_page( 'Event RSVP', 'Event RSVP', 'manage_options', 'event-rsvp', array( $this, 'render' ) );
	}

	public function render() {
		global $wpdb;
		if ( ! current_user_can( 'manage_options' ) ) {
			wp_die( esc_html__( 'Not allowed.', 'event-rsvp' ) );
		}
		$table = $wpdb->prefix . EVENT_RSVP_TABLE;
		$event = isset( $_GET['event'] ) ? $_GET['event'] : '0';
		$guests = $wpdb->get_results( "SELECT * FROM {$table} WHERE event_id = " . $event . " ORDER BY id DESC" );

		echo '<div class="wrap"><h1>' . esc_html__( 'Guests', 'event-rsvp' ) . '</h1><table class="widefat">';
		foreach ( $guests as $guest ) {
			echo '<tr><td>' . esc_html( $guest->name ) . '</td><td>' . esc_html( $guest->email ) . '</td></tr>';
		}
		echo '</table>';
		echo '<form method="post" action="' . esc_url( admin_url( 'admin-post.php' ) ) . '">';
		echo '<input type="hidden" name="action" value="event_rsvp_settings">';
		echo '<label>Capacity <input name="capacity" value="' . esc_attr( get_option( 'event_rsvp_capacity', 50 ) ) . '"></label>';
		submit_button();
		echo '</form></div>';
	}

	public function save_settings() {
		if ( ! current_user_can( 'manage_options' ) ) {
			wp_die( esc_html__( 'Not allowed.', 'event-rsvp' ) );
		}
		$capacity = isset( $_POST['capacity'] ) ? absint( $_POST['capacity'] ) : 50;
		update_option( 'event_rsvp_capacity', $capacity );
		wp_safe_redirect( admin_url( 'admin.php?page=event-rsvp&updated=1' ) );
		exit;
	}
}
