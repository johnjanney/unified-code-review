# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Outbound requests to customer-supplied URLs."""
import ipaddress
import socket
from urllib.parse import urljoin, urlsplit

import requests

ALLOWED_SCHEMES = {"https", "http"}
ALLOWED_PORTS = {None, 80, 443, 8080, 8443}
MAX_REDIRECTS = 3


class UnsafeUrl(ValueError):
    pass


def validate_public_url(url: str) -> str:
    parts = urlsplit(url)
    if parts.scheme not in ALLOWED_SCHEMES or not parts.hostname:
        raise UnsafeUrl("Only http and https URLs are allowed")
    if parts.port not in ALLOWED_PORTS:
        raise UnsafeUrl("Port not allowed")
    try:
        infos = socket.getaddrinfo(parts.hostname, parts.port or 443, proto=socket.IPPROTO_TCP)
    except socket.gaierror:
        raise UnsafeUrl("Host does not resolve")
    for info in infos:
        address = ipaddress.ip_address(info[4][0])
        if not address.is_global or address.is_multicast:
            raise UnsafeUrl("Address not allowed")
    return url


def fetch_public(url: str, *, method: str = "GET", timeout: float = 10, **kwargs) -> requests.Response:
    """Request a public URL, re-checking every redirect target."""
    for _ in range(MAX_REDIRECTS + 1):
        validate_public_url(url)
        response = requests.request(method, url, timeout=timeout, allow_redirects=False, **kwargs)
        if response.is_redirect and "location" in response.headers:
            url = urljoin(url, response.headers["location"])
            method = "GET"
            kwargs.pop("data", None)
            kwargs.pop("json", None)
            continue
        return response
    raise UnsafeUrl("Too many redirects")
