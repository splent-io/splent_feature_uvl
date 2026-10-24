"""A fetch from the server that only reads where it may (UV-1).

The import by URL fetched whatever address the query named: any host, any
address (the hub's own network, the cloud's metadata service), redirects
followed and no size limit, so a signed-in visitor, or a page that sent one
there, could make the hub read its own network. fetch() reads one address
and refuses the rest:

- http or https, with no user name or password in the address;
- a host the caller allows, by its exact name;
- every address the host resolves to public: no private, loopback,
  link-local, multicast or reserved one, an IPv4 address inside an IPv6 one
  included;
- the connection made to the address that was checked, never to a second
  lookup, so a name that resolves elsewhere the next time (DNS rebinding)
  reaches nothing new; https still checks the certificate of the host;
- no redirect followed: its target would skip the checks;
- at most ``max_bytes``, within ``timeout`` seconds in all.

The connection is made with http.client and not urllib, which also reads
proxies from the environment and follows redirects. It is the safe fetch
FW-2 asks of the framework, kept here until the framework has one.
"""

import http.client
import ipaddress
import socket
import ssl
import time
from dataclasses import dataclass
from urllib import parse as urllib_parse

#: The chunk the body is read in.
CHUNK = 64 * 1024


class FetchError(ValueError):
    """Why an address was not fetched, as a user can read it."""


@dataclass(frozen=True)
class Target:
    """An address that passed the checks, and the address to connect to."""

    scheme: str
    host: str
    port: int
    path: str
    address: str


def _public(address: str) -> bool:
    ip = ipaddress.ip_address(address.split("%", 1)[0])
    mapped = getattr(ip, "ipv4_mapped", None)
    if mapped is not None:
        ip = mapped
    return ip.is_global and not ip.is_multicast


def check(url: str, allowed_hosts) -> Target:
    """The target ``url`` names, or FetchError: another scheme, a host off
    ``allowed_hosts``, or a host that resolves to an address that is not
    public."""
    parsed = urllib_parse.urlsplit((url or "").strip())
    if parsed.scheme not in {"http", "https"}:
        raise FetchError("The address must use HTTP or HTTPS.")
    if parsed.username or parsed.password:
        raise FetchError("The address may not carry a user name or a password.")
    host = (parsed.hostname or "").lower().rstrip(".")
    allowed = [name.lower().rstrip(".") for name in allowed_hosts or ()]
    if not host or host not in allowed:
        raise FetchError(
            f"Files can only be imported from {', '.join(allowed) or 'no host'}."
        )
    try:
        port = parsed.port or (443 if parsed.scheme == "https" else 80)
    except ValueError as exc:
        raise FetchError("The address names a port that is not a number.") from exc
    try:
        addresses = [
            info[4][0]
            for info in socket.getaddrinfo(host, port, proto=socket.IPPROTO_TCP)
        ]
    except (socket.gaierror, UnicodeError) as exc:
        raise FetchError("The address could not be reached.") from exc
    if not addresses:
        raise FetchError("The address could not be reached.")
    for address in addresses:
        if not _public(address):
            raise FetchError("The address leads to a place that is not public.")
    path = parsed.path or "/"
    if parsed.query:
        path = f"{path}?{parsed.query}"
    return Target(parsed.scheme, host, port, path, addresses[0])


def _connection(target: Target, timeout: float):
    """An HTTP(S) connection to ``target.host`` that opens its socket to the
    address that was checked. The host stays the connection's own, so https
    sends it (SNI) and checks the certificate against it."""
    if target.scheme == "https":
        connection = http.client.HTTPSConnection(
            target.host,
            target.port,
            timeout=timeout,
            context=ssl.create_default_context(),
        )
    else:
        connection = http.client.HTTPConnection(
            target.host, target.port, timeout=timeout
        )

    # http.client opens its socket through this attribute, with (host, port).
    def create_connection(address, timeout=None, source_address=None):
        return socket.create_connection(
            (target.address, address[1]), timeout, source_address
        )

    connection._create_connection = create_connection
    return connection


def fetch(
    url: str,
    *,
    allowed_hosts,
    max_bytes: int,
    timeout: float,
    user_agent: str = "SPLENT safe fetch",
) -> bytes:
    """The body at ``url``, at most ``max_bytes`` of it, within ``timeout``
    seconds in all, or FetchError saying why not (see the module doc)."""
    target = check(url, allowed_hosts)
    deadline = time.monotonic() + timeout
    connection = _connection(target, timeout)
    try:
        try:
            connection.request(
                "GET",
                target.path,
                headers={"User-Agent": user_agent, "Accept": "*/*"},
            )
            response = connection.getresponse()
        except (OSError, http.client.HTTPException) as exc:
            raise FetchError("The address could not be reached.") from exc
        if 300 <= response.status < 400:
            raise FetchError(
                "The address redirects elsewhere, and redirects are not followed."
            )
        if response.status != 200:
            raise FetchError(f"The file could not be fetched (HTTP {response.status}).")
        chunks, size = [], 0
        while True:
            if time.monotonic() > deadline:
                raise FetchError("The file took too long to arrive.")
            try:
                chunk = response.read(CHUNK)
            except (OSError, http.client.HTTPException) as exc:
                raise FetchError("The file could not be read to the end.") from exc
            if not chunk:
                break
            size += len(chunk)
            if size > max_bytes:
                raise FetchError(f"The file is larger than {max_bytes} bytes.")
            chunks.append(chunk)
        return b"".join(chunks)
    finally:
        connection.close()
