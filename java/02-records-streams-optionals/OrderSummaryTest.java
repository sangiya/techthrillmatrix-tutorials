import java.util.List;

public class OrderSummaryTest {
    public static void main(String[] args) {
        List<OrderSummary.Order> orders = List.of(
                new OrderSummary.Order("O1", "PRO", 50.0, true),
                new OrderSummary.Order("O2", "PRO", 100.0, false),
                new OrderSummary.Order("O3", "PRO", 150.0, true),
                new OrderSummary.Order("O4", "TEAM", 300.0, true)
        );

        double proSum = OrderSummary.sumPaidByTier(orders, "PRO");
        if (Math.abs(proSum - 200.0) > 0.001) {
            throw new AssertionError("Expected 200.0, got " + proSum);
        }

        String topId = OrderSummary.findHighestPaidOrder(orders)
                .map(OrderSummary.Order::id)
                .orElse("MISSING");
        if (!"O4".equals(topId)) {
            throw new AssertionError("Expected O4, got " + topId);
        }

        boolean rejectedNegative = false;
        try {
            new OrderSummary.Order("BAD", "PRO", -10.0, true);
        } catch (IllegalArgumentException expected) {
            rejectedNegative = true;
        }
        if (!rejectedNegative) {
            throw new AssertionError("Compact constructor must reject negative amount");
        }
        System.out.println("OrderSummaryTest PASSED");
    }
}
