# Spring Boot Basics: Follow One Book Order

## Start with a book order

A bookshop gets a request for two books at five dollars each. The app checks the request and calculates ten dollars. Those two responsibilities can live in separate places.

## How Spring Boot helps

Spring Boot helps you start a Java application with common Spring configuration in place. In a web app, you can focus on what happens when a request arrives and what reply the app sends.

## The request reaches a controller

The customer sends an order request with a quantity. A controller receives that request and delegates the price calculation to a service.

## The service handles the business rule

The order service knows that one book costs five dollars. It multiplies the price by the quantity and returns ten dollars to the caller.

## Handle a quantity of zero

A customer submits an order for zero books. That request does not meet the shop's rule. Our example returns status 400 and tells the customer to choose at least one book.

## A useful separation

Suppose the shop changes the price from five dollars to six. The service calculation changes. The request still arrives with the same quantity field.

## Try the practice model

The practice lab uses a Python function to model the handler and the service. Run it for two books and check the result. The Spring Boot chapter that follows builds the Java version.

## Explain it back

Which piece should contain the book price rule: the request handler or the service? Put it in the service. The handler receives the request and turns the result into a response.

## Practice

Change the price only in the practice service, then compare the valid order result with the quantity-zero result.

Run the example with python intro_lab.py and check it with python -m unittest -v test_intro_lab.

## Official references

- <https://spring.io/guides/gs/spring-boot>
