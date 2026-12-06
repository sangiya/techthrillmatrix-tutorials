import java.time.Duration;
import java.time.Instant;
import java.util.concurrent.Executors;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.locks.ReentrantLock;

public class VirtualThreadBenchmark {
    private static final ReentrantLock SAFE_LOCK = new ReentrantLock();
    private static int guardedUpdates = 0;

    public static long runFixedPlatformPool(int taskCount, int poolSize, long sleepMs) throws Exception {
        Instant start = Instant.now();
        AtomicInteger done = new AtomicInteger();
        try (var pool = Executors.newFixedThreadPool(poolSize)) {
            for (int i = 0; i < taskCount; i++) {
                pool.submit(() -> {
                    try {
                        Thread.sleep(sleepMs);
                        done.incrementAndGet();
                    } catch (InterruptedException e) {
                        Thread.currentThread().interrupt();
                    }
                });
            }
        }
        if (done.get() != taskCount) {
            throw new IllegalStateException("Platform tasks incomplete: " + done.get());
        }
        return Duration.between(start, Instant.now()).toMillis();
    }

    public static long runVirtualThreads(int taskCount, long sleepMs) throws Exception {
        Instant start = Instant.now();
        AtomicInteger done = new AtomicInteger();
        try (var vexec = Executors.newVirtualThreadPerTaskExecutor()) {
            for (int i = 0; i < taskCount; i++) {
                vexec.submit(() -> {
                    try {
                        Thread.sleep(sleepMs);
                        SAFE_LOCK.lock();
                        try {
                            guardedUpdates++;
                        } finally {
                            SAFE_LOCK.unlock();
                        }
                        done.incrementAndGet();
                    } catch (InterruptedException e) {
                        Thread.currentThread().interrupt();
                    }
                });
            }
        }
        if (done.get() != taskCount) {
            throw new IllegalStateException("Virtual tasks incomplete: " + done.get());
        }
        return Duration.between(start, Instant.now()).toMillis();
    }

    public static int getGuardedUpdates() {
        return guardedUpdates;
    }

    public static void main(String[] args) throws Exception {
        long platformMs = runFixedPlatformPool(120, 8, 30);
        long virtualMs = runVirtualThreads(120, 30);
        System.out.println("Platform(8) 120x30ms I/O: " + platformMs + "ms");
        System.out.println("VirtualThreads 120x30ms I/O: " + virtualMs + "ms (updates=" + guardedUpdates + ")");
    }
}
