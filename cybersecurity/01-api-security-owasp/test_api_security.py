import unittest
from fastapi import HTTPException
from vulnerable_vs_secure_api import (
    get_current_user,
    get_order_secure_handler,
    get_order_vulnerable_handler,
)


class ApiSecurityTests(unittest.TestCase):
    def test_unauthenticated_request_rejected(self):
        with self.assertRaises(HTTPException) as ctx:
            get_current_user(None)
        self.assertEqual(ctx.exception.status_code, 401)

    def test_bola_exploit_works_on_vulnerable_endpoint(self):
        alice = get_current_user("token-alice-demo")
        order = get_order_vulnerable_handler(102, alice)
        self.assertEqual(order["owner"], "bob")

    def test_secure_endpoint_blocks_cross_user_access(self):
        alice = get_current_user("token-alice-demo")
        with self.assertRaises(HTTPException) as ctx:
            get_order_secure_handler(102, alice)
        self.assertEqual(ctx.exception.status_code, 403)

        own = get_order_secure_handler(101, alice)
        self.assertEqual(own["owner"], "alice")


if __name__ == "__main__":
    unittest.main()
