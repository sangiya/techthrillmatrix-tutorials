import java.util.concurrent.Executors;

public class LoaderTest {
    static void check(String name, boolean ok) {
        if (!ok) throw new AssertionError(name);
        System.out.println("OK " + name);
    }

    public static void main(String[] args) throws Exception {
        check("text", Loader.load("Cart").equals("Cart ready"));
        check("virtual", Thread.startVirtualThread(() -> {}).isVirtual());

        long many = Many.run(Executors.newVirtualThreadPerTaskExecutor());
        check("1000 jobs, under 5 seconds", many < 5);

        long start = System.nanoTime();
        try (var jobs = Executors.newVirtualThreadPerTaskExecutor()) {
            for (int i = 0; i < 10; i++) jobs.submit(() -> Gate.ask("Sale"));
        }
        long time = (System.nanoTime() - start) / 1_000_000_000;
        check("gate: 10 jobs, 5 at a time", time >= 2);
    }
}
