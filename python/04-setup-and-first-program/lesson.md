# Python Setup and Your First Program

Install Python and VS Code, write a small program, run it and test it. No earlier coding is needed.

## What you will learn

- What Python, VS Code and the terminal each do
- How to install them and check that they work
- How to print text, ask for input and write a small function
- How to run a test and read an error message

## Setup

You need three things: **Python** runs your code, **VS Code** is where you write it, and the **Python extension** connects the two.

Copy the commands for your computer. Paste them one at a time and press Enter.

### Windows

Open **PowerShell** from the Start menu.

```powershell
winget install -e 9NQ7512CXL7T
winget install -e --id Microsoft.VisualStudioCode
```

The first line installs the **Python install manager** from python.org. Now close PowerShell, open it again and run:

```powershell
python --version
code --install-extension ms-python.python
```

If no Python version is installed yet, the first `python` command installs the latest one. If you are asked to add a folder to PATH, accept it.

### macOS

Open **Terminal**. If you do not have Homebrew, install it first with the command on <https://brew.sh/>.

```bash
brew install python
brew install --cask visual-studio-code
code --install-extension ms-python.python
python3 --version
```

### Ubuntu

Press `Ctrl+Alt+T` to open the terminal.

```bash
sudo apt update
sudo apt install python3 python3-venv
sudo snap install --classic code
code --install-extension ms-python.python
python3 --version
```

`sudo` asks for your password. Nothing is shown while you type it. That is normal.

### Fedora

```bash
sudo dnf install python3
```

For VS Code, follow the Fedora steps on <https://code.visualstudio.com/docs/setup/linux>.

### Connect VS Code to Python (all systems)

1. Choose **File > Open Folder** and open a new folder called `python-course`.
2. Press `Ctrl+Shift+P` (`Cmd+Shift+P` on a Mac), type **Python: Select Interpreter** and pick your Python 3.

These notes write `python`. On macOS and Ubuntu, type `python3` instead.

No commands? Use the installers from <https://www.python.org/downloads/> and <https://code.visualstudio.com/>. More tools are in [setup commands for all courses](../../docs/SETUP-COMMANDS.md).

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
- <https://code.visualstudio.com/docs/setup/linux>
- <https://docs.brew.sh/Homebrew-and-Python>
