# Type-Safe Python Data Pipelines: Boundary Contracts, Bool Traps & Structured Errors — Full Instructor Narration & Production Script

- **Lesson ID:** `python-02-pydantic-type-safe-apis`
- **Academy Category #4:** Programming languages (YouTube Category: `Education` / `27`)
- **Level:** Level 3-4 (Intermediate)
- **Prerequisites:** python/02-async-asyncio-concurrency

## Long Tutorial Spoken Script

### 00:00 Why Python Type Hints Do Nothing at Runtime on Incoming JSON
Write def charge(qty: int, currency: str) in Python and hand it JSON where qty is True and currency is missing—Python lets it pass right through until deep business logic crashes with an ugly KeyError or silent math bug! Type annotations only guide static linters, NOT untrusted network JSON! Today we build strict runtime boundary contracts in Python, expose why isinstance(True, int) quietly evaluates True, reject mass-assignment extra fields, and aggregate every field error into one clean response.

### 00:50 Parse, Don't Sprinkle Defensive Checks Everywhere
Remember the golden API rule: Parse at the boundary, trust inside the core! Raw dictionaries scattered through ten functions force every helper to repeat defensive dict.get and None checks endlessly. Instead, funnel incoming untrusted JSON through ONE strict parser returning an immutable OrderContract dataclass! Once parse_order_payload returns cleanly, every downstream pricing and billing module receives guaranteed normalized currencies, positive integer quantities, and computed integer cents.

### 01:45 The Sneaky Python Trap: isinstance(True, int) Is True!
Pop quiz that surprises even senior Python developers: what does isinstance(True, int) return? True! Because bool inherits directly from int in Python, JSON true inside qty quietly acts as integer 1 during arithmetic! Look at schema_contracts.py line fifty-two: before accepting isinstance(qty, int), we explicitly reject isinstance(qty, bool) first so boolean values never sneak into financial quantities or cents!

### 02:35 Blocking Unexpected Mass-Assignment Fields Cleanly
Look at lines thirty-four through thirty-eight of schema_contracts.py! Why forbid extra unknown JSON keys like admin: True by default? Two huge security wins: first, strict schema checks catch caller typos like curreny instead of silently falling back to defaults! Second, rejecting extra fields at the boundary stops mass-assignment attacks cleanly! Notice we collect unexpected fields inside errors instead of returning early so callers see all issues simultaneously.

### 03:30 Collecting Every Nested Field Error in One API Pass
Nothing frustrates frontend developers more than validating field by field! Fix field one, resubmit, get error two, resubmit, get error three! Inspect lines fifty through sixty-two of schema_contracts.py: instead of raising on the first bad attribute, we iterate through every item, check sku, qty, and unit_cents independently, and raise ContractValidationError once at line sixty-four holding every broken path like items[0].qty and items[0].unit_cents!

### 04:20 Integer Cents vs Binary Float Rounding Bugs
Notice how OrderItem stores unit_cents as an exact integer instead of floating-point dollars! In IEEE 754 binary floats, 0.1 plus 0.2 evaluates to 0.30000000000000004! Across ten thousand invoices, binary floats leak pennies cleanly out of accounting reconciliations. Enforce integer cents or explicit Decimal types right inside your API contract so financial sums stay exact forever.

### 05:10 Pydantic v2 vs Dataclasses vs TypedDict Tradeoffs
Which validation tool belongs in your Python stack? For FastAPI REST services handling arbitrary untrusted HTTP JSON, Pydantic v2 compiles fast Rust core validation with OpenAPI schema generation built in. For internal domain objects, immutable frozen dataclasses give zero dependency overhead and razor speed. Keep TypedDict purely for static type-checking lightweight JSON shapes where zero runtime coercion is needed!

### 06:05 Verifying Normalization, Strictness & Error Aggregation
Look at test_schema_contracts.py: test_valid_order_parses_and_normalizes_currency confirms whitespace trims cleanly around order_id, lowercase usd normalizes to USD, and three items at 1500 cents sum cleanly to 4500. Meanwhile test_rejects_bool_injection passes empty order_id, unknown field admin, qty True, and unit_cents minus ten—asserting all five distinct errors return together in under one millisecond!

### 06:45 Strict Parsing vs Implicit Coercion Traps (Strings, Floats & Nulls)
Think twice before enabling loose type coercion everywhere across public APIs! In lax mode, some schema libraries silently coerce floating-point string 19.99 or float 19.9 into integer 19—quietly chopping ninety-nine cents off an order without raising any warning! Or worse, converting non-empty string 'false' into Python truthy True! Keep external money and boolean fields strictly typed with isinstance guards, coerce only safe whitespace trimming or uppercase ISO currency normalization, and reject ambiguous strings outright!

### 07:25 Discriminated Unions & Contract Versioning for Webhook APIs
What happens when one webhook endpoint receives ten distinct event shapes like invoice.paid, charge.refunded, and dispute.opened? Naive union scanning tries parsing EVERY schema linearly until one matches—producing awful confusing error messages when payloads fail! Switch to a literal discriminator field like event_type! Dispatch straight to the exact dedicated parser for invoice.paid in O(1) time, enforce explicit schema_version tags cleanly, and keep backward compatibility across API deployments without fragile if-else soup.

### 08:05 Redacting Secrets in Validation Error Logs & Hands-On Lab
Here is one critical security rule whenever returning validation error objects to logs and HTTP clients: NEVER echo raw invalid input values containing tokens, passwords, or credit card numbers straight inside exception messages! Notice how ContractValidationError returns ONLY the field path and rule description like must be a non-negative integer—never raw sensitive values! For your practice lab, extend parse_order_payload inside schema_contracts.py with an optional coupon_code field enforcing uppercase alphanumeric format plus length bounds, and verify invalid coupons appear cleanly inside aggregated 422 errors!

### 08:45 Validating Large JSON Streams Record-by-Record Without Memory Spikes
What happens when a batch integration uploads fifty thousand customer orders inside one massive JSON array instead of a single tiny HTTP payload? Loading the entire file into json.load and validating every element simultaneously spikes RAM cleanly or rejects the whole batch when record number forty thousand has one invalid currency code! Switch bulk ingestion pipelines to newline-delimited NDJSON streaming: read one line at a time, parse cleanly via parse_order_payload, write valid OrderContracts directly to Postgres batches, and route malformed records with their exact line numbers straight to a structured dead-letter queue for replay!

### 09:20 Golden Contract Regression Suites Between Backend & Frontend
Never rename an API key silently in backend code without checking downstream consumers! Store representative golden JSON request and response fixtures right alongside your unit tests, assert every sample payload passes parse_order_payload cleanly in CI, and treat breaking contract changes—removing required keys or tightening currency allowlists—as an explicit versioned endpoint bump rather than a surprise production crash at Friday midnight.

### 06:55 Summary & Type-Safe Python API Checklist
Keep these four habits across every Python backend: remember type hints aren't runtime guards; validate and normalize untrusted JSON once at the API boundary into frozen contracts; explicitly reject bool subclasses inside integer validators and use integer cents for money; and aggregate every field failure into a single clean 422 response!

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: The Weirdest Python Trap: isinstance(True, int) Is True!
**Hook:** Why JSON 'true' sneaks straight past your Python int validator!
Python surprise that breaks real APIs: run isinstance(True, int) and Python returns True because bool subclasses int! If your API checks isinstance(qty, int) before computing totals, JSON true quietly counts as qty 1! Always reject isinstance(val, bool) FIRST!

### Short 2: Python Type Hints Do NOTHING When APIs Run!
**Hook:** def pay(amount: int) happily accepts a string or None at runtime!
Beginners rely on Python type hints like amount: int thinking Python enforces them at runtime—WRONG! Passing raw request JSON lets strings, booleans, and None straight into business math until production crashes! Parse and validate payloads explicitly at API edges!

### Short 3: Why Your API Validation Should Collect ALL Errors at Once
**Hook:** Raising on the first invalid field wastes frontend dev time!
Stop raising ValueError on the very first missing field! Collecting every error across order_id, currency, and nested items[0].qty before raising one structured error array gives callers clean 422 feedback covering all broken fields in a single round-trip!

### Short 4: Block Unknown JSON Keys to Prevent Silent Typos & Mass Assignment!
**Hook:** Ignoring extra JSON keys hides client typos like 'curreny' forever!
Notice a subtle API bug: ignoring unexpected JSON fields means a typo like admin: True or discount_pct passes silently or overwrites model attributes! Set extra='forbid' or compare keys against allowed fields so typos fail loudly right away!

### Short 5: Stop Storing Prices as Python Floats! Use Integer Cents!
**Hook:** In Python, 0.1 + 0.2 == 0.30000000000000004!
Never store invoice prices in raw IEEE 754 floats! Try 0.1 + 0.2 in Python and get 0.30000000000000004! Across thousands of checkouts, binary floats drift off by pennies! Store exact integer cents or Decimal right inside your API data contracts!

### Short 6: Pydantic vs Dataclass vs TypedDict: Pick Right in 30 Seconds
**Hook:** Three Python typing tools with completely different jobs!
Confused between Pydantic, Dataclass, and TypedDict? Handling raw external HTTP JSON? Use Pydantic v2 for fast runtime validation and OpenAPI docs! Modeling internal immutable domain entities? Use frozen dataclasses! Only checking static dict keys? TypedDict adds zero runtime overhead!

### Short 7: Freeze Your Python Contracts With @dataclass(frozen=True)!
**Hook:** Mutating parsed request payloads mid-pipeline causes hidden bugs!
Ever debugged a function that secretly mutated a shared order dictionary halfway through billing? Decorate parsed boundary objects with @dataclass(frozen=True) and store tuples instead of lists—making accidental state mutation throw FrozenInstanceError instantly!

### Short 8: Normalize Whitespace & Currency Case Inside Your Boundary Parser!
**Hook:** Never scatter .strip().upper() across 20 files in your codebase!
Don't repeat .strip() and .upper() on currency codes across twenty billing helpers! Normalize strings ONCE inside parse_order_payload so lowercase ' usd ' becomes clean uppercase 'USD' cleanly before hitting business rules!


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`schema_contracts.py`)
```python
"""Strict boundary payload validation and structured error reporting without brittle dict indexing."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


ALLOWED_CURRENCIES = frozenset({"USD", "EUR", "INR", "GBP"})


class ContractValidationError(ValueError):
    def __init__(self, errors: list[dict[str, str]]) -> None:
        self.errors = errors
        super().__init__(f"Validation failed with {len(errors)} error(s): {errors}")


@dataclass(frozen=True)
class OrderItem:
    sku: str
    qty: int
    unit_cents: int


@dataclass(frozen=True)
class OrderContract:
    order_id: str
    currency: str
    items: tuple[OrderItem, ...]

    @property
    def total_cents(self) -> int:
        return sum(i.qty * i.unit_cents for i in self.items)


def parse_order_payload(raw: dict[str, Any], allow_extra: bool = False) -> OrderContract:
    """Validate incoming API JSON strictly at the boundary with aggregated field errors."""
    errors: list[dict[str, str]] = []
    if not allow_extra:
        unknown = sorted(set(raw.keys()) - {"order_id", "currency", "items"})
        if unknown:
            errors.append({"field": ",".join(unknown), "msg": "unexpected fields forbidden"})

    order_id = str(raw.get("order_id", "")).strip()
    if not order_id:
        errors.append({"field": "order_id", "msg": "must be a non-empty string"})

    currency = str(raw.get("currency", "")).strip().upper()
    if currency not in ALLOWED_CURRENCIES:
        errors.append({"field": "currency", "msg": f"must be one of {sorted(ALLOWED_CURRENCIES)}"})

    raw_items = raw.get("items")
    parsed_items: list[OrderItem] = []
    if not isinstance(raw_items, list) or not raw_items:
        errors.append({"field": "items", "msg": "must be a non-empty list"})
    else:
        for idx, item in enumerate(raw_items):
            if not isinstance(item, dict):
                errors.append({"field": f"items[{idx}]", "msg": "must be an object"})
                continue
            sku = str(item.get("sku", "")).strip()
            qty = item.get("qty")
            unit_cents = item.get("unit_cents")
            if not sku:
                errors.append({"field": f"items[{idx}].sku", "msg": "required non-empty string"})
            if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
                errors.append({"field": f"items[{idx}].qty", "msg": "must be a positive integer (bool rejected)"})
            if isinstance(unit_cents, bool) or not isinstance(unit_cents, int) or unit_cents < 0:
                errors.append({"field": f"items[{idx}].unit_cents", "msg": "must be a non-negative integer"})
            if not errors:
                parsed_items.append(OrderItem(sku=sku, qty=qty, unit_cents=unit_cents))

    if errors:
        raise ContractValidationError(errors)
    return OrderContract(order_id=order_id, currency=currency, items=tuple(parsed_items))


if __name__ == "__main__":
    valid = parse_order_payload({"order_id": "ord-91", "currency": "usd", "items": [{"sku": "K8S-01", "qty": 2, "unit_cents": 1999}]})
    print("Valid contract total:", valid.total_cents, valid.currency)
    try:
        parse_order_payload({"order_id": "", "currency": "XYZ", "items": [{"sku": "A", "qty": True, "unit_cents": -5}]})
    except ContractValidationError as exc:
        print("Aggregated errors:", exc.errors)
```

**Line-by-Line Explanation:**
- **Line 8 (`ALLOWED_CURRENCIES`):** Sets up the structured data or rule configuration used by the demo.
- **Line 12 (`__init__`):** Defines the core reusable function for this practical lab.
- **Line 13 (`self.errors`):** Sets up the structured data or rule configuration used by the demo.
- **Line 17 (`@dataclass(frozen`):** Sets up the structured data or rule configuration used by the demo.
- **Line 24 (`@dataclass(frozen`):** Sets up the structured data or rule configuration used by the demo.
- **Line 31 (`total_cents`):** Defines the core reusable function for this practical lab.

## 8. Interview Preparation Q&A (Beginner to Production)
1. **Q: How would you explain Python Engineering (Type-Safe Python Data Pipelines: Boundary Contracts, Bool Traps & Structured Errors) to a non-technical stakeholder in 30 seconds?**
   - **A:** Focus on the core real-world job it solves, the everyday analogy from Section 2, and why teams rely on it to prevent costly mistakes at scale.
2. **Q: What is the most common beginner mistake in Python Engineering, and how do you fix it?**
   - **A:** Common pitfall: Skipping validation, error handling, or clear boundaries in production. Production fix: Use explicit rules, automated tests, and step-by-step verification.
3. **Q: How do you prove your Python Engineering implementation works before deploying?**
   - **A:** Run the deterministic starter lab and automated unit tests on both the happy path and failure/edge cases.
