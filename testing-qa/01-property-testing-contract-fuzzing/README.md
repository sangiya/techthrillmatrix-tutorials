# Property-Based Fuzzing, Counterexample Shrinking & API Contracts

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Academy Category #35:** Unit test automation for all languages | **YouTube Category:** Education (`27`)  
**Level:** Level 4-5 (Intermediate -> Advanced) | **Prerequisites:** [`sql/02-transactions-mvcc-deadlocks`](../../sql/02-transactions-mvcc-deadlocks/README.md)

## Learning Objectives
- Finding Hidden IEEE-754 Rounding Bugs & Schema Drift Automatically

## Everyday Intuition (Level 0-2 Beginner Entry)
Handpicked unit tests only verify the exact three inputs the author already thought of—letting subtle IEEE-754 floating-point truncation silently steal pennies on billing totals or letting an unannounced API field rename break mobile clients in production! Today inside contract_fuzzer.py, we build a seeded property-based fuzzer with automatic counterexample shrinking alongside strict consumer-driven API contract validation that catches type drift before code ever deploys.

## Internal Architecture & Flow (Level 3-4)
- **1. Unit Example Tests**: Fast verification of documented happy & edge scenarios
- **2. Seeded Property Fuzzer**: Tests universal invariants over 800+ reproducible trials
- **3. Counterexample Shrinker**: Minimizes (42100, 58) down cleanly to tiny (50, 58)
- **4. API Contract Validator**: Blocks missing required keys and silent type drift
- **Raw Fuzz Failure**: (38400 cents, 58%) — noisy random trigger
- **Binary Shrink Loop**: Halves while invariant stays broken
- **Minimal Pair (50, 58)**: Instant root-cause insight + permanent unit test
- **Weak Test (High Coverage)**: Calls function, asserts only response is not None
- **Mutated Code**: Flips < to <= or breaks math precision
- **Killed Mutant**: Property invariants & strict asserts catch the bug fast
- **sleep(0.2) Races**: Replace with explicit await/condition wait
- **Wall-Clock Time**: Inject explicit timestamps like now=1000
- **Shared Global State**: Isolate per-test fixtures & temp directories
- **Over-Mocked Coupling**: Verifies exact internal call counts -> breaks on safe refactor
- **In-Memory Contract Fake**: Preserves state semantics cleanly at 10us per test
- **Shared Adapter Test**: Runs identical suite against BOTH fake and real SQL container
- **Random Command Sequence**: [Add($20), Coupon(50%), Remove($20), Checkout]
- **Check Invariants Every Step**: Total >= 0 & Discount <= Subtotal at every transition
- **Shrink Breaking Sequence**: Eliminates harmless commands to tiny reproducer

## When to Use vs. When to Avoid (Trade-off Matrix)
| Test Type | Sweet Spot | Avoid Using For |
| --- | --- | --- |
| Property Fuzzing | Math, parsers, encoders, state machines | Slow network calls / external SaaS |
| Contract Testing | REST/gRPC/Kafka API schema stability | Internal private helper functions |
| Browser E2E | Critical login & checkout smoke journeys | Every validation edge permutation |

## Runnable Source Files & Verification Command
- **Source & Tests:** `contract_fuzzer.py`, `test_contract_fuzzer.py`
```bash
python -m unittest discover -s . -p "test_*.py" -v
```

### Observed Output Snapshot
```text
$ python contract_fuzzer.py
fuzz_buggy: (False, (50, 58))
fuzz_exact: (True, None)
```

## Common Mistakes & Production Fix
### Integer Basis-Point Math Defeats Float Truncation
**Problematic Pattern:**
```text
return subtotal_cents - int(subtotal_cents * (pct * 0.01))
# 50 * 0.58 -> 28.9999999 -> loses penny!
```
**Production-Safe Pattern:**
```text
discount = (subtotal_cents * pct) // 100
return subtotal_cents - discount
```

## Practical Exercises & Worked Solutions
1. **Exercise 1 (Failure Reproduction):** Modify the test suite or simulate an edge case in `contract_fuzzer.py` to verify the unsafe baseline fails loudly.
   - *Worked Solution:* Re-run the isolated test command above and confirm the assertion catches the invalid state transition.
2. **Exercise 2 (Boundary Extension):** Add a new synthetic boundary test case inside `test_contract_fuzzer.py` validating your fix remains deterministic across retries.
   - *Worked Solution:* Follow the pattern verified in the existing test class and confirm 100% pass rate with zero shared state.

## Interview Questions & Worked Answers
1. **Q:** Why does the naive implementation fail in production, and how does Property-Based Fuzzing, Counterexample Shrinking & API Contracts fix it?
   - **A:** Validate untrusted boundary data explicitly with aggregate errors and strict type guards (e.g., rejecting isinstance(True, int)) instead of trusting runtime type annotations.
2. **Q:** When should you choose an alternative approach instead of this pattern?
   - **A:** Evaluate complexity, operational overhead, latency/throughput limits, and team tooling before introducing extra infrastructure; keep simple tested boundaries unless requirements justify more.

## Key Takeaways
- Mastered practical tradeoffs and tested patterns for Property-Based Fuzzing, Counterexample Shrinking & API Contracts.

## Course Navigation
- **Prerequisites:** [`sql/02-transactions-mvcc-deadlocks`](../../sql/02-transactions-mvcc-deadlocks/README.md)
- **Next Lesson:** [`ai-agents/01-first-ai-agent-python`](../../ai-agents/01-first-ai-agent-python/README.md)
- **Full Academy Index:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*

## Official References
- https://docs.python.org/3/library/unittest.html
- https://hypothesis.readthedocs.io/en/latest/
