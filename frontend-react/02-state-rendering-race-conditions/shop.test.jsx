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
