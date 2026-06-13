import socket
import ipaddress
from urllib.parse import urlparse


def is_private_ip(ip_str: str) -> bool:
    try:
        ip = ipaddress.ip_address(ip_str)
        return ip.is_private or ip.is_loopback or ip.is_reserved or ip.is_link_local or ip.is_multicast
    except Exception:
        return True


def validate_repo_url(url: str) -> None:
    """Validate the provided repo URL.

    Raises ValueError on invalid or disallowed URLs (private IPs, localhost, unsupported schemes).
    """
    parsed = urlparse(url)
    scheme = parsed.scheme.lower()
    if scheme not in ("http", "https"):
        raise ValueError("Only http/https repository URLs are allowed")

    host = parsed.hostname
    if not host:
        raise ValueError("Invalid URL: missing host")

    # Block localhost names
    if host in ("localhost", "127.0.0.1", "::1"):
        raise ValueError("Refusing local host")

    # Resolve DNS to IP(s) and check addresses
    try:
        infos = socket.getaddrinfo(host, None)
    except Exception:
        # If DNS resolution fails, be conservative and reject
        raise ValueError("Unable to resolve host")

    ips = set()
    for info in infos:
        addr = info[4][0]
        ips.add(addr)

    for ip_str in ips:
        if is_private_ip(ip_str):
            raise ValueError("Refusing private or local IP address")

    # Passed checks
    return None
