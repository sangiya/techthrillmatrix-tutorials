public record Sale(String item, int price, boolean paid) {
    public Sale {
        if (price < 0) {
            throw new IllegalArgumentException("Price below 0");
        }
    }
}
