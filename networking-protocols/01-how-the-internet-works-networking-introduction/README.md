# Networking Chapter 1: How The Internet Works: IP, DNS & HTTPS Clearly

> **Beginner & Non-IT Friendly Introduction:** Start here before jumping into [Chapter 2](../02-tls-dns-http2-grpc-deep-dive/README.md)!

## What You Will Learn
1. **Real-World Story (Postal Phonebook, Street Address & Sealed Armored Van):** Understand why How The Internet Works matters in plain language.
2. **3 Simple Core Parts:** `DNS (Phonebook)`, `TCP / HTTP (Mail Route)`, and `TLS / HTTPS (Padlock)`.
3. **Common Beginner Mistake & Safe Fix:** `Sending logins over unencrypted HTTP or ignoring timeouts` -> `Enforce HTTPS TLS 1.3 and clean network timeouts everywhere`.
4. **Verified Starter Code:** Clean runnable lab (`intro_lab.py` + `test_intro_lab.py`).

## Full Study Notes
See [lesson.md](./lesson.md) for complete chapter notes, cheat sheet, glossary, and practice homework.

## Verify Locally
```bash
python -m unittest test_intro_lab.py -v
```

## Official References
- https://developer.mozilla.org/en-US/docs/Learn/Common_questions/Web_mechanics/How_does_the_Internet_work
