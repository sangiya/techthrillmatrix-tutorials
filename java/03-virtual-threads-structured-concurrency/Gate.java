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
