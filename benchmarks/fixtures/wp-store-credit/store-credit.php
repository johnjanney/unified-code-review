<?php
/**
 * Plugin Name: Store Credit for WooCommerce
 * Description: Gift cards, refunds to store credit, and credit transfers between customers.
 * Version: 1.4.2
 * Requires Plugins: woocommerce
 *
 * INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
 */

defined( 'ABSPATH' ) || exit;

define( 'WSC_VERSION', '1.4.2' );
define( 'WSC_FILE', __FILE__ );
define( 'WSC_DIR', __DIR__ );

require_once WSC_DIR . '/includes/class-wsc-repository.php';
require_once WSC_DIR . '/includes/class-wsc-codes.php';
require_once WSC_DIR . '/includes/class-wsc-emails.php';
require_once WSC_DIR . '/includes/class-wsc-checkout.php';
require_once WSC_DIR . '/includes/class-wsc-refunds.php';
require_once WSC_DIR . '/includes/class-wsc-transfer.php';
require_once WSC_DIR . '/includes/class-wsc-rest.php';
require_once WSC_DIR . '/includes/class-wsc-pos-webhook.php';
require_once WSC_DIR . '/includes/class-wsc-account.php';
require_once WSC_DIR . '/includes/class-wsc-purchase.php';
require_once WSC_DIR . '/includes/class-wsc-admin-report.php';
require_once WSC_DIR . '/includes/class-wsc-cron.php';
require_once WSC_DIR . '/includes/class-wsc-plugin.php';

register_activation_hook( __FILE__, array( 'WSC_Plugin', 'activate' ) );
register_deactivation_hook( __FILE__, array( 'WSC_Cron', 'unschedule' ) );

add_action( 'plugins_loaded', array( 'WSC_Plugin', 'boot' ) );
