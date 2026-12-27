import ssl
import threading

import pytest

from client import visit
from server import make_server


@pytest.fixture(scope="module", autouse=True)
def server():
    server = make_server(8444)
    threading.Thread(target=server.serve_forever).start()
    yield
    server.shutdown()


def test_the_page_is_ok():
    page = visit("localhost", 8444, "client.pem")
    address, version, answer, times = page
    assert address == "127.0.0.1"
    assert version == "TLSv1.3"
    assert "200 OK" in answer


def test_unknown_certificate_is_refused():
    with pytest.raises(ssl.SSLCertVerificationError):
        visit("localhost", 8444)
