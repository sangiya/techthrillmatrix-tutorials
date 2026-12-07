import unittest

from spring_arch_lab import IoCContainer, LedgerDb, OrderService, TxProxy, build_problem_detail


class TestSpringArchLab(unittest.TestCase):
    def test_ioc_constructor_cycle_detection(self) -> None:
        c = IoCContainer()
        c.register("a", ("b",), lambda b: object())
        c.register("b", ("a",), lambda a: object())
        with self.assertRaises(RuntimeError) as ctx:
            c.resolve("a")
        self.assertIn("a -> b -> a", str(ctx.exception))

    def test_tx_proxy_rolls_back_whereas_bypass_leaks_partial_write(self) -> None:
        db = LedgerDb()
        svc = OrderService(db)
        with self.assertRaises(ValueError):
            svc.place_order_self_call_bug("ord-bad")
        self.assertEqual(db.committed_rows, ["ord-bad"])

        db2 = LedgerDb()
        proxy = TxProxy(OrderService(db2), db2)
        with self.assertRaises(ValueError):
            proxy.execute_in_tx("_write_then_fail", "ord-clean")
        self.assertEqual(db2.committed_rows, [])

    def test_rfc7807_problem_detail_shape(self) -> None:
        pd = build_problem_detail(400, "Validation Failed", "email invalid", "/v1/users")
        self.assertEqual(pd["status"], 400)
        self.assertEqual(pd["instance"], "/v1/users")


if __name__ == "__main__":
    unittest.main()
