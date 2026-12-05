import java.io.ByteArrayOutputStream;
import java.io.PrintStream;

public class MainTest {
    public static void main(String[] args) {
        PrintStream originalOut = System.out;
        ByteArrayOutputStream buffer = new ByteArrayOutputStream();
        try {
            System.setOut(new PrintStream(buffer));
            Main.main(new String[]{"Engineer"});
        } finally {
            System.setOut(originalOut);
        }

        String output = buffer.toString();
        if (!output.contains("Hello, Engineer!")) {
            throw new AssertionError("Expected greeting for Engineer, got: " + output);
        }
        if (!output.contains("Java Version:")) {
            throw new AssertionError("Expected Java Version line, got: " + output);
        }
        System.out.println("MainTest PASSED");
    }
}
