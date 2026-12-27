# React State and useEffect: Fix a Search Bug

Build a pizza search with React, find a bug where an old answer wins, fix it, and test it.

## What you will learn

- Change state the right way
- Load data with useEffect
- Stop an old answer from winning
- Test a React component

## Setup

| Computer | Commands |
| --- | --- |
| Windows | `winget install -e --id OpenJS.NodeJS.LTS`<br>`npm create vite@latest shop -- --template react`<br>`cd shop`<br>`npm install`<br>`npm run dev` |
| macOS | `brew install node`<br>`npm create vite@latest shop -- --template react`<br>`cd shop`<br>`npm install`<br>`npm run dev` |
| Ubuntu | `sudo snap install node --classic`<br>`npm create vite@latest shop -- --template react`<br>`cd shop`<br>`npm install`<br>`npm run dev` |

Official pages: <https://react.dev/learn> and <https://vite.dev/guide/>

## Theory

- **State**: the memory of a component. When it changes, React draws the component again.
- Until React draws again, you see the old value. So write `setCount((old) => old + 1)`.
- **useEffect**: runs code after drawing. The list at the end says when to run it again.
- **Race condition**: two questions are on the way, and the old answer comes last.
- **Cleanup function**: the function that you return from `useEffect`. React runs it before the next effect.
- **key**: tells React which item is which. Use the id of the data.

## Code

`Counter.jsx`

```jsx
import { useState } from "react";

export default function Counter() {
  const [count, setCount] = useState(0);

  function addTwo() {
    setCount((old) => old + 1);
    setCount((old) => old + 1);
  }

  return <button onClick={addTwo}>Pizzas: {count}</button>;
}
```

One click adds two.

`api.js`

```javascript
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
```

Plays a slow server.

`SearchBug.jsx`

```jsx
import { useEffect, useState } from "react";
import { find } from "./api.js";

export default function SearchBug() {
  const [text, setText] = useState("");
  const [found, setFound] = useState([]);

  useEffect(() => {
    if (!text) return;
    find(text).then((list) => setFound(list));
  }, [text]);

  return (
    <>
      <input
        aria-label="Pizza"
        value={text}
        onChange={(e) => setText(e.target.value)}
      />
      <ul>
        {found.map((name) => <li key={name}>{name}</li>)}
      </ul>
    </>
  );
}
```

The search with the bug.

`Search.jsx`

```jsx
import { useEffect, useState } from "react";
import { find } from "./api.js";

export default function Search() {
  const [text, setText] = useState("");
  const [found, setFound] = useState([]);

  useEffect(() => {
    if (!text) return;
    let old = false;
    find(text).then((list) => {
      if (!old) setFound(list);
    });
    return () => { old = true; };
  }, [text]);

  return (
    <>
      <input
        aria-label="Pizza"
        value={text}
        onChange={(e) => setText(e.target.value)}
      />
      <ul>
        {found.map((name) => <li key={name}>{name}</li>)}
      </ul>
    </>
  );
}
```

The search with the fix.

`App.jsx`

```jsx
import Counter from "./Counter.jsx";
import Search from "./Search.jsx";

export default function App() {
  return (
    <main>
      <h1>Pizza shop</h1>
      <Counter />
      <Search />
    </main>
  );
}
```

The page.

`shop.test.jsx`

```jsx
// @vitest-environment jsdom
import {
  cleanup, render, screen,
} from "@testing-library/react";
import user from "@testing-library/user-event";
import { afterEach, expect, test } from "vitest";
import Counter from "./Counter.jsx";
import Search from "./Search.jsx";
import SearchBug from "./SearchBug.jsx";

const wait = (ms) => new Promise((ok) => setTimeout(ok, ms));
const names = () => screen.queryAllByRole("listitem")
  .map((item) => item.textContent);

afterEach(cleanup);

test("one click adds two", async () => {
  render(<Counter />);
  await user.click(screen.getByRole("button"));
  expect(screen.getByText("Pizzas: 2")).toBeTruthy();
});

test("the bug: the old answer wins", async () => {
  render(<SearchBug />);
  await user.type(screen.getByLabelText("Pizza"), "mu");
  await wait(1200);
  expect(names().length).toBe(3);
});

test("the fix: the last question wins", async () => {
  render(<Search />);
  await user.type(screen.getByLabelText("Pizza"), "mu");
  await wait(1200);
  expect(names()).toEqual(["Mushroom"]);
});
```

Three tests. One shows the bug, one shows the fix.

## Run it

```text
npm create vite@latest shop -- --template react
cd shop
npm install

In Windows PowerShell, write '--' with quotes, when the template is not used.
Copy the files of this lesson into the folder src.

npm run dev
```

## Test it

```text
npm install -D vitest jsdom
npm install -D @testing-library/react
npm install -D @testing-library/user-event
npx vitest run

Test Files  1 passed (1)
     Tests  3 passed (3)
```

## Common mistakes

- `setCount(count + 1)` two times adds only one.
- The position as key: items get mixed when you delete one.
- No cleanup function: an old answer can win.

## Practice

1. Add a button that sets the counter to zero.
2. Show the word Loading while you wait.
3. Say it when no pizza is found.

## Solutions

1. `<button onClick={() => setCount(0)}>Zero</button>`

2. `const [loading, setLoading] = useState(false);` Set it to true before `find` and to false after the answer. Show `{loading && <p>Loading...</p>}`.

3. `{found.length === 0 && <p>No pizza found</p>}`

## Interview questions

**What is a race condition?**
Two questions are on the way, and the old answer comes last. A cleanup function stops it.

**When does useEffect run?**
After drawing, and again when a value in the list at the end changes.

**Why does a list need a key?**
So that React knows which item is which.

## Next lesson

Kafka: send orders from one program to another.
