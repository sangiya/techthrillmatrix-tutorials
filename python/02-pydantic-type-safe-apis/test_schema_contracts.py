import unittest

from schema_contracts import ContractValidationError, parse_order_payload


class SchemaContractTests(unittest.TestCase):
    def test_valid_order_parses_and_normalizes_currency(self):
        order = parse_order_payload(
            {
                "order_id": "  ord-202  ",
                "currency": "usd",
                "items": [{"sku": "API-BOOK", "qty": 3, "unit_cents": 1500}],
            }
        )
        self.assertEqual(order.order_id, "ord-202")
        self.assertEqual(order.currency, "USD")
        self.assertEqual(order.total_cents, 4500)

    def test_rejects_bool_injection_unknown_fields_and_collects_all_errors(self):
        with self.assertRaises(ContractValidationError) as ctx:
            parse_order_payload(
                {
                    "order_id": "",
                    "currency": "BTC",
                    "admin": True,
                    "items": [{"sku": "X", "qty": True, "unit_cents": -10}],
                }
            )
        fields = {e["field"] for e in ctx.exception.errors}
        self.assertIn("order_id", fields)
        self.assertIn("currency", fields)
        self.assertIn("admin", fields)
        self.assertIn("items[0].qty", fields)
        self.assertIn("items[0].unit_cents", fields)


if __name__ == "__main__":
    unittest.main()
