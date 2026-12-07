# Spring Boot IoC DI, @Transactional Proxies & RFC 7807 Errors

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Academy Category #7:** Backend and full stack | **YouTube Category:** Education (`27`)  
**Level:** Level 4-6 (Intermediate -> Production) | **Prerequisites:** [`java/03-virtual-threads-structured-concurrency`](../../java/03-virtual-threads-structured-concurrency/README.md)

## Learning Objectives
- Constructor Injection, Why Self-Invocation Skips Rollbacks & REST Contracts

## Everyday Intuition (Level 0-2 Beginner Entry)
One hidden Spring Boot proxy bug corrupts real financial ledgers even when annotations look flawless: placing @Transactional on a helper method and calling it internally via this-dot-methodName! Why does Spring commit partial garbage instead of rolling back? Because AOP transaction wrappers intercept ONLY external proxy calls! Today inside spring_arch_lab.py, we build a constructor-injection IoC container with cycle checks, simulate Spring's AOP transaction proxy trap, and standardize REST errors using RFC 7807 ProblemDetail.

## Internal Architecture & Flow (Level 3-4)
- **1. Controller + @RestControllerAdvice**: Validates DTOs & converts errors to RFC 7807 ProblemDetail
- **2. Spring AOP Transaction Proxy**: Wraps external callers with DB begin / commit / rollback
- **3. Constructor-Injected Services**: Immutable final deps; fail-fast startup cycle checks
- **4. Repository / JdbcClient Layer**: Shares bound connection via ThreadLocal / TransactionSynchronization
- **Controller -> TxProxy**: Starts TX -> invokes target -> clean ROLLBACK
- **this.innerMethod() Call**: Bypasses TxProxy completely -> LEAKS PARTIAL ROW!
- **Keep HTTP Calls Outside TX**: Call Stripe/S3 BEFORE or AFTER short 5ms DB transactions
- **Set rollbackFor Explicitly**: @Transactional(rollbackFor = Exception.class) prevents partial commits
- **Use readOnly = true**: Skips Hibernate dirty checking on read endpoints for speed
- **type + status + title**: Machine-readable error classification URI
- **detail + instance**: Safe user message + failing endpoint correlation
- **Outer TX Holds Conn #1**: Suspends briefly awaiting inner audit write
- **REQUIRES_NEW Needs Conn #2**: Deadlocks 100% if HikariCP pool sits saturated by outer TXs!
- **Safer Alternative**: Separate sequential TXs or TransactionalEventListener AFTER_COMMIT
- **spring.threads.virtual.enabled=true**: Handles MVC requests on lightweight VTs
- **Replace synchronized + socket I/O**: Use ReentrantLock (or JDK 24+) cleanly

## When to Use vs. When to Avoid (Trade-off Matrix)
| Layer | Recommended Standard | Common Mistake |
| --- | --- | --- |
| Bean Wiring | Single constructor (final fields) | Field @Autowired hiding cycles & bloat |
| Transactions | Separate collaborator bean + short TX | this.helper() self-call or HTTP inside TX |
| Error Responses | RFC 7807 ProblemDetail via Advice | Ad-hoc Map<String,String> or stacktrace leaks |

## Runnable Source Files & Verification Command
- **Source & Tests:** `spring_arch_lab.py`, `test_spring_arch_lab.py`
```bash
python -m unittest discover -s . -p "test_*.py" -v
```

### Observed Output Snapshot
```text
$ python -m unittest test_spring_arch_lab.TestSpringArchLab.test_ioc_constructor_cycle_detection -v
test_ioc_constructor_cycle_detection ... ok (catches 'a -> b -> a')
```

## Common Mistakes & Production Fix
### Replace Field @Autowired With Immutable Constructor DI
**Problematic Pattern:**
```text
@Autowired private LedgerDb db;
// Hard to unit test without full Spring container; hides cycles!
```
**Production-Safe Pattern:**
```text
private final LedgerDb db;
public OrderService(LedgerDb db) { this.db = db; }
```

## Practical Exercises & Worked Solutions
1. **Exercise 1 (Failure Reproduction):** Modify the test suite or simulate an edge case in `spring_arch_lab.py` to verify the unsafe baseline fails loudly.
   - *Worked Solution:* Re-run the isolated test command above and confirm the assertion catches the invalid state transition.
2. **Exercise 2 (Boundary Extension):** Add a new synthetic boundary test case inside `test_spring_arch_lab.py` validating your fix remains deterministic across retries.
   - *Worked Solution:* Follow the pattern verified in the existing test class and confirm 100% pass rate with zero shared state.

## Interview Questions & Worked Answers
1. **Q:** Why does the naive implementation fail in production, and how does Spring Boot IoC DI, @Transactional Proxies & RFC 7807 Errors fix it?
   - **A:** Validate untrusted boundary data explicitly with aggregate errors and strict type guards (e.g., rejecting isinstance(True, int)) instead of trusting runtime type annotations.
2. **Q:** When should you choose an alternative approach instead of this pattern?
   - **A:** Evaluate complexity, operational overhead, latency/throughput limits, and team tooling before introducing extra infrastructure; keep simple tested boundaries unless requirements justify more.

## Key Takeaways
- Mastered practical tradeoffs and tested patterns for Spring Boot IoC DI, @Transactional Proxies & RFC 7807 Errors.

## Course Navigation
- **Prerequisites:** [`java/03-virtual-threads-structured-concurrency`](../../java/03-virtual-threads-structured-concurrency/README.md)
- **Next Lesson:** [`python/02-pydantic-type-safe-apis`](../../python/02-pydantic-type-safe-apis/README.md)
- **Full Academy Index:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*

## Official References
- https://docs.spring.io/spring-framework/reference/core/beans.html
- https://docs.spring.io/spring-framework/reference/data-access/transaction.html
- https://spring.io/guides
