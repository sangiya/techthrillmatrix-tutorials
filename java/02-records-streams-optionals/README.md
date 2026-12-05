# Java Tutorial #2: Modern Java 21/25 Records, Streams & Optional

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Runtime:** Oracle JDK 25 LTS (`javac` / `java`)

## Objectives
- Replace mutable DTO boilerplate classes with immutable Java `record` types and compact validation constructors.
- Build declarative data pipelines using `Stream` (`filter`, `mapToDouble`, `sum`, `max`) without mutating shared lists.
- Handle missing values cleanly with `Optional` (`map`, `orElse`) instead of cascading `NullPointerException` bugs.
- Know when a plain `for` loop beats a `Stream` pipeline for readability, performance, or checked exceptions.

## Decision Matrix: When to Use Records & Streams
| Feature | Best Fit | Avoid When |
|---|---|---|
| `record` | Immutable DTOs, events, API responses | JPA entities requiring no-arg proxies or mutability |
| `Stream` | Filter/map/reduce transformations on collections | Tight low-allocation game loops or multi-variable breaks |
| `Optional` | Return type when absence is valid | Class fields, method parameters, or serialization schemas |

## Run & Verify
```bash
javac OrderSummary.java OrderSummaryTest.java
java OrderSummary
java OrderSummaryTest
```

## Verified Execution Output
```text
Paid PRO Revenue: $198.0
Top Paid Order: ORD-4 ($149.0)
OrderSummaryTest PASSED
```
