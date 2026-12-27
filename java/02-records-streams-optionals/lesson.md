# Java Records, Streams and Optional

Build a small sales report. Use only what comes with Java.

## What you will learn

- How a record stores data in one line
- How a stream filters, changes and adds data
- How Optional helps you with a missing answer

## Setup

Records need Java 16 or newer. These commands install Java 25.

| Computer | Command |
| --- | --- |
| Windows | `winget install -e --id EclipseAdoptium.Temurin.25.JDK` |
| macOS | `brew install --cask temurin@25` |
| Ubuntu | `sudo apt install openjdk-25-jdk` |

Close the terminal, open it again, and check:

```bash
java --version
code --install-extension vscjava.vscode-java-pack
```

Official pages: <https://adoptium.net/> and <https://dev.java/learn/>

## Theory

**Record.** Think of a shop receipt: item, price, paid or not. Nobody writes on it later. A record holds data, and its fields cannot be set again.

**Stream.** Think of a belt in a factory. Each station does one job: keep the paid sales, take the price, add everything. The list itself does not change.

**Optional.** A box with one thing inside, or an empty box. The person who uses your method sees that the answer can be missing.

## Code

`Sale.java`

```java
public record Sale(String item, int price, boolean paid) {
    public Sale {
        if (price < 0) {
            throw new IllegalArgumentException("Price below 0");
        }
    }
}
```

- The first line gives the name and the fields. Java writes the constructor, `equals`, `hashCode` and `toString`.
- `public Sale { ... }` runs each time you make a sale. It refuses a price below zero.

`Report.java`

```java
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
```

- **`filter`** keeps some items.
- **`map`** changes each item. `mapToInt` gives whole numbers, so `sum` works.
- **`toList`**, **`sum`** and **`max`** are last steps. They start the work.
- **`orElse`** gives a second choice for an empty box.

## Run it

```text
$ javac Report.java && java Report
Total: 70
Items: [Pen, Book]
Best: Book
```

In Windows PowerShell 5, run the two commands one after the other, because `&&` does not work there.

## Test it

```text
$ javac ReportTest.java && java ReportTest
OK total
OK best
OK empty list
OK equal
OK negative price
```

## Common mistakes

- **One stream, two times.** You get `IllegalStateException`. Make a new stream from the list.
- **`get()` without a check.** You get `NoSuchElementException` when the box is empty. Use `orElse`.
- **A list inside a record.** The list can still change. Copy it with `List.copyOf` in the constructor.
- **`==` for texts.** It compares objects. Use `equals`.

## Practice

1. Add up the prices of the sales that are not paid.
2. Print the paid items in big letters.
3. What does the report show for an empty list?

## Solutions

1. The answer is 90.

```java
sales.stream()
    .filter(sale -> !sale.paid())
    .mapToInt(Sale::price)
    .sum();
```

2. The answer is `[PEN, BOOK]`.

```java
sales.stream()
    .filter(Sale::paid)
    .map(Sale::item)
    .map(String::toUpperCase)
    .toList();
```

3. Total 0, Items `[]`, Best `None`.

## Interview questions

**What does Java write for you in a record?**
A constructor, one method to read each field, `equals`, `hashCode` and `toString`.

**What is the difference between `map` and `filter`?**
`filter` keeps some items. `map` changes each item.

**When does a stream start to work?**
At the last step, such as `sum` or `toList`. Before that, `filter` and `map` only make a plan.

**Can a record extend a class?**
No. It can implement interfaces.

**Is a record always safe from changes?**
Its fields cannot be set again. An object inside it, such as a list, can still change.

**Stream or `for` loop?**
Use a stream to filter, change and add. Use a loop when you must stop early or do many things in one step.

## Next lesson

[Virtual threads](../03-virtual-threads-structured-concurrency/lesson.md): run many waiting jobs at the same time.

## Extra

`OrderSummary.java` is a second, longer example.
