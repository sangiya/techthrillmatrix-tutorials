import java.util.Comparator;
import java.util.List;
import java.util.Optional;

public class Report {
    static int total(List<Sale> sales) {
        return sales.stream()
            .filter(Sale::paid)
            .mapToInt(Sale::price)
            .sum();
    }

    static List<String> items(List<Sale> sales) {
        return sales.stream()
            .filter(Sale::paid)
            .map(Sale::item)
            .toList();
    }

    static Optional<Sale> best(List<Sale> sales) {
        return sales.stream()
            .filter(Sale::paid)
            .max(Comparator.comparingInt(Sale::price));
    }

    public static void main(String[] args) {
        var sales = List.of(
            new Sale("Pen", 20, true),
            new Sale("Bag", 90, false),
            new Sale("Book", 50, true));

        String top = best(sales).map(Sale::item).orElse("None");
        System.out.println("Total: " + total(sales));
        System.out.println("Items: " + items(sales));
        System.out.println("Best: " + top);
    }
}
