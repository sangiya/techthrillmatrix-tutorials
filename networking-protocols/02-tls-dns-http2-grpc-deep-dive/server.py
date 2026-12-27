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
