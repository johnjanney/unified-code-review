// INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
(function () {
	const form = document.querySelector('#wsc-apply');
	if (!form) return;
	const message = document.querySelector('#wsc-message');
	const balance = document.querySelector('#wsc-balance');

	form.addEventListener('submit', async (event) => {
		event.preventDefault();
		const body = new URLSearchParams({
			action: 'wsc_apply_code',
			nonce: window.wscCheckout.nonce,
			code: form.querySelector('input[name="code"]').value,
		});
		const res = await fetch(window.wscCheckout.ajaxUrl, { method: 'POST', body, credentials: 'same-origin' });
		const json = await res.json();
		if (!json.success) {
			message.textContent = json.data && json.data.message ? json.data.message : 'Something went wrong.';
			return;
		}
		message.textContent = '';
		// wc_price() output from the server: markup around a number formatted by WooCommerce.
		balance.innerHTML = json.data.balance;
		document.body.dispatchEvent(new Event('update_checkout'));
	});
})();
