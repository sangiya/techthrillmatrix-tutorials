# Python Basics: Calculate a Shopping Total

## Start with a shopping question

A shop sells notebooks at four dollars each. Maya buys three. We want Python to calculate twelve dollars and show the result.

## What Python does

Python is a language for giving instructions to a computer. When you run the file, Python follows the instructions and can print the shopping total.

## Use names for values

In our example, price is a name for four and quantity is a name for three. Names let us use the same calculation again when the values are different.

## Multiply the inputs

A total price is the price per notebook multiplied by the number of notebooks. Four times three gives twelve. In Python, an asterisk represents multiplication.

## Make the calculation reusable

A function groups instructions under a name. Our function is called total cost. Give it the price and quantity. It returns the result so another part of the program can use it.

## Handle input that makes no sense

A negative quantity is invalid for this shopping example. The lab function checks its inputs and reports an error instead of calculating a negative price.

## Run the example

Run the practice program with four dollars and a quantity of three. The program prints twelve. Run the tests to verify the result and the negative quantity check.

## Predict a change

What happens if Maya decides to buy zero notebooks? Four times zero is zero. Try one other quantity, and predict the answer before running the program.

## Practice

Try valid quantities zero, one, and three, then compare how the function reacts to a negative quantity.

Run the example with python intro_lab.py and check it with python -m unittest -v test_intro_lab.

## Official references

- <https://docs.python.org/3/tutorial/>
