import unittest

from state_race_lab import (
    SearchStore,
    batched_functional_increment,
    batched_stale_increment,
    reconcile_list_edit,
)


class TestStateRaceLab(unittest.TestCase):
    def test_functional_updater_prevents_lost_batched_updates(self) -> None:
        self.assertEqual(batched_stale_increment(10, 4), 11)
        self.assertEqual(batched_functional_increment(10, 4), 14)

    def test_abort_guard_ignores_out_of_order_slow_response(self) -> None:
        store = SearchStore()
        slow_seq = store.start_query()
        fast_seq = store.start_query()
        self.assertTrue(store.receive_safe(fast_seq, ["typescript"]))
        self.assertFalse(store.receive_safe(slow_seq, ["type"]))
        self.assertEqual(store.results, ["typescript"])
        self.assertEqual(store.aborted_seqs, [slow_seq])

    def test_stable_id_keys_preserve_row_draft_on_delete(self) -> None:
        rows = [
            {"id": "1", "draft": "first"},
            {"id": "2", "draft": "second"},
        ]
        bad = reconcile_list_edit(rows, "1", mode="index")
        good = reconcile_list_edit(rows, "1", mode="stable_id")
        self.assertEqual(bad[0]["draft"], "first")  # leaked draft from deleted row
        self.assertEqual(good[0]["draft"], "second")


if __name__ == "__main__":
    unittest.main()
