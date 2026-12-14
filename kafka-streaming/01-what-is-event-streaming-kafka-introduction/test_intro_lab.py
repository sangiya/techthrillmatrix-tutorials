import unittest

from intro_lab import OrderPlaced, publish_order, read_orders


class KafkaOrderModelTests(unittest.TestCase):
    def setUp(self):
        self.orders = []
        for order_id in (41, 42, 43):
            offset = publish_order(self.orders, OrderPlaced(order_id, "notebook", 2))
            self.assertEqual(offset, order_id - 41)

    def test_email_resumes_at_saved_offset(self):
        self.assertEqual([order.order_id for order in read_orders(self.orders, 1)], [42, 43])

    def test_inventory_reads_independently_and_reading_keeps_records(self):
        read_orders(self.orders, 1)
        self.assertEqual([order.order_id for order in read_orders(self.orders, 0)], [41, 42, 43])

    def test_reader_can_be_caught_up(self):
        self.assertEqual(read_orders(self.orders, 3), [])
