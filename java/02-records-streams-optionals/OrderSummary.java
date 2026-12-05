import java.util.List;
import java.util.Optional;

public class OrderSummary {
    public record Order(String id, String tier, double amountUsd, boolean paid) {
        public Order {
            if (amountUsd < 0) {
                throw new IllegalArgumentException("Amount cannot be negative: " + amountUsd);
            }
        }
    }

    public static double sumPaidByTier(List<Order> orders, String tier) {
        return orders.stream()
                .filter(Order::paid)
                .filter(o -> o.tier().equalsIgnoreCase(tier))
                .mapToDouble(Order::amountUsd)
                .sum();
    }

    public static Optional<Order> findHighestPaidOrder(List<Order> orders) {
        return orders.stream()
                .filter(Order::paid)
                .max((a, b) -> Double.compare(a.amountUsd(), b.amountUsd()));
    }

    public static void main(String[] args) {
        List<Order> sample = List.of(
                new Order("ORD-1", "PRO", 49.0, true),
                new Order("ORD-2", "FREE", 0.0, true),
                new Order("ORD-3", "PRO", 99.0, false),
                new Order("ORD-4", "PRO", 149.0, true)
        );
        double proRevenue = sumPaidByTier(sample, "PRO");
        String topOrder = findHighestPaidOrder(sample)
                .map(o -> o.id() + " ($" + o.amountUsd() + ")")
                .orElse("NONE");
        System.out.println("Paid PRO Revenue: $" + proRevenue);
        System.out.println("Top Paid Order: " + topOrder);
    }
}
