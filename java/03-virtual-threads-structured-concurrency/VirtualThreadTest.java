public class VirtualThreadTest {
    public static void main(String[] args) throws Exception {
        long platformMs = VirtualThreadBenchmark.runFixedPlatformPool(80, 8, 25);
        long virtualMs = VirtualThreadBenchmark.runVirtualThreads(80, 25);
        if (VirtualThreadBenchmark.getGuardedUpdates() != 80) {
            throw new AssertionError("Expected 80 guarded updates, got " + VirtualThreadBenchmark.getGuardedUpdates());
        }
        if (virtualMs >= platformMs) {
            throw new AssertionError("Expected Virtual Threads (" + virtualMs + "ms) faster than 8-thread pool (" + platformMs + "ms)");
        }
        System.out.println("VirtualThreadTest PASSED (platform=" + platformMs + "ms, virtual=" + virtualMs + "ms)");
    }
}
