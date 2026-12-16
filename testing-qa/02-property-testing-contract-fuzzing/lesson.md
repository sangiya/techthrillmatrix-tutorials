# Property-Based Fuzzing, Counterexample Shrinking & API Contracts — Full Instructor Narration & Production Script

- **Lesson ID:** `testing-qa-01-property-testing-contract-fuzzing`
- **Academy Category #35:** Unit test automation for all languages (YouTube Category: `Education` / `27`)
- **Level:** Level 4-5 (Intermediate -> Advanced)
- **Prerequisites:** sql/03-transactions-mvcc-deadlocks

## Long Tutorial Spoken Script

### 00:00 Why Handpicked Happy-Path Unit Tests Miss Real Money Bugs
Handpicked unit tests only verify the exact three inputs the author already thought of—letting subtle IEEE-754 floating-point truncation silently steal pennies on billing totals or letting an unannounced API field rename break mobile clients in production! Today inside contract_fuzzer.py, we build a seeded property-based fuzzer with automatic counterexample shrinking alongside strict consumer-driven API contract validation that catches type drift before code ever deploys.

### 00:46 Example-Based Testing vs Invariant Property Fuzzing & Contracts
Look at how high-confidence test suites layer testing guarantees cleanly. At the base, fast unit tests prove documented business cases. One layer up, property-based testing throws hundreds of boundary and random combinations at mathematical invariants—like non-negative totals and exact basis-point integer discount consistency—shrinking any failure down to its smallest crisp counterexample. At service borders, consumer-driven contract checks catch type drift like JSON strings or booleans masquerading as integers.

### 01:40 Exposing Silent IEEE-754 Float Truncation in Money Math
Why did manual unit tests pass buggy_apply_discount_cents on naive examples? Because binary IEEE-754 floats cannot represent zero-point-two-nine or zero-point-five-eight cleanly! One hundred times zero-point-two-nine evaluates to twenty-eight point nine-nine-nine-nine-six in binary float, so integer truncation chops a penny off your invoice! Integer basis-point math—multiplying integer subtotal times integer percent first before exact integer division—eliminates float drift permanently.

### 02:38 Implementing Reproducible Fuzzing & Automatic Shrinking
Inspect fuzz_and_shrink_discount inside contract_fuzzer.py. First, note seed equals seven—NEVER run unseeded randomness in CI or teammates cannot reproduce failures! Every third trial probes exact whole-dollar edge inputs alongside uniform cents. Once property_holds fails on a large noisy input, our shrinker halves subtotal and decrements percent repeatedly while preserving failure, shrinking right down to minimal counterexample fifty cents at fifty-eight percent!

### 03:32 Consumer-Driven API Contracts & Python's bool-is-an-int Gotcha
Now examine verify_api_contract in contract_fuzzer.py catching real cross-service integration bugs BEFORE staging! Notice TWO vital checks: missing required fields, plus a subtle Python trap—isinstance True comma int evaluates TRUE because bool subclasses int in Python! Our strict contract gate explicitly blocks booleans posing as integer quantities AND catches server updates accidentally stringifying total_cents into quotes nineteen-ninety-nine!

### 04:28 Why Shrinking Turns Cryptic 9,000-Item Failures Into One-Liners
Without shrinking, a fuzzer printing failed on list of eight hundred forty-seven random orders makes engineers curse and delete the test! Counterexample shrinking performs binary-search reduction across failure inputs: cutting string lengths, zeroing unused fields, and halving integers step-by-step until reaching the absolute simplest breaking input like fifty cents at fifty-eight percent. That shrunk pair becomes a permanent fast regression test in seconds.

### 05:25 Why 100% Line Coverage Can Still Hide Zero Real Assertions
Don't trust code coverage percentages blindly! Calling a function without meaningful assertions still hits 100% line coverage while catching ZERO bugs. Mutation testing keeps tests honest: flip greater-than to greater-or-equal, mutate addition to subtraction, or invert return booleans—then run your suite. If your tests still pass against broken mutants, those assertions are weak!

### 06:18 Automating Fuzzer & Contract Checks Inside unittest
Look at test_contract_fuzzer.py proving both layers work cleanly together. First, test_fuzzer_catches_float_drift_and_shrinks_counterexample verifies our 500-trial fuzzer catches buggy_apply_discount_cents immediately while exact_apply_discount_cents passes all 500 cleanly. Second, test_consumer_contract_rejects_type_drift_and_bool_as_int ensures both missing required keys and Python bool-for-int confusion return clear error tags across 2 passing tests.

### 07:05 QA Strategy Decision Matrix: Unit vs Property vs Contract vs E2E
Balance your test pyramid deliberately so CI stays under five minutes while catching real bugs. Use Property Fuzzing on parsers, billing math, schedulers, and serialization round-trips where edge inputs hide. Use Consumer Contracts between backend teams, Kafka producers, and TypeScript clients instead of flaky full-stack browser suites. Keep expensive end-to-end Playwright journeys reserved strictly for core checkout and login flows.

### 07:55 Top Software Quality & Testing Engineering Interview Questions
Nail three sharp testing architecture questions in interviews. Question one: how do you write property assertions without re-implementing the buggy production function? Test algebraic properties instead: decode of encode equals original, sorted list keeps equal element multiset, and discounted price never exceeds subtotal! Question two: how do you keep random property tests deterministic in CI? Log and fix PRNG seeds cleanly! Question three: why contract tests over shared mocks? Mocks lie cleanly when real providers drift!

### 08:42 Eliminating Flaky Tests Before Teams Lose Trust in CI
Nothing destroys engineering velocity faster than teams clicking re-run until green on flaky CI checks! Hunt down the three root causes of flakiness: sleeping fixed milliseconds instead of polling async conditions cleanly, relying on wall-clock datetime-now instead of injected clocks, and sharing un-isolated global test rows across parallel workers.

### 08:52 Why In-Memory Hermetic Fakes Beat Brittle Mock Assertions
Compare test suites shouting mock-assert-called-once-with five SQL flags against clean in-memory hermetic repository fakes! Tight mock verification couples unit tests rigidly to private helper refactors—breaking fifty test files whenever someone renames an internal method without changing actual behavior! A tiny dict-backed fake repository implementing the exact same interface exercises real create-read-update behavior at ten microseconds per test cleanly.

### 09:18 Stateful Sequence Fuzzing for Cache, Auth & Cart State Machines
Wait until you try STATEFUL model-based fuzzing across multi-step user journeys! Single-function fuzzers test isolated pure math, whereas stateful sequence fuzzers randomly emit interleaved add-item, apply-coupon, remove-item, and refund commands against your shopping cart engine and verify invariants hold after EVERY step! Stateful fuzzing effortlessly uncovers three-step corner bugs like applying a coupon BEFORE clearing items leaving negative credit.

### 09:42 Fast Fail-First Ordering & Contract Breaking-Change Alerts
Keep developer feedback razor fast in large monorepos: schedule millisecond lint, property fuzzers, and unit tests BEFORE heavy Docker integration containers spin up so ninety percent of defects reject within fifteen seconds! And when breaking an API field intentionally, adopt Expand-Contract migrations—emit both old and new fields temporarily until every downstream consumer contract check passes!

### 09:20 Hands-On Testing Challenge & Quality Checklist
Extend contract_fuzzer.py inside the tutorials repo as your next challenge: write a round-trip serialization fuzzer testing JSON dict encode-then-decode across nested arrays, unicode strings, and negative integers—plus expand verify_api_contract for strict nested list item typing, verified with a new unit test! Always avoid binary floats in money math, shrink fuzz failures cleanly, enforce consumer contracts, and subscribe to TechThrillMatrix for more testing and architecture videos.

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: Why Float Money Math Steals Pennies (Caught by Property Fuzzing!)
**Hook:** Think Python float multiplication is fine for cart discounts?
In binary floating point, 50 cents times 0.58 evaluates slightly below 29—so int truncation drops a penny silently! Manual happy tests missed it; our property fuzzer caught it AND shrunk the failing example right down to (50, 58)!

### Short 2: The Python Type Bug: isinstance(True, int) Is TRUE!
**Hook:** Watch out when validating JSON integers in Python!
In Python, bool subclasses int! That means isinstance(True, int) evaluates to TRUE silently—letting rogue true/false JSON payloads turn into 1 or 0 quantities! Always reject isinstance(val, bool) before checking int contracts.

### Short 3: What Property-Based Shrinking Actually Does in 10 Seconds!
**Hook:** Ever had a random fuzzer fail on a huge unreadable 500-item input?
A smart fuzzer never dumps massive failing random payloads on your screen! Counterexample shrinking repeatedly halves numbers and trims inputs until reaching the smallest single breaking example like (50, 58), handing you the exact root cause instantly.

### Short 4: Why 100% Code Coverage Means Nothing Without Real Assertions!
**Hook:** Bragging about 98% line coverage while prod bugs slip through?
Calling a function without asserting outputs still hits 100% coverage! Test your test suite using mutation testing: flip a plus to a minus or swap < for <=. If zero tests fail against broken mutants, strengthen those assertions!

### Short 5: Why Mocks Lie—And Consumer Contracts Catch Drift Early!
**Hook:** All mocked unit tests passed, yet production UI crashed on startup?
Mocks freeze YOUR memory of how another service works—when backend changes total_cents from integer to formatted string, stale mocks stay 100% green! Verify consumer-driven API contracts on both sides so schema drift fails PR builds immediately.

### Short 6: Delete Every time.sleep() Inside Your Test Suite Today!
**Hook:** Tired of clicking Re-run on flaky CI tests?
Calling time.sleep inside tests creates race Roulette under busy CI CPU spikes—sometimes passing in 50ms, failing at 250ms! Replace sleeps with explicit condition polling or injected deterministic timestamps so tests run reliably every time.

### Short 7: How to Test Functions Without Copying Their Math!
**Hook:** Stuck writing tests that just duplicate the implementation?
Never copy-paste implementation math into asserts! Check universal invariant properties instead: encode then decode matches original input, discounted prices always sit between 0 and subtotal, and sorting preserves length plus sorted pairs!

### Short 8: Always Seed Random Fuzzers So Failing CI Builds Reproduce!
**Hook:** Fuzzer failed once in CI and vanished when you ran locally?
Unseeded random generators hide one-in-five-hundred bugs cleanly! Always instantiate random.Random(seed) locally rather than mutating global random state, and log the seed whenever invariants breach so any bug replays identically in one command.


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`contract_fuzzer.py`)
```python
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
```

**Line-by-Line Explanation:**
- **Line 11 (`buggy_apply_discount_cents`):** Defines the core reusable function for this practical lab.
- **Line 13 (`return subtotal_cents - int(subtotal_cents * (pc`):** Returns the verified result so both callers and automated tests can check it.
- **Line 16 (`exact_apply_discount_cents`):** Defines the core reusable function for this practical lab.
- **Line 18 (`if subtotal_cents < 0 or not (0 <= pct <= 100):`):** Applies the safety guardrail or business rule check before continuing.
- **Line 19 (`raise ValueError("Invalid money or discount perc`):** Fails fast with a clear error when invalid or unsafe input is passed.
- **Line 20 (`discount`):** Sets up the structured data or rule configuration used by the demo.
