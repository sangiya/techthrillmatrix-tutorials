import unittest
from index_benchmark import explain_plan, setup_orders_db, time_query


class IndexBenchmarkTests(unittest.TestCase):
    def test_composite_index_switches_scan_to_search_and_speeds_up(self):
        conn = setup_orders_db(20_000)
        sql = "SELECT id, total_cents FROM orders WHERE customer_id = ? AND status = ?"
        params = (17, "PAID")

        before_plan = " ".join(explain_plan(conn, sql, params)).upper()
        self.assertIn("SCAN", before_plan)
        before_ms = time_query(conn, sql, params, runs=20)

        conn.execute("CREATE INDEX idx_cust_status ON orders(customer_id, status)")
        after_plan = " ".join(explain_plan(conn, sql, params)).upper()
        self.assertIn("SEARCH", after_plan)
        self.assertIn("IDX_CUST_STATUS", after_plan)
        after_ms = time_query(conn, sql, params, runs=20)
        self.assertLess(after_ms, before_ms)


if __name__ == "__main__":
    unittest.main()
