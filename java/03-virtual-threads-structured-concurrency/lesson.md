# Java Virtual Threads

Run many waiting jobs at the same time. Use only what comes with Java 21 or newer.

## What you will learn

- Run waiting jobs at the same time
- Compare a thread pool with virtual threads
- Protect a database with a gate

## Setup

| Computer | Commands |
| --- | --- |
| Windows | `winget install -e --id EclipseAdoptium.Temurin.25.JDK`<br>`java --version` |
| macOS | `brew install --cask temurin@25`<br>`java --version` |
| Ubuntu | `sudo apt install openjdk-25-jdk`<br>`java --version` |

Official pages: <https://adoptium.net/> and <https://dev.java/learn/>

## Theory

**Virtual thread.** Think of a waiter. A normal thread stands in the kitchen and waits. A virtual thread goes away while it waits, and the waiter helps other tables.

**Why cheap.** The operating system manages normal threads, and each one needs a lot of memory. Java manages virtual threads. You can have thousands.

**Gate.** A `Semaphore` lets only a few jobs in at the same time. It protects a database.

**When they help.** When many jobs wait, for example for a website or a database. They do not help with heavy calculation.

## Code

`Loader.java`

```java
import java.util.concurrent.Executors;

public class Loader {
    static String load(String part) throws Exception {
        Thread.sleep(1000);
        return part + " ready";
    }

    static void page() throws Exception {
        var jobs = Executors.newVirtualThreadPerTaskExecutor();
        try (jobs) {
            var user = jobs.submit(() -> load("User"));
            var cart = jobs.submit(() -> load("Cart"));
            var news = jobs.submit(() -> load("News"));
            System.out.println(user.get());
            System.out.println(cart.get());
            System.out.println(news.get());
        }
    }

    public static void main(String[] args) throws Exception {
        long start = System.nanoTime();
        page();
        long time = (System.nanoTime() - start) / 1_000_000_000;
        System.out.println("Time: " + time + " second");
    }
}
```

`submit` starts a job and does not wait. `get` waits for the answer. At the end of `try`, Java waits for all jobs.

`Many.java`

```java
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

public class Many {
    static long run(ExecutorService jobs) {
        long start = System.nanoTime();
        try (jobs) {
            for (int i = 0; i < 1000; i++) {
                jobs.submit(() -> Loader.load("Job"));
            }
        }
        return (System.nanoTime() - start) / 1_000_000_000;
    }

    public static void main(String[] args) {
        var pool = Executors.newFixedThreadPool(100);
        System.out.println("100 threads: " + run(pool) + " seconds");
        var virtual = Executors.newVirtualThreadPerTaskExecutor();
        System.out.println("Virtual: " + run(virtual) + " second");
    }
}
```

The same 1000 jobs, first with 100 normal threads, then with virtual threads.

`Gate.java`

```java
import java.util.concurrent.Semaphore;

public class Gate {
    static final Semaphore gate = new Semaphore(5);

    static String ask(String question) throws Exception {
        gate.acquire();
        try {
            return Loader.load(question);
        } finally {
            gate.release();
        }
    }
}
```

`acquire` goes in, `release` goes out. `finally` runs also after an error.

## Run it

```text
$ javac Loader.java && java Loader
User ready
Cart ready
News ready
Time: 1 second

$ javac Many.java && java Many
100 threads: 10 seconds
Virtual: 1 second
```

## Test it

```text
$ javac LoaderTest.java && java LoaderTest
OK text
OK virtual
OK 1000 jobs, under 5 seconds
OK gate: 10 jobs, 5 at a time
```

## Common mistakes

- **`get` right after `submit`.** The next job starts late. Start all jobs first.
- **Virtual threads for calculation.** Use a normal pool, about one thread for each core.
- **A pool of virtual threads.** They are cheap. Make a new one for each job.
- **No limit.** 1000 jobs can be too many for a database. Use a `Semaphore`.
- **Java 21 to 23 and `synchronized`.** Waiting inside `synchronized` keeps the real thread busy. Java 24 and newer do not have this problem.

## Practice

1. Add a fourth part to the page. How long does it take?
2. Change the gate from 5 to 2. Run the test again.
3. Run 10,000 jobs with virtual threads.

## Solutions

1. Add `var ads = jobs.submit(() -> load("Ads"));` next to the other jobs, and print `ads.get()`. The time is still about one second.

2. `new Semaphore(2)`: ten jobs, two at a time, need five seconds.

3. Change 1000 to 10_000 in the loop. It still needs only a little more than one second on most computers.

## Interview questions

**What is the difference between a virtual thread and a platform thread?**
The operating system manages a platform thread. Java manages a virtual thread, and it needs very little memory.

**Are virtual threads faster?**
One job is not faster. Many waiting jobs finish sooner, because they wait together.

**Should you put virtual threads in a pool?**
No. Make one for each job. Use a `Semaphore` for a limit.

**When do they not help?**
With heavy calculation.

**What happens when a virtual thread waits?**
It leaves its real thread, and another virtual thread can use it.

## Next lesson

[SQL indexes](../../sql/02-indexes-explain-query-plan/lesson.md): make a slow question fast.

## Extra

`VirtualThreadBenchmark.java` and `VirtualThreadTest.java` are a longer example.
