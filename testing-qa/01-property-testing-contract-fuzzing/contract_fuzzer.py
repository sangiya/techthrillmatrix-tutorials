"""Property-Based Fuzzing, Counterexample Shrinking & API Contract Verifier.

Zero external dependencies — runnable teaching lab for @TechThrillMatrix.
"""

from __future__ import annotations

import random


def buggy_apply_discount_cents(subtotal_cents: int, pct: int) -> int:
    """Bug: binary float multiplication (pct * 0.01) truncates e.g. 100 * 0.29 -> 28.999999999999996."""
    return subtotal_cents - int(subtotal_cents * (pct * 0.01))


def exact_apply_discount_cents(subtotal_cents: int, pct: int) -> int:
    """Safe integer basis-point arithmetic."""
    if subtotal_cents < 0 or not (0 <= pct <= 100):
        raise ValueError("Invalid money or discount percent")
    discount = (subtotal_cents * pct) // 100
    return subtotal_cents - discount


def fuzz_and_shrink_discount(fn, trials: int = 800, seed: int = 7) -> tuple[bool, tuple[int, int] | None]:
    """Find invariant breach and shrink (subtotal, pct) to minimal failing input."""
    rng = random.Random(seed)
    counterexample: tuple[int, int] | None = None

    def property_holds(sub: int, pct: int) -> bool:
        discounted = fn(sub, pct)
        max_disc = fn(sub, 100)
        return 0 <= discounted <= sub and discounted >= max_disc and (sub - discounted) == (sub * pct) // 100

    for idx in range(trials):
        sub = (rng.randint(1, 500) * 100) if idx % 3 == 0 else rng.randint(0, 50_000)
        pct = rng.randint(0, 100)
        if not property_holds(sub, pct):
            counterexample = (sub, pct)
            break

    if counterexample is None:
        return True, None

    sub, pct = counterexample
    while sub > 1 and not property_holds(sub // 2, pct):
        sub //= 2
    while pct > 1 and not property_holds(sub, pct - 1):
        pct -= 1
    return False, (sub, pct)


def verify_api_contract(payload: dict, schema: dict[str, tuple[type, bool]]) -> list[str]:
    """Consumer-driven contract validator checking required keys and strict types."""
    errors: list[str] = []
    for field_name, (expected_type, required) in schema.items():
        if field_name not in payload:
            if required:
                errors.append(f"missing_required:{field_name}")
            continue
        val = payload[field_name]
        if expected_type is int and isinstance(val, bool):
            errors.append(f"type_mismatch:{field_name}:got_bool_expected_int")
        elif not isinstance(val, expected_type):
            errors.append(f"type_mismatch:{field_name}:got_{type(val).__name__}")
    return errors


if __name__ == "__main__":
    print("fuzz_buggy:", fuzz_and_shrink_discount(buggy_apply_discount_cents))
    print("fuzz_exact:", fuzz_and_shrink_discount(exact_apply_discount_cents))
    contract = {"order_id": (str, True), "total_cents": (int, True), "coupon": (str, False)}
    print("contract_valid:", verify_api_contract({"order_id": "ord-9", "total_cents": 1999}, contract))
    print("contract_broken:", verify_api_contract({"order_id": "ord-9", "total_cents": "19.99"}, contract))
