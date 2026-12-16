# Java 01: How Java Compiles and Runs (Full Lecture Script & Shorts)

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Target Pace:** ~140 words/minute

---

## Full Spoken Instructor Narration

### 1. Why Learn Java From the Terminal First
Most Java tutorials start by telling you to click "New Project" in a heavy IDE and press a green play button—without ever explaining what happens behind the scenes. The moment you deploy to a Linux server or Docker container and hit `ClassNotFoundException` or `javac: command not found`, that hidden setup leaves you stuck.

Today, we're going to understand every step clearly from the terminal. We will write `Main.java`, compile it with `javac`, inspect the real JVM bytecode using `javap -c`, pass runtime arguments, and verify everything with an automated test.

### 2. JDK vs JVM Architecture
Let's clear up the single biggest interview question beginners get wrong: **JDK versus JVM**.

Think of the **JDK**—the Java Development Kit—as your developer workshop. It gives you the `javac` compiler, the `javap` bytecode disassembler, packaging tools, and standard libraries. The **JVM**—the Java Virtual Machine—is the runtime engine that loads, verifies, and executes compiled bytecode.

When you run `java -version` and `javac -version`, both should respond. If `java` works but `javac` says "command not found", you either installed a runtime-only JRE or `JAVA_HOME/bin` is missing from your `PATH`.

### 3. Main.java Explained Line by Line
Look at `Main.java`. Every line has a deliberate job:
First, `public class Main`. In Java, a `public class` name must match the filename letter-for-letter: `Main.java`.

Inside, we declare `public static void main(String[] args)`:
- `public` allows the JVM launcher outside our class to call `main`.
- `static` lets the JVM call `main` without creating a `new Main()` instance first.
- `void` means the method returns no value.
- `String[] args` receives any command-line arguments you pass after the class name.

Inside `main`, we check `args.length > 0`. If someone passes a name—like `java Main Developer`—it greets them; otherwise it defaults to `"TechThrillMatrix"`, then prints `java.vendor` and `java.version`.

### 4. Inspecting Real Bytecode with `javap -c` & Running Tests
Run `javac Main.java MainTest.java`. Notice it creates `Main.class` and `MainTest.class` containing portable **JVM bytecode**.

Now run `java Main` (using the class name without `.class`). Look at the output: `Hello, TechThrillMatrix!`, `JVM Vendor: Oracle Corporation`, `Java Version: 25.0.3`. Pass an argument with `java Main Developer` and it prints `Hello, Developer!`.

Next, run `javap -c Main`. The `-c` flag tells the JDK's `javap` disassembler to print the real bytecode instructions inside `Main.class`: `aload_0` pushes `args`, `arraylength` checks its length, `invokedynamic` builds the greeting string, and `invokevirtual` calls `PrintStream.println`. Finally, running `java MainTest` runs our automated assertion and prints `MainTest PASSED`.

### 5. Common Mistakes & Fixes
1. Saving `public class Main` in lowercase `main.java`.
2. Running `java Main.class` instead of `java Main`.
3. Forgetting a semicolon—which `javac` catches immediately at compile time with the exact line number.

### 6. When to Choose Java vs Python or Go
Pick **Java** for long-lived enterprise APIs, Spring Boot services, and high-concurrency backends where compile-time type safety prevents production bugs. For quick AI scripts or 15-line OS automation, **Python** or a shell script is lighter and faster. Match the tool to the problem.

### 7. Summary & Practice Exercise
Try modifying `Main.java` to accept a second argument for the user's role, and update `MainTest.java` to verify it. Subscribe to TechThrillMatrix for the next Java lesson!

---

## 3 Standalone Shorts Scripts
1. **JDK vs JVM in 35 Seconds** (`java-01-short-1`)
2. **Why `java Main.class` Fails** (`java-01-short-2`)
3. **Java vs Python: When to Pick Which** (`java-01-short-3`)


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`Main.java`)
```java
public class Main {
    public static void main(String[] args) {
        String learner = args.length > 0 ? args[0] : "TechThrillMatrix";
        System.out.println("Hello, " + learner + "!");
        System.out.println("JVM Vendor: " + System.getProperty("java.vendor"));
        System.out.println("Java Version: " + System.getProperty("java.version"));
    }
}
```

**Line-by-Line Explanation:**
- **Line 3 (`String learner`):** Sets up the structured data or rule configuration used by the demo.
