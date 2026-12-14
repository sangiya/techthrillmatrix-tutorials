# Internet Basics: Follow One Web Address

## Start with a web address

Imagine opening the notes page at example dot com slash notes. Before your browser can open the page, it needs to know where to connect and what to request.

## Read the parts of the address

A web address can tell the browser the scheme, host name, and path. In our example, HTTPS is the scheme, example dot com is the host, and slash notes is the path.

## Find the computer

The browser needs a network address for the host name example dot com. DNS helps find an address the browser can use to connect.

## Open the connection

Once the browser has an address, it can connect and establish secure communication for HTTPS. The host identifies the destination. The path still tells the server which resource the browser wants.

## Ask for the notes page

The browser sends an HTTP request for slash notes over the connection. The server responds, for example with a successful result and the page content.

## Changing the path changes the request

Keep the same host and change slash notes to slash courses. The browser can ask the same host for a different resource.

## Try splitting a URL in Python

The practice script splits the notes address into its host and path. It prints example dot com and slash notes. The script is a local parsing example, so it does not call the server.

## Predict the missing path

What path does our practice script return if the address contains the host without a path? It uses a single slash as the default path. Add a query and check whether the path changes.

## Practice

Run the URL parser with a different path and a query string. Explain which field identifies the host.

Run the example with python intro_lab.py and check it with python -m unittest -v test_intro_lab.

## Official references

- <https://developer.mozilla.org/en-US/docs/Learn/Common_questions/Web_mechanics/How_does_the_Internet_work>
