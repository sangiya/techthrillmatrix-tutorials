import java.util.List;

public class ReportTest {
    static void check(String name, boolean ok) {
        if (!ok) throw new AssertionError(name);
        System.out.println("OK " + name);
    }

    public static void main(String[] args) {
        var pen = new Sale("Pen", 20, true);
        var bag = new Sale("Bag", 90, false);
        var book = new Sale("Book", 50, true);
        var sales = List.of(pen, bag, book);

        check("total", Report.total(sales) == 70);
        check("best", Report.best(sales).get().equals(book));
        check("empty list", Report.best(List.of()).isEmpty());
        check("equal", pen.equals(new Sale("Pen", 20, true)));

        boolean refused = false;
        try {
            new Sale("Pen", -1, true);
        } catch (IllegalArgumentException error) {
            refused = true;
        }
        check("negative price", refused);
    }
}
