# Java 01: How Java Compiles and Runs (JDK, JVM, Bytecode, and Your First Tested Program)

> **Academy Category #4:** Programming languages | **YouTube Category:** Education (`27`) | **Level:** Level 1-2 (Beginner)


> **Channel:** https://www.youtube.com/@TechThrillMatrix  
> **Track:** Java Fundamentals -> Production Engineering  
> **Verified Toolchain:** Oracle JDK `25.0.3` LTS (`javac 25.0.3`, `java 25.0.3`, `javap 25.0.3`) — works identically on JDK 21+ LTS.

## 1. Learning Objectives
By the end of this lesson, you will be able to:
1. Explain the real difference between the **JDK** (compiler and developer tools) and the **JVM** (bytecode execution engine).
2. Write, compile, inspect bytecode with `javap -c`, and execute `Main.java` from the terminal so you understand what your IDE does behind the scenes.
3. Pass runtime CLI arguments (`String[] args`), verify behavior with an automated test (`MainTest.java`), and fix the three most common beginner compilation errors.
4. Decide honestly when Java is the right architectural choice—and when Python, Go, or a shell script is better.

## 2. Prerequisites
- Terminal access (PowerShell, macOS Terminal, or Linux Bash).
- JDK 21 LTS or newer installed (verified here on JDK `25.0.3`).
- Zero prior programming experience required.

## 3. Internal Architecture: Source -> Bytecode -> Native Machine Code
When you run a Python or Bash script, an interpreter reads your source code directly. Java splits that journey into two clean stages:
1. **Compile Time (`javac Main.java`)**: `javac` checks syntax and types strictly, then emits `Main.class` containing platform-neutral **JVM bytecode**.
2. **Runtime (`java Main`)**: The JVM ClassLoader loads `Main.class`, verifies bytecode safety, interprets hot paths, and uses the **JIT (Just-In-Time) compiler** to compile frequently called methods straight into native CPU instructions.

```text
Main.java (Human source)
   └── javac Main.java ──▶ Main.class (Portable JVM bytecode)
                              └── java Main ──▶ ClassLoader -> Bytecode Verifier -> Interpreter + JIT -> CPU
```

## 4. Technology Selection & Decision Matrix
Not every automation or backend task belongs in Java. Choose based on workload and team constraints:

| Criterion | Java (JDK 21/25) | Python 3.11+ | Go | Shell / PowerShell |
|---|---|---|---|---|
| **Startup & footprint** | Moderate (~30–100 ms, higher RAM unless GraalVM native) | Fast (~20 ms) | Very fast (<5 ms, single binary) | Instant |
| **Type safety & refactoring** | Strong static typing at compile time | Dynamic (optional type hints) | Strong static typing | Weak / untyped |
| **Ecosystem strength** | Enterprise backends, Spring Boot, Kafka, banking/high-concurrency | AI/ML, scripting, data pipelines, automation | Cloud-native CLIs, proxies, Kubernetes controllers | OS glue & CI scripts |
| **Best fit** | Long-lived APIs, financial systems, high-throughput services | Rapid AI agents, data workflows, glue automation | Lightweight microservices & infra tools | 5–30 line OS tasks |
| **Avoid when** | One-off 15-line file-renaming scripts or tiny cold-start tools | Multi-team massive enterprise monorepos without strict typing | Heavy enterprise ORM/Spring ecosystems | Complex business logic |

**Conditional recommendation:** Pick **Java** when long-term maintainability, strict compile-time contracts, JVM observability, and multi-year team scaling matter more than tiny memory footprint. Pick **Python** for AI/automation glue, or **Go** for minimal container CLIs.

## 5. Runnable Code & Real Verified Output

### Compile & Run
```sh
javac Main.java MainTest.java
java Main
java Main Developer
java MainTest
javap -c Main
```

### Actual Verified Output (JDK 25.0.3)
```text
$ java Main
Hello, TechThrillMatrix!
JVM Vendor: Oracle Corporation
Java Version: 25.0.3

$ java Main Developer
Hello, Developer!
JVM Vendor: Oracle Corporation
Java Version: 25.0.3

$ java MainTest
MainTest PASSED
```

Inspecting `Main.class` with `javap -c Main` (the official JDK class-file disassembler, where `-c` prints disassembled bytecode instructions) reveals real JVM instructions:
```text
Compiled from "Main.java"
public class Main {
  public static void main(java.lang.String[]);
    Code:
         0: aload_0
         1: arraylength
         2: ifle          11
         5: aload_0
         6: iconst_0
         7: aaload
         8: goto          13
        11: ldc           #7                  // String TechThrillMatrix
        13: astore_1
        14: getstatic     #9                  // Field java/lang/System.out:Ljava/io/PrintStream;
        17: aload_1
        18: invokedynamic #15,  0             // InvokeDynamic #0:makeConcatWithConstants:(Ljava/lang/String;)Ljava/lang/String;
        23: invokevirtual #19                 // Method java/io/PrintStream.println:(Ljava/lang/String;)V
```

## 6. Common Mistakes & Troubleshooting
1. **`javac: command not found`**: You installed a JRE (runtime only) or `JAVA_HOME/bin` is not on your `PATH`. Fix: install a full JDK and add `bin` to `PATH`.
2. **`error: class Main is public, should be declared in a file named Main.java`**: In Java, a `public class` name must match the filename case-for-case.
3. **`java Main.class` -> `Could not find or load main class Main.class`**: `java` expects the **class name** (`java Main`), not the `.class` filename.

## 7. Exercises & Worked Solutions
- **Exercise 1:** Modify `Main.java` so if two arguments are passed (`java Main Developer Architect`), it prints `"Hello, Developer (Architect)!"`.
  - **Solution:** Check `String role = args.length > 1 ? " (" + args[1] + ")" : "";` and print `"Hello, " + learner + role + "!"`.
- **Exercise 2:** Remove the semicolon after `System.out.println(...)`, run `javac Main.java`, read the exact compiler line number and caret (`^`), then restore it.
  - **Solution:** `javac` pinpoints the exact line and token where parsing failed (`';' expected`), proving why static compilation catches syntax errors before production deployment.

## 8. Interview Questions
1. **What is the difference between `javac` and `java`?** `javac` compiles `.java` source code into `.class` bytecode; `java` launches the JVM to load, verify, and execute that bytecode.
2. **Why is `main` declared `public static void`?** `public` lets the JVM invoke it from outside the class; `static` allows execution without instantiating `Main`; `void` returns no value to the JVM launcher.
3. **Why does Java still use bytecode instead of compiling straight to x86?** Bytecode gives "compile once, run anywhere" portability across OS/CPU architectures while letting the runtime JIT optimize for the exact host CPU.

## 9. Official References
- Oracle Java Tutorials (`dev.java`): https://dev.java/learn/
- Java SE 25 Documentation: https://docs.oracle.com/en/java/javase/25/
- `javap` Command Reference: https://docs.oracle.com/en/java/javase/25/docs/specs/man/javap.html

## Official References
- https://dev.java/learn/
- https://openjdk.org/jeps/0
- https://docs.oracle.com/en/java/javase/21/docs/specs/man/javap.html

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*
