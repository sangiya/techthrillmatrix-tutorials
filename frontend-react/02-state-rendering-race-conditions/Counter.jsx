import { useState } from "react";

export default function Counter() {
  const [count, setCount] = useState(0);

  function addTwo() {
    setCount((old) => old + 1);
    setCount((old) => old + 1);
  }

  return <button onClick={addTwo}>Pizzas: {count}</button>;
}
