# Spring Boot IoC DI, @Transactional Proxies & RFC 7807 Errors — Full Instructor Narration & Production Script

- **Lesson ID:** `spring-boot-01-di-transactions-rest-architecture`
- **Academy Category #7:** Backend and full stack (YouTube Category: `Education` / `27`)
- **Level:** Level 4-6 (Intermediate -> Production)
- **Prerequisites:** java/03-virtual-threads-structured-concurrency

## Long Tutorial Spoken Script

### 00:00 Why @Transactional Silently Fails to Roll Back in Enterprise Java
One hidden Spring Boot proxy bug corrupts real financial ledgers even when annotations look flawless: placing @Transactional on a helper method and calling it internally via this-dot-methodName! Why does Spring commit partial garbage instead of rolling back? Because AOP transaction wrappers intercept ONLY external proxy calls! Today inside spring_arch_lab.py, we build a constructor-injection IoC container with cycle checks, simulate Spring's AOP transaction proxy trap, and standardize REST errors using RFC 7807 ProblemDetail.

### 00:48 How Spring Boot Wires Beans, Proxies & Global REST Handlers
See how clean Spring layered architecture works under the hood before any controller runs. At startup, the IoC container resolves bean dependencies bottom-up via immutable constructors—detecting dependency cycles immediately instead of hiding them behind field injection! Around service beans annotated @Transactional, Spring generates a runtime CGLIB or JDK dynamic proxy wrapping calls with begin-commit-rollback semantics. At HTTP boundaries, RestControllerAdvice maps domain failures into RFC 7807 ProblemDetail JSON.

### 01:42 Why Constructor Injection Beats @Autowired Field Injection
Stop sprinkling field-level @Autowired annotations across services! Field injection hides bloated dependency graphs (making it easy for one class to quietly inject twelve repositories), blocks plain Java unit tests without spinning heavy Spring test contexts, and masks circular dependencies cleanly until runtime! Constructor injection keeps dependencies explicit and final, enables instant zero-Spring unit testing via new OrderService, and fails cleanly at boot on cycles.

### 02:38 Implementing IoC Resolution & Boot-Time Cycle Detection
Inspect IoCContainer inside spring_arch_lab.py. During startup resolution, we track the active creation call stack tuple. When service A needs B and B depends back on A, resolve raises BeanCurrentlyInCreationException printing the exact path a -> b -> a BEFORE a single HTTP request hits production! Valid dependency graphs cache singletons safely in memory so every consumer receives the same configured shared instance.

### 03:32 The Infamous @Transactional Self-Invocation Bypass Bug
Watch WHY self-invocation breaks @Transactional silently in Java! When an external REST controller holds an OrderService bean reference, Spring hands it the GENERATED TxProxy object—NOT raw OrderService! External calls pass through TxProxy, open a SQL transaction, and roll back cleanly on RuntimeException. However, once code runs INSIDE raw OrderService and calls self._write_then_fail directly via this, execution never crosses TxProxy—so your partial write commits directly and NEVER rolls back!

### 04:28 Comparing Bypassed Self-Calls vs Proxied Rollback & RFC 7807
Look at the live demo output from python spring_arch_lab.py. First, calling place_order_self_call_bug on raw OrderService writes ord-leaked-1 BEFORE throwing payment_declined—leaving ord-leaked-1 stuck committed permanently inside LedgerDb! Next, calling through TxProxy snapshots state before executing _write_then_fail, catches payment_declined, and rolls back cleanly so ord-rolled-back-2 never leaks! Finally, build_problem_detail formats a clean RFC 7807 422 payload.

### 05:24 Two More @Transactional Gotchas: Checked Exceptions & Slow HTTP I/O
Memorize two extra Spring Boot transaction subtleties right away. First, by default @Transactional rolls back ONLY on unchecked RuntimeException and Error—checked exceptions like IOException commit partial changes unless you declare rollbackFor equals Exception-class! Second, NEVER hold an open @Transactional database transaction around slow external Stripe or OpenAI HTTP calls—doing so starves HikariCP's precious ten-connection pool under minor partner slowdowns!

### 06:18 Automated Tests Proving Proxy Rollback, Cycle Checks & ProblemDetail
Inspect test_spring_arch_lab.py checking all three enterprise invariants cleanly in two milliseconds without booting an app server. First, test_ioc_constructor_cycle_detection asserts circular dependencies halt startup explicitly. Second, test_tx_proxy_rolls_back_whereas_bypass_leaks_partial_write verifies ord-bad leaks under direct calls whereas ord-clean rolls back to an empty list inside TxProxy. Third, test_rfc7807_problem_detail_shape checks RFC 7807 fields cleanly across 3 passing tests.

### 07:05 Spring Data & Transaction Boundary Decision Matrix
Use this Spring Boot design checklist across code reviews. Inject all dependencies exclusively through constructors—one constructor needs ZERO @Autowired in modern Spring! Place @Transactional strictly on public service methods called from external beans, split helper flows across focused classes when transaction boundaries differ, set readOnly true on queries, and return RFC 7807 ProblemDetail from RestControllerAdvice globally so every client parses unified API errors.

### 07:55 Top Spring Boot & Enterprise Java Interview Questions
Ace three high-frequency Senior Java Spring interviews cleanly. Question one: why does private @Transactional silently do nothing? Because CGLIB proxies cannot subclass/override private methods cleanly and external callers cannot invoke private targets via the proxy! Question two: what is the Open Session in View trap? Keeping JPA sessions bound during slow view JSON serialization pins DB connections unnecessarily—turn spring.jpa.open-in-view off in production! Question three: why Java 21 Virtual Threads shine in Spring? Unblocks MVC I/O scalability effortlessly.

### 08:42 Standardizing REST APIs With RFC 7807 ProblemDetail + Micrometer
Notice how Spring Boot 3 baked RFC 7807 ProblemDetail straight into framework exceptions! Returning consistent type URIs, human title, HTTP status, domain detail, and request instance URI stops mobile and React frontend teams from writing custom switch cases per endpoint—while automatic Micrometer trace IDs let clients paste one instance correlation ID into support tickets.

### 08:52 Transaction Propagation: REQUIRED vs REQUIRES_NEW Audit Pitfalls
Careful when sprinkling Propagation REQUIRES_NEW to force writing audit logs even when main orders fail! Inside Spring, REQUIRES_NEW suspends the outer active SQL transaction and borrows a SECOND concurrent database connection from HikariCP simultaneously! If fifty concurrent checkout threads each hold TWO pool connections under pool size fifty, threads deadlock forever waiting for self-owned pool slots—keep pool sizing wider or commit audit queues asynchronously via Outbox!

### 09:18 Never Expose JPA @Entity Classes Directly From REST Controllers
Never return Hibernate @Entity objects straight out of @RestController methods! Exposing entities leaks private columns accidentally if JSONignore slips, triggers Jackson bidirectional infinite loops across parent-child relations, or crashes cleanly with LazyInitializationException when open-in-view is turned off cleanly! Always project focused immutable Java Record response DTOs right inside your query layer.

### 09:42 Pairing Spring Boot 3.2+ Virtual Threads Cleanly Without Carrier Pinning
Finally, when toggling spring-threads-virtual-enabled true on Java 21 or 25, audit legacy synchronized driver locks inside JDBC pools and custom caches! Remember older synchronized blocks around socket calls pinned carrier OS threads prior to JDK 24 JEP 491—swapping synchronized hot blocks to ReentrantLock alongside modern HikariCP and Postgres drivers lets Spring MVC serve high-concurrency blocking REST flows effortlessly.

### 09:20 Hands-On Spring Architecture Challenge & Production Checklist
Extend spring_arch_lab.py in the tutorials repo as your next challenge: add checked-exception simulation onto TxProxy defaulting rollback strictly to RuntimeError/ValueError unless rollback_for includes checked exceptions, and verify partial commits versus full rollbacks with a passing unit test! Adopt constructor injection, split collaborating transactional beans cleanly, keep HTTP out of TXs, return RFC 7807 errors, and subscribe to TechThrillMatrix for more Java and cloud backend masterclasses.

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: The @Transactional Self-Invocation Bug That Corrupts Databases!
**Hook:** Why did @Transactional NOT roll back when your method threw an exception?
Calling this.saveChild() internally INSIDE the same Java service completely BYPASSES Spring's AOP transaction proxy! Partial writes commit permanently! Move transactional child steps into a separate injected Spring bean so calls pass through the proxy.

### Short 2: Stop Writing @Autowired on Fields in Spring Boot!
**Hook:** Still using @Autowired private Repository repo inside services?
Field injection hides bloated dependencies, blocks plain JUnit unit tests without booting Spring, and prevents final immutability! Put dependencies in ONE constructor instead—Spring auto-wires it without annotations AND catches cycles at boot!

### Short 3: Why Spring @Transactional Ignores Checked Exceptions by Default!
**Hook:** Method threw IOException and Spring STILL committed half the DB?
By default, Spring's @Transactional rolls back ONLY on unchecked RuntimeException and Error—checked exceptions COMMIT cleanly! Always add rollbackFor = Exception.class whenever checked exceptions can abort mid-transaction.

### Short 4: Never Call External HTTP APIs Inside @Transactional!
**Hook:** Why did ONE slow Stripe outage freeze your entire Spring app?
Putting an HTTP client call INSIDE @Transactional holds a scarce HikariCP database connection locked for seconds waiting on remote servers! Your DB pool hits zero fast and ALL traffic hangs! Call HTTP outside, then open short DB transactions.

### Short 5: Turn Off spring.jpa.open-in-view in Production!
**Hook:** Notice a startup WARN about open-in-view every single boot?
Spring Boot enables OSIV by default, holding database connections open all the way through slow Jackson JSON serialization—causing hidden N+1 queries and pool exhaustion! Set spring.jpa.open-in-view=false and load required DTOs inside services explicitly.

### Short 6: Return Standard RFC 7807 ProblemDetail Errors in Spring Boot!
**Hook:** Every microservice returning a slightly different JSON error object?
Stop inventing bespoke {error, msg, errCode} error payloads! Spring Boot 3 natively supports RFC 7807 ProblemDetail with standard type, title, status, detail, and instance keys—so frontend and mobile clients parse errors consistently everywhere.

### Short 7: Put @Transactional(readOnly = true) on Read Queries for Speed!
**Hook:** Doing heavy Hibernate read pages without readOnly=true?
Marking read endpoints @Transactional(readOnly = true) tells Hibernate to skip dirty-checking snapshots across loaded entities, signals databases cleanly, and supports automatic read-replica routing—cutting CPU and heap overhead instantly.

### Short 8: How Spring Catches Circular Bean Dependencies at Boot!
**Hook:** ServiceA injects ServiceB AND ServiceB injects ServiceA?
With constructor injection, Spring detects A -> B -> A cycles immediately on startup instead of failing silently later in traffic! Resolve cycles cleanly by extracting shared domain rules into a third service C or using application events.


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`spring_arch_lab.py`)
```python
"""Spring Boot Architecture Lab: Constructor IoC, @Transactional Proxy & ProblemDetail.

Zero external dependencies — runnable teaching lab for @TechThrillMatrix.
"""

from __future__ import annotations

from dataclasses import dataclass, field


class IoCContainer:
    """Constructor-injection container with cycle detection."""

    def __init__(self) -> None:
        self._factories: dict[str, tuple[tuple[str, ...], callable]] = {}
        self._singletons: dict[str, object] = {}

    def register(self, name: str, deps: tuple[str, ...], factory) -> None:
        self._factories[name] = (deps, factory)

    def resolve(self, name: str, stack: tuple[str, ...] = ()) -> object:
        if name in stack:
            cycle = " -> ".join([*stack, name])
            raise RuntimeError(f"BeanCurrentlyInCreationException: {cycle}")
        if name in self._singletons:
            return self._singletons[name]
        deps, factory = self._factories[name]
        resolved_deps = [self.resolve(d, (*stack, name)) for d in deps]
        instance = factory(*resolved_deps)
        self._singletons[name] = instance
        return instance


@dataclass
class LedgerDb:
    committed_rows: list[str] = field(default_factory=list)


class TxProxy:
    """Simulates Spring AOP @Transactional proxy wrapping only external calls."""

    def __init__(self, target, db: LedgerDb) -> None:
        self._target = target
        self._db = db

    def execute_in_tx(self, method_name: str, *args):
        snapshot = list(self._db.committed_rows)
        try:
            return getattr(self._target, method_name)(*args)
        except Exception:
            self._db.committed_rows = snapshot  # rollback
            raise


class OrderService:
    def __init__(self, db: LedgerDb, audit_svc=None) -> None:
        self.db = db
        self.audit_svc = audit_svc

    def place_order_self_call_bug(self, order_id: str) -> None:
        # Calling self._write_then_fail bypasses TxProxy (classic Spring @Transactional pitfall)
        self._write_then_fail(order_id)

    def _write_then_fail(self, order_id: str) -> None:
        self.db.committed_rows.append(order_id)
        raise ValueError("payment_declined")


def build_problem_detail(status: int, title: str, detail: str, instance: str) -> dict:
    return {
        "type": f"https://api.techthrill.dev/errors/{status}",
        "title": title,
        "status": status,
        "detail": detail,
        "instance": instance,
    }


if __name__ == "__main__":
    ioc = IoCContainer()
    ioc.register("db", (), LedgerDb)
    ioc.register("orderService", ("db",), lambda db: OrderService(db))
    db = ioc.resolve("db")
    svc = ioc.resolve("orderService")
    proxy = TxProxy(svc, db)

    # 1. Self-invocation inside non-proxied method misses rollback unless outer method is wrapped:
    svc_raw = OrderService(db)
    try:
        svc_raw.place_order_self_call_bug("ord-leaked-1")
    except ValueError:
        pass
    print("db_after_raw_self_call:", db.committed_rows)

    # 2. Calling through AOP TxProxy rolls back cleanly on RuntimeException:
    try:
        proxy.execute_in_tx("_write_then_fail", "ord-rolled-back-2")
    except ValueError:
        pass
    print("db_after_tx_proxy:", db.committed_rows)
    print("rfc7807_error:", build_problem_detail(422, "Unprocessable Entity", "payment_declined", "/orders/ord-rolled-back-2"))
```

**Line-by-Line Explanation:**
- **Line 14 (`__init__`):** Defines the core reusable function for this practical lab.
- **Line 15 (`self._factories: dict[str, tuple[tuple[str, ...], callable]]`):** Sets up the structured data or rule configuration used by the demo.
- **Line 16 (`self._singletons: dict[str, object]`):** Sets up the structured data or rule configuration used by the demo.
- **Line 18 (`register`):** Defines the core reusable function for this practical lab.
- **Line 19 (`self._factories[name]`):** Sets up the structured data or rule configuration used by the demo.
- **Line 21 (`resolve`):** Defines the core reusable function for this practical lab.
