<?php
// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).

defined( 'ABSPATH' ) || exit;

/** @var array $cards */
?>
<h2><?php esc_html_e( 'Store credit', 'wsc' ); ?></h2>
<table class="shop_table">
	<thead><tr><th><?php esc_html_e( 'Card', 'wsc' ); ?></th><th><?php esc_html_e( 'Balance', 'wsc' ); ?></th><th><?php esc_html_e( 'Expires', 'wsc' ); ?></th></tr></thead>
	<tbody>
	<?php foreach ( $cards as $card ) : ?>
		<tr>
			<td><?php echo esc_html( $card->code ); ?></td>
			<td><?php echo wp_kses_post( wc_price( $card->balance ) ); ?></td>
			<td><?php echo esc_html( $card->expires_at ? wc_format_datetime( wc_string_to_datetime( $card->expires_at ) ) : '—' ); ?></td>
		</tr>
	<?php endforeach; ?>
	</tbody>
</table>
