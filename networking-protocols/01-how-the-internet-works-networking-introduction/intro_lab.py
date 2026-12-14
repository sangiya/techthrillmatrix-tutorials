"""Read a host from a web address."""

from urllib.parse import urlsplit


def host_and_path(address):
    parts = urlsplit(address)
    return parts.hostname, parts.path or '/'


if __name__ == "__main__":
    print(host_and_path('https://example.com/notes'))
