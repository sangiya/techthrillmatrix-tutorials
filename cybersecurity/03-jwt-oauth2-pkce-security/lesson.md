# Token Security: Verify JWTs, Bind OAuth Exchanges and Rotate Sessions

## What we will learn

A badge tells a service who is calling if the service verifies it. Today we will check a signed token, bind an authorization exchange and follow a refresh session as it changes.

## Read token parts

A signed JWT has a header, claims and a signature. Readable claims should never carry secrets. The service verifies the signature before using claims to make decisions.

## Check before trusting

Choose the accepted signing algorithm in server configuration. Verify the signature, expected issuer, intended audience and expiration before accepting the token.

## Bind the authorization exchange

PKCE lets a client prove that it started an authorization exchange. The client keeps a verifier and sends its derived challenge when authorization starts. The server checks the proof before giving the client tokens.

## Rotate refresh sessions

Refresh rotation replaces the current token after use. If a retired token appears again, the service revokes the token family and asks the user to sign in again.

## Verify your checks

Run the local tests for an expired token, an unexpected audience, a proof mismatch and reuse of a retired synthetic refresh token. Use a maintained library for production JWT validation.

## Practice

Run the tests and explain which decisions happen before the service trusts a token or continues a session.

Run python -m unittest discover -v from this folder.

## Official References

- <https://www.rfc-editor.org/rfc/rfc8725.html>
- <https://www.rfc-editor.org/rfc/rfc7636.html>
