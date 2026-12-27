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
