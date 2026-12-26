# Python Setup and Your First Program

Install Python and VS Code, write a small program, run it and test it. No earlier coding is needed.

## What you will learn

- What Python, VS Code and the terminal each do
- How to install them and check that they work
- How to print text, ask for input and write a small function
- How to run a test and read an error message

## Setup

You need three things: **Python** runs your code, **VS Code** is where you write it, and the **Python extension** connects the two.

### Windows

1. Open <https://www.python.org/downloads/> and get the **Python install manager**. It is also in the Microsoft Store.
2. Install it, then open a new terminal.
3. Type `python`. If no version is installed yet, the latest one is installed for you. Type `exit()` to leave.
4. If you are asked to add a folder to PATH, accept it.

Older videos say "tick Add Python to PATH". That was the older installer.

### macOS and Linux

- macOS: download the installer from <https://www.python.org/downloads/>.
- Linux: Python 3 is often already there. On Ubuntu, `sudo apt install python3` installs it.
- Use the command `python3` where these notes say `python`.

### VS Code

1. Install it from <https://code.visualstudio.com/>.
2. Open **Extensions**, search for **Python** and install the one published by **Microsoft**.
3. Choose **File > Open Folder** and open a new folder called `python-course`.
4. Press `Ctrl+Shift+P` (`Cmd+Shift+P` on a Mac), type **Python: Select Interpreter** and pick your Python 3.

### Check it

```bash
python --version
```

You should see `Python 3` and a version number. If the terminal was open during the install, close it and open a new one.

## Theory

- A **program** is a list of instructions. Python reads them from top to bottom.
- A **function** is a named action. `print()` shows text. `input()` asks a question and gives back what was typed.
- A **variable** is a name for a value: `name = "Nila"`.
- A **string** is text. It needs a quote at the start and the same quote at the end.

## Code

`hello.py`

```python
print("Hello, Python!")
```

`greeting.py`

```python
def make_greeting(name):
    clean_name = name.strip()
    if clean_name == "":
        return "Please type your name."
    return f"Hello, {clean_name}! Welcome to Python."


if __name__ == "__main__":
    name = input("Your name: ")
    print(make_greeting(name))
```

| Line | What it does |
| --- | --- |
| 1 | Creates a function that needs one value, `name` |
| 2 | `strip()` removes spaces at both ends |
| 3-4 | If nothing is left, ask for a name and stop here |
| 5 | The `f` before the quote lets us put a variable inside `{ }` |
| 8 | Run the next lines only when this file is started directly |
| 9-10 | Ask the question, then show the answer |

## Run it

```text
$ python hello.py
Hello, Python!

$ python greeting.py
Your name: Nila
Hello, Nila! Welcome to Python.
```

In VS Code you can also click **Run Python File**, the play button at the top right.

## Test it

A test runs your code and compares the answer with the one you expect.

```text
$ python -m unittest -v
test_empty_name ... ok
test_extra_spaces ... ok
test_normal_name ... ok
Ran 3 tests
OK
```

The three tests cover a normal case, untidy input and empty input. Try to think of these three for every program.

## Common mistakes

| What you see | Reason | Fix |
| --- | --- | --- |
| `SyntaxError: unterminated string literal` | A quote is missing | Add the closing quote |
| `NameError: name 'Print' is not defined` | Capital letters matter | Write `print` |
| `IndentationError` | Spaces at the start of a line are wrong | Use four spaces inside a function |
| `can't open file 'hello.py'` | The terminal is in another folder | Open the right folder first |
| `python` is not found | The terminal was open during the install | Open a new terminal |

Read the **last line** of an error first. It says what is wrong. The line above shows where.

## Practice

1. Print your name and your city on two lines.
2. Ask for a favourite food and print `I like <food> too!`.
3. Change `make_greeting` so that `nila` becomes `Nila`.
4. Add a test for exercise 3.

## Solutions

```python
# 1
print("Nila")
print("Paris")

# 2
food = input("Favourite food: ")
print(f"I like {food} too!")

# 3: change line 2 of greeting.py
clean_name = name.strip().title()

# 4: add inside GreetingTest
def test_small_letters(self):
    self.assertEqual(make_greeting("nila"), "Hello, Nila! Welcome to Python.")
```

## Interview questions

1. **What is the difference between Python and VS Code?** Python runs the code. VS Code is an editor for writing it. You can use Python without VS Code.
2. **What does `input()` return?** Always a string, even when the user types a number.
3. **What is `if __name__ == "__main__":` for?** The code under it runs when the file is started directly. It does not run when another file, such as a test, imports it.
4. **What is the difference between `print` and `return`?** `print` shows a value on the screen. `return` gives a value back to the code that called the function.
5. **Is Python compiled or interpreted?** Standard Python first compiles source code to bytecode, then its virtual machine runs that bytecode.

## Next lesson

[Variables, Types and Input](../05-variables-types-and-input/lesson.md): store numbers and text, and build a shopping bill.

## Official references

- <https://docs.python.org/3/using/windows.html>
- <https://docs.python.org/3/tutorial/>
- <https://code.visualstudio.com/docs/python/python-tutorial>
