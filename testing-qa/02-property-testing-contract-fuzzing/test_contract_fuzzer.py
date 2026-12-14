import unittest

from contract_fuzzer import (
    buggy_apply_discount_cents,
    exact_apply_discount_cents,
    fuzz_and_shrink_discount,
    verify_api_contract,
)


class TestContractFuzzer(unittest.TestCase):
    def test_fuzzer_catches_float_drift_and_shrinks_counterexample(self) -> None:
        ok, example = fuzz_and_shrink_discount(buggy_apply_discount_cents, trials=500, seed=7)
        self.assertFalse(ok)
        self.assertIsNotNone(example)
        ok_fixed, none_ex = fuzz_and_shrink_discount(exact_apply_discount_cents, trials=500, seed=7)
        self.assertTrue(ok_fixed)
        self.assertIsNone(none_ex)

    def test_consumer_contract_rejects_type_drift_and_bool_as_int(self) -> None:
        schema = {"id": (str, True), "qty": (int, True)}
        self.assertEqual(verify_api_contract({"id": "x", "qty": 3}, schema), [])
        errs = verify_api_contract({"qty": True}, schema)
        self.assertIn("missing_required:id", errs)
        self.assertIn("type_mismatch:qty:got_bool_expected_int", errs)


if __name__ == "__main__":
    unittest.main()
