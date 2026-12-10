# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Outbound URL checks."""
import pytest

from fdesk.core import urls


@pytest.mark.parametrize("url", ["http://127.0.0.1/", "http://169.254.169.254/latest/meta-data/", "file:///etc/passwd",
                                 "http://localhost:6379/", "gopher://example.com/"])
def test_internal_and_odd_urls_are_rejected(url):
    with pytest.raises(urls.UnsafeUrl):
        urls.validate_public_url(url)
