# Testing Basics: Check a Ticket Price Rule

## Start with a ticket rule

A museum charges five dollars for children aged twelve and under, and ten dollars for older visitors. A software test checks that the app follows that rule for a chosen input.

## Make the expected result clear

Give the function the age of a nine-year-old visitor. The rule predicts five dollars. A test compares that expected value with the result from the program.

## Test both sides of the boundary

Twelve is the last age that receives the lower price. Thirteen is the first age that pays ten dollars. Check both values to catch a mistake at the boundary.

## Why a boundary can fail

Imagine the program only gives the lower price to ages below twelve. A nine-year-old test still passes, but the test for age twelve catches the problem.

## Keep invalid inputs separate

A negative age is outside the ticket rule. A useful test expects a clear error for that invalid input.

## Read a failed test

A failed test can show the input, the expected value, and what the code returned. Use those three pieces to work out which part of the rule the program violated.

## Run the local tests

Our practice tests check the adjacent ages twelve and thirteen. The test for twelve expects five dollars. The test for thirteen expects ten.

## Choose the next test

Which test would you add to see whether invalid ages are rejected? Try negative one and expect an error. Then explain how this check differs from the boundary tests.

## Practice

Add a test for age negative one that expects ValueError. Explain why that check differs from testing ages twelve and thirteen.

Run the example with python intro_lab.py and check it with python -m unittest -v test_intro_lab.

## Official references

- <https://docs.python.org/3/library/unittest.html>
