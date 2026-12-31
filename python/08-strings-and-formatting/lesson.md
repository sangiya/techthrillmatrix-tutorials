# Python Strings and Formatting

Clean a messy list of names: extra spaces, wrong capital letters and double names.

## What you will learn

- How to take letters and slices out of a string
- How to clean a text with `strip`, `split`, `join`, `title` and `replace`
- How to format text and numbers with f-strings

## Setup

If Python is not on your computer yet, install it first.

| System | Install | Check |
| --- | --- | --- |
| Windows | `winget install -e 9NQ7512CXL7T` | `python --version` |
| macOS | `brew install python` | `python3 --version` |
| Ubuntu | `sudo apt install python3` | `python3 --version` |

Make a folder for this lesson and open it in VS Code. On macOS and Ubuntu write `python3` where these notes say `python`.

## Theory

- A **string** is a text between quotes. Every letter has a position, and the first position is 0.
- `word[-1]` is the last letter.
- A **slice** `word[0:3]` starts at 0 and stops before 3.
- A string **never changes**. A method such as `strip()` gives back a new string. Save it, or it is lost.
- `split()` cuts a text into a list of words and drops all extra spaces. `" ".join(words)` puts them together with one space.
- An **f-string** puts values into a text: `f"{item}: {price:.2f}"`.

### Try the small examples

`positions.py` prints `P`, `n`, `Pyt` and 6.

```python
word = "Python"
print(word[0])
print(word[-1])
print(word[0:3])
print(len(word))
```

`methods.py` shows that `strip()` alone changes nothing. The name `_` means "I do not use this value". In the video the line is only `name.strip()`, and it does the same.

```python
name = "  asha perera "

_ = name.strip()  # the new string is not saved
print(repr(name))

name = name.strip()
print(repr(name))
print(name.title())
print(name.upper())
print(name.replace("asha", "ben"))
```

```text
'  asha perera '
'asha perera'
Asha Perera
ASHA PERERA
ben perera
```

`formatting.py` formats a price and two columns.

```python
item = "Pen"
price = 1234.5

print(f"{item}: {price}")
print(f"{item}: {price:.2f}")
print(f"{item}: {price:,.2f}")
print(f"|{item:<8}|")
print(f"|{item:>8}|")
```

```text
Pen: 1234.5
Pen: 1234.50
Pen: 1,234.50
|Pen     |
|     Pen|
```

## Code

`names.py`

```python
def clean_name(text):
    words = text.split()
    return " ".join(words).title()


def clean_names(names):
    result = []
    for text in names:
        name = clean_name(text)
        if name and name not in result:
            result.append(name)
    return result


def show(names):
    for name in names:
        size = len(name)
        print(f"{name:<14}|{size:>3}")


if __name__ == "__main__":
    raw = [
        "  asha perera",
        "BEN  SILVA ",
        "Asha Perera",
        "  ",
    ]
    show(clean_names(raw))
```

- **`clean_name`:** `split()` cuts the text into words, `join` makes one text again, `title()` makes the first letters big.
- **`if name and name not in result`:** an empty text counts as false, so empty names are left out. `not in` leaves out names that we already have.
- **`{name:<14}`:** the name gets 14 places, on the left. **`{size:>3}`:** the number gets 3 places, on the right.

## Run it

```text
$ python names.py
Asha Perera   | 11
Ben Silva     |  9
```

The space counts too, so "Asha Perera" has 11.

## Test it

```text
$ python -m unittest
Ran 6 tests
OK
```

## Common mistakes

- **Text plus number.** `"age: " + 5` stops with a `TypeError`. Write `f"age: {5}"`.
- **`title()` for real names.** `"McDonald".title()` gives `Mcdonald`. Let real people keep their own spelling.
- **Big and small letters are different.** `"Asha" == "asha"` is `False`. Compare `"Asha".lower()` with `"asha"`.
- **The result is not saved.** Write `name = name.strip()`.

## Practice

1. Print only the first letters of "Asha Perera".
2. Check if a word is the same from both sides, like "level".
3. Print the price 1500 with two numbers after the point, on the right side of 10 places.

## Solutions

```python
# 1
first, last = "Asha Perera".split()
print(first[0] + last[0])  # AP

# 2
word = "level"
print(word == word[::-1])  # True

# 3
print(f"{1500:>10.2f}")
```

## Interview questions

1. **Can you change a letter inside a string?** No. A string cannot change. `word[0] = "J"` gives a `TypeError`. Make a new string.
2. **What is the difference between `strip` and `split`?** `strip` removes spaces at both ends and gives a string. `split` cuts the text and gives a list.
3. **What does `"banana"[1:4]` give?** `ana`: positions 1, 2 and 3. The end is not included.

## Next lesson

[Lists and tuples](../09-lists-and-tuples/lesson.md): build a to-do list.

## Official references

- <https://docs.python.org/3/tutorial/introduction.html#text>
- <https://docs.python.org/3/library/stdtypes.html#string-methods>
- <https://docs.python.org/3/library/string.html#format-specification-mini-language>
