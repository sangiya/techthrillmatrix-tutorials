# DNS, TCP, TLS, HTTP: What Happens When You Open a Page

Start your own HTTPS server, visit it with Python, and measure every step of the way.

## What you will learn

- Follow one request in four steps
- Start your own HTTPS server
- Measure DNS, TCP, TLS and HTTP
- Understand a certificate error

## Setup

| Computer | Commands |
| --- | --- |
| Windows | `winget install -e --id Python.Python.3.14`<br>`py -m pip install trustme pytest` |
| macOS | `brew install python`<br>`python3 -m venv .venv`<br>`source .venv/bin/activate`<br>`pip install trustme pytest` |
| Ubuntu | `sudo apt install python3-venv`<br>`python3 -m venv .venv`<br>`source .venv/bin/activate`<br>`pip install trustme pytest` |

Official pages: <https://developer.mozilla.org/docs/Web/HTTP> and <https://docs.python.org/3/library/ssl.html>

## Theory

1. **DNS** turns the name into the number (IP address) of the server.
2. **TCP** opens a connection.
3. **TLS** checks the certificate and locks the line. Nobody on the way can read or change it.
4. **HTTP** asks for the page.

- **Certificate**: the ID card of a server.
- **HTTP/2**: many questions and answers over one connection at the same time.
- **gRPC**: a fast way for programs to call each other. It uses HTTP/2.

## Code

`server.py`

```python
import ssl
from http.server import (
    BaseHTTPRequestHandler, ThreadingHTTPServer)


class Page(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Hello from my server")

    def log_message(self, *args):
        pass


def make_server(port=8443):
    server = ThreadingHTTPServer(("", port), Page)
    tls = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
    tls.load_cert_chain("server.pem", "server.key")
    server.socket = tls.wrap_socket(
        server.socket, server_side=True)
    return server


if __name__ == "__main__":
    make_server().serve_forever()
```

A small HTTPS server.

`client.py`

```python
import socket
import ssl
import sys
import time


def visit(name, port, own_ca=None):
    times = [time.perf_counter()]

    # 1. DNS: the name becomes a number
    address = socket.gethostbyname(name)
    times.append(time.perf_counter())

    # 2. TCP: open a connection
    line = socket.create_connection((address, port), 5)
    times.append(time.perf_counter())

    # 3. TLS: check the certificate, and lock the line
    tls = ssl.create_default_context(cafile=own_ca)
    line = tls.wrap_socket(line, server_hostname=name)
    times.append(time.perf_counter())

    # 4. HTTP: ask for the page
    question = f"GET / HTTP/1.0\r\nHost: {name}\r\n\r\n"
    line.sendall(question.encode())
    answer = line.recv(4096).decode().splitlines()[0]
    times.append(time.perf_counter())
    return address, line.version(), answer, times


if __name__ == "__main__":
    if len(sys.argv) > 1:
        result = visit(sys.argv[1], 443)
    else:
        result = visit("localhost", 8443, "client.pem")
    address, version, answer, times = result
    print(address, version, answer)
    steps = ("DNS", "TCP", "TLS", "HTTP")
    for step, start, end in zip(steps, times, times[1:]):
        print(f"{step:<5}{(end - start) * 1000:6.1f} ms")
```

Visits a server and measures the four steps.

`test_client.py`

```python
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
```

The page is OK, and an unknown certificate is refused.

## Run it

```text
# make a certificate for your own computer, only for tests
python -m trustme

# terminal 1
python server.py

# terminal 2
python client.py
python client.py example.com
```

## Test it

```text
python -m pytest -q
..
2 passed
```

## Common mistakes

- The certificate check is switched off: anybody can play your server. Trust your certificate instead.
- `server.key` in git: the key is secret. Write it into `.gitignore`.
- No timeout: your program waits very long when the server does not answer.

## Practice

1. Change the text of your page.
2. Measure two real websites.
3. Show the number of a website.

## Solutions

1. `self.wfile.write(b"Welcome to my shop")`, then start the server again.

2. `python client.py example.com` and `python client.py python.org`

3. `print(socket.gethostbyname("example.com"))`

## Interview questions

**What happens when you open a website?**
DNS finds the number. TCP opens the line. TLS checks the certificate and locks the line. HTTP gets the page.

**What is the difference between HTTP and HTTPS?**
HTTPS is HTTP over TLS. Nobody on the way can read or change the page.

**What is better in HTTP/2?**
Many questions and answers use one connection at the same time.

## Next lesson

React: state and rendering.
