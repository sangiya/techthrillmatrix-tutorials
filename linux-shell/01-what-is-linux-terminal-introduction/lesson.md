# Linux Shell Basics: Filter a List

## An everyday task for the shell

Imagine you have three status notes, and you want to know how many are ready. A shell lets you enter commands that read and transform text. We can use small steps to answer the question.

## What the shell does

A terminal gives you a place to type. The shell interprets a command you enter there. The shell starts the requested program and passes its arguments along.

## Programs receive input

A filter needs text to inspect. It can read the original status notes as input. Each line is a separate note. The program reads the lines and checks them in order.

## A filter keeps matching lines

We only want lines that begin with the word ready followed by a colon. The two ready lines pass through. The draft line stays out of the result.

## A pipe connects two programs

A pipe sends the first program's output to the next program's input. The filter passes the two ready lines to a counter. The counter reports two.

## The order of commands matters

If you count all the notes before filtering, the result is three. Filter first and the count is two. The order of those steps changes the answer.

## Try the local practice program

The Python model starts with a list of notes, selects ready lines, and counts them. It returns two for the sample. The Python example models the same data flow as a shell pipeline.

## Predict before you run it

Suppose you add one more draft note without changing the ready notes. The filtered count stays two, because the new note does not pass the filter.

## Practice

Add a draft note and a ready note separately. Predict which change affects the result before running the tests.

Run the example with python intro_lab.py and check it with python -m unittest -v test_intro_lab.

## Official references

- <https://ubuntu.com/tutorials/command-line-for-beginners>
