const pizzas = ["Margherita", "Marinara", "Mushroom"];

// a slow server: a short text needs more time
export function find(text) {
  const wait = text.length === 1 ? 900 : 200;
  const small = text.toLowerCase();
  const found = pizzas.filter(
    (p) => p.toLowerCase().startsWith(small));
  return new Promise((ok) => {
    setTimeout(() => ok(found), wait);
  });
}
