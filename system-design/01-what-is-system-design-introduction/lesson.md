# System Design Basics: Plan a School Reading App

## Start with a student's need

Students need a place to open their assigned reading pages. Before drawing servers, say what the user must be able to do. That is a requirement.

## Clarify who uses the app

Imagine a school with one hundred students using the reading app. Ask how often each person visits. That helps you start estimating the work the app will do.

## Make a starting estimate

Suppose each student opens about five pages every school day. Multiply one hundred by five. That gives an estimate of five hundred page requests per day.

## Draw the simplest request path

A browser asks the app for an assigned page. The app reads the corresponding data and sends the page back. Start with that path in your design.

## Ask when requests arrive

Five hundred requests spread through a day may be easy to serve. If everyone opens the app during the same class, the busiest minute can be much harder than the average.

## Plan for one failure

What if the stored reading page cannot load? Decide what the student should see, and what the team should measure to find the cause.

## Run the workload model

The practice program multiplies student count by pages per student. It returns five hundred. This number is an estimate to discuss, not a server capacity measurement.

## Change an assumption

What happens to our estimate if two hundred students use the app at the same rate? The estimate doubles to one thousand requests. You still need a separate estimate for the busiest minute.

## Practice

Double the student count, then explain why the result still cannot tell you the busiest minute.

Run the example with python intro_lab.py and check it with python -m unittest -v test_intro_lab.

## Official references

- <https://architecturenotes.co/>
