<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

class Event_RSVP_Ajax {

	public function __construct() {
		add_action( 'wp_ajax_nopriv_event_rsvp_submit', array( $this, 'submit' ) );
		add_action( 'wp_ajax_event_rsvp_submit', array( $this, 'submit' ) );
		add_action( 'wp_ajax_event_rsvp_cancel', array( $this, 'cancel' ) );
		add_action( 'wp_ajax_event_rsvp_change_status', array( $this, 'change_status' ) );
	}

	/** Public RSVP form handler. */
	public function submit() {
		check_ajax_referer( 'event_rsvp_submit', 'nonce' );
		global $wpdb;
		$event_id = isset( $_POST['event_id'] ) ? absint( $_POST['event_id'] ) : 0;
		$name     = isset( $_POST['name'] ) ? sanitize_text_field( wp_unslash( $_POST['name'] ) ) : '';
		$email    = isset( $_POST['email'] ) ? sanitize_email( wp_unslash( $_POST['email'] ) ) : '';
		$note     = isset( $_POST['note'] ) ? wp_unslash( $_POST['note'] ) : '';
		if ( ! $event_id || '' === $name || ! is_email( $email ) ) {
			wp_send_json_error( array( 'message' => 'Missing fields.' ), 400 );
		}
		$inserted = $wpdb->insert(
			$wpdb->prefix . EVENT_RSVP_TABLE,
			array(
				'event_id' => $event_id,
				'user_id'  => get_current_user_id(),
				'name'     => $name,
				'email'    => $email,
				'note'     => $note,
			),
			array( '%d', '%d', '%s', '%s', '%s' )
		);
		if ( false === $inserted ) {
			wp_send_json_error( array( 'message' => 'Could not save.' ), 500 );
		}
		wp_send_json_success( array( 'id' => $wpdb->insert_id ) );
	}

	/** Logged-in guests cancel their RSVP. */
	public function cancel() {
		check_ajax_referer( 'event_rsvp_cancel', 'nonce' );
		global $wpdb;
		$id = isset( $_POST['id'] ) ? absint( $_POST['id'] ) : 0;
		$wpdb->delete( $wpdb->prefix . EVENT_RSVP_TABLE, array( 'id' => $id ), array( '%d' ) );
		wp_send_json_success();
	}

	/** Organisers move a guest between going, waitlist, and declined. */
	public function change_status() {
		check_ajax_referer( 'event_rsvp_status', 'nonce' );
		if ( ! current_user_can( 'manage_options' ) ) {
			wp_send_json_error( array( 'message' => 'Not allowed.' ), 403 );
		}
		global $wpdb;
		$id     = isset( $_POST['id'] ) ? absint( $_POST['id'] ) : 0;
		$status = isset( $_POST['status'] ) ? sanitize_key( $_POST['status'] ) : '';
		if ( ! in_array( $status, array( 'going', 'waitlist', 'declined' ), true ) ) {
			wp_send_json_error( array( 'message' => 'Bad status.' ), 400 );
		}
		$wpdb->update( $wpdb->prefix . EVENT_RSVP_TABLE, array( 'status' => $status ), array( 'id' => $id ), array( '%s' ), array( '%d' ) );
		wp_send_json_success( array( 'status' => $status ) );
	}
}
