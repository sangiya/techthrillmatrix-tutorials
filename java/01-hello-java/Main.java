public class Main {
    public static void main(String[] args) {
        String learner = args.length > 0 ? args[0] : "TechThrillMatrix";
        System.out.println("Hello, " + learner + "!");
        System.out.println("JVM Vendor: " + System.getProperty("java.vendor"));
        System.out.println("Java Version: " + System.getProperty("java.version"));
    }
}
