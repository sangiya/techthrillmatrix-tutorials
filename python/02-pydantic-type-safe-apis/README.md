# Type-Safe Python Data Pipelines: Boundary Contracts, Bool Traps & Structured Errors

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Academy Category #4:** Programming languages | **YouTube Category:** Education (`27`)  
**Level:** Level 3-4 (Intermediate) | **Prerequisites:** [`python/01-async-asyncio-concurrency`](../../python/01-async-asyncio-concurrency/README.md)

## Learning Objectives
- Type hints alone never validate incoming API payloads at runtime
- Block Python's sneaky bool-is-an-int trap on quantities
- Report all invalid fields together instead of failing on field #1

## Everyday Intuition (Level 0-2 Beginner Entry)
Write def charge(qty: int, currency: str) in Python and hand it JSON where qty is True and currency is missing—Python lets it pass right through until deep business logic crashes with an ugly KeyError or silent math bug! Type annotations only guide static linters, NOT untrusted network JSON! Today we build strict runtime boundary contracts in Python, expose why isinstance(True, int) quietly evaluates True, reject mass-assignment extra fields, and aggregate every field error into one clean response.

## Internal Architecture & Flow (Level 3-4)
- **Untrusted JSON Dict**: Whitespace, Unknowns, Bad Types
- **parse_order_payload()**: Strict Coercion + Error List
- **Immutable OrderContract**: Normalized USD / Positive Ints
- **Read event_type Key**: invoice.paid | charge.refunded
- **Lookup Exact Parser**: O(1) Dispatch Table
- **Clear Schema Error**: Exact Field Path on 422
- **Stream 1 Line at a Time**: Constant O(1) Heap RAM
- **parse_order_payload()**: Validates Single Order Contract
- **Dead-Letter Invalid Rows**: Keep Valid Orders Moving

## When to Use vs. When to Avoid (Trade-off Matrix)
| Tool | Runtime Check? | Best Fit |
| --- | --- | --- |
| Pydantic v2 | Yes (Rust core) | FastAPI edges & OpenAPI schemas |
| Frozen Dataclass + Parser | Explicit boundary check | Zero-dependency core domain logic |
| TypedDict / mypy | Static lint only | Internal dict typing without coercion |

## Runnable Source Files & Verification Command
- **Source & Tests:** `schema_contracts.py`, `test_schema_contracts.py`
```bash
python -m unittest discover -s . -p "test_*.py" -v
```

### Observed Output Snapshot
```text
$ python schema_contracts.py
Valid contract total: 3998 USD
```

## Common Mistakes & Production Fix
### Guard Against Python's bool Subclass Trap
**Problematic Pattern:**
```text
if not isinstance(qty, int) or qty <= 0:
    raise ValueError('bad qty')  # True passes!
```
**Production-Safe Pattern:**
```text
if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
    errors.append({'field': 'qty', 'msg': 'must be positive integer'})
```

## Practical Exercises & Worked Solutions
1. **Exercise 1 (Failure Reproduction):** Modify the test suite or simulate an edge case in `schema_contracts.py` to verify the unsafe baseline fails loudly.
   - *Worked Solution:* Re-run the isolated test command above and confirm the assertion catches the invalid state transition.
2. **Exercise 2 (Boundary Extension):** Add a new synthetic boundary test case inside `test_schema_contracts.py` validating your fix remains deterministic across retries.
   - *Worked Solution:* Follow the pattern verified in the existing test class and confirm 100% pass rate with zero shared state.

## Interview Questions & Worked Answers
1. **Q:** Why does the naive implementation fail in production, and how does Type-Safe Python Data Pipelines: Boundary Contracts, Bool Traps & Structured Errors fix it?
   - **A:** Validate untrusted boundary data explicitly with aggregate errors and strict type guards (e.g., rejecting isinstance(True, int)) instead of trusting runtime type annotations.
2. **Q:** When should you choose an alternative approach instead of this pattern?
   - **A:** Evaluate complexity, operational overhead, latency/throughput limits, and team tooling before introducing extra infrastructure; keep simple tested boundaries unless requirements justify more.

## Key Takeaways
- Mastered practical tradeoffs and tested patterns for Type-Safe Python Data Pipelines: Boundary Contracts, Bool Traps & Structured Errors.

## Course Navigation
- **Prerequisites:** [`python/01-async-asyncio-concurrency`](../../python/01-async-asyncio-concurrency/README.md)
- **Next Lesson:** [`frontend-react/01-state-rendering-race-conditions`](../../frontend-react/01-state-rendering-race-conditions/README.md)
- **Full Academy Index:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*

## Official References
- https://docs.python.org/3/library/dataclasses.html
- https://docs.python.org/3/library/typing.html
- https://docs.pydantic.dev/latest/
