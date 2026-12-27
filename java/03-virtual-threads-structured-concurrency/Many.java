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
