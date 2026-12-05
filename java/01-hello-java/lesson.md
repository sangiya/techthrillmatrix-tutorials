# Java 01: How Java Actually Compiles and Runs (Full Lecture Script & Shorts)

**Target Duration:** ~6.5 minutes core walkthrough (expandable to 15m with live exercise pause)  
**Speaking Pace:** ~140 words/minute  
**Design Family:** `code-craft`

---

## Full Spoken Instructor Narration

### [00:00] Hook & Real-World Problem
Most Java tutorials start by telling you to click "New Project" in a giant IDE, press a green play button, and magically "Hello World" appears on screen. The problem? The moment you deploy to a Linux server or a Docker container and hit `ClassNotFoundException` or `javac: command not found`, you have no idea what that green button was actually doing.

Today, we're skipping the IDE magic. In the next few minutes, we're going to write a clean Java program, compile it by hand, inspect the real JVM bytecode inside the `.class` file, pass runtime arguments, and even write a real automated test—all from a plain terminal.

### [00:45] JDK vs JVM — What Happens Under the Hood
Before we write a single line, let's clear up the single biggest interview question beginners get wrong: **JDK versus JVM**.

Think of the **JDK**—the Java Development Kit—as your full workshop. It gives you the compiler `javac`, the bytecode disassembler `javap`, packaging tools, and libraries. The **JVM**—the Java Virtual Machine—is the runtime engine that actually executes compiled bytecode.

When you run `java -version` and `javac -version` in your terminal, both should respond. Here we're running JDK 25 LTS. If `java` works but `javac` says "command not found", you either installed a runtime-only JRE or your `JAVA_HOME` `bin` folder isn't on your `PATH`.

### [01:40] Writing Main.java Line by Line
Let's look at `Main.java`. Every line here has a deliberate job:
First, `public class Main`. In Java, if a class is `public`, the filename must match it letter-for-letter: `Main.java`. Lowercase `main.java` will fail to compile.

Inside, we have `public static void main(String[] args)`. Why those four keywords?
- `public` means the JVM launcher outside our class is allowed to call it.
- `static` means the JVM can run `main` immediately without creating a `new Main()` object first.
- `void` means the method doesn't return a value to the caller.
- And `String[] args` is an array holding any command-line words you pass after the class name.

Inside `main`, we check `args.length > 0`. If someone passes a name, we greet them; otherwise we default to `"TechThrillMatrix"`. Then we print the greeting plus two live JVM properties: `java.vendor` and `java.version`.

### [02:55] Compile, Run, and Inspect Bytecode with javap
Now let's run `javac Main.java MainTest.java`. Notice nothing prints if everything succeeds—and that silence is good news! Look at the folder: `javac` created `Main.class` and `MainTest.class`.

Those `.class` files aren't readable English, and they aren't raw Windows or Linux machine code either. They hold **JVM bytecode**—portable binary instructions.

Let's run `java Main`. Notice carefully: we write `java Main`, **not** `java Main.class`. Adding `.class` tells the JVM to look for a package named `Main` with a class named `class`, which fails. Look at the actual output:
`Hello, TechThrillMatrix!`, `JVM Vendor: Oracle Corporation`, `Java Version: 25.0.3`.
Now pass an argument: `java Main Sangiya` -> `Hello, Sangiya!`.

And here's the cool part most beginner courses skip: run `javap -c Main`. You can actually see the compiled instructions: `aload_0` pushes the `args` array onto the stack, `arraylength` checks its length, `invokedynamic` concatenates the strings, and `invokevirtual` calls `PrintStream.println`. That bytecode runs anywhere a compatible JVM exists, while the **JIT compiler** turns hot paths into native CPU instructions at runtime.

### [04:20] Testing Your Code & Common Mistakes
Professional engineers don't stop at "it ran once on my laptop." In `MainTest.java`, we redirect `System.out` into an in-memory `ByteArrayOutputStream`, call `Main.main(new String[]{"Engineer"})`, and assert both `"Hello, Engineer!"` and `"Java Version:"` appear. Running `java MainTest` prints `MainTest PASSED`.

What are the three mistakes everyone hits on day one?
1. Naming the file `main.java` when the class is `public class Main`.
2. Running `java Main.class` instead of `java Main`.
3. Forgetting a semicolon—which `javac` immediately catches at compile time with an exact line number and caret before the code ever ships.

### [05:15] Should You Use Java for Everything?
Let's be honest as engineers: Java is fantastic for long-lived backend services, Spring Boot APIs, Kafka consumers, and high-concurrency financial systems where strict static typing saves teams from production bugs.

But if you just need a 15-line script to rename files or glue together a quick AI prompt? Python or a shell script is faster and lighter. Pick the right tool for the problem, not out of habit.

### [05:50] Exercise & Next Steps
Your turn: grab the code from the `techthrillmatrix-tutorials` GitHub repo linked below, modify `Main.java` to accept a second argument for a user's role, and update `MainTest.java` to verify it. In the next lesson, we'll dive into variables, records, and control flow. Subscribe to TechThrillMatrix and I'll see you there!

---

## 3 Standalone Shorts Scripts

### Short 1: JDK vs JVM in 45 Seconds
- **Hook:** "Still confusing JDK and JVM in interviews? Here's the 10-second mental model you'll never forget."
- **Script:** When you write `Main.java`, the JVM cannot read your code directly. First, the **JDK**—your developer toolkit—uses `javac` to compile `Main.java` into portable `Main.class` bytecode. Then the **JVM**—the runtime engine—loads that bytecode and turns it into native CPU instructions. Remember: JDK builds it (`javac`), JVM runs it (`java`). Save this for your next Java interview!

### Short 2: Why `java Main.class` Fails (Bytecode Trick)
- **Hook:** "Every Java beginner hits this exact error on day one—and here's why."
- **Script:** You just ran `javac Main.java` and saw `Main.class` appear. Naturally, you type `java Main.class`... and get `Could not find or load main class Main.class`. Why? Because the `java` command takes a **class name**, not a filename! Drop `.class`, run `java Main`, and boom—it works. Even better: run `javap -c Main` to peek straight inside the JVM bytecode instructions!

### Short 3: Should You Pick Java or Python in 2027?
- **Hook:** "Stop arguing Java vs Python—here is when senior engineers pick each one."
- **Script:** Building an AI agent prototype, data script, or quick automation? Pick **Python**—faster iteration and unmatched AI libraries. Building a high-concurrency payment API or multi-team microservice that has to survive five years in production? Pick **Java**—compile-time type safety and JVM performance win. Don't marry one language; match the tool to the workload.
