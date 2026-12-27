import threading

from werkzeug.serving import make_server

import one_app
import order_service
import stock_service


def test_one_app():
    one_app.stock["pizza"] = 5
    assert one_app.order("pizza") == "order OK, 4 left"


def test_two_services():
    stock_service.stock["pizza"] = 5
    server = make_server("127.0.0.1", 5001, stock_service.app)
    threading.Thread(target=server.serve_forever).start()
    try:
        assert order_service.order("pizza") == "order OK, 4 left"
    finally:
        server.shutdown()
        server.server_close()


def test_stock_service_is_down():
    answer = order_service.order("pizza")
    assert answer == "order saved, we check the stock later"
