# Cloud AWS Chapter 1: What Is Cloud Computing? AWS Simply Explained

> **Beginner & Non-IT Friendly Introduction:** Start here before jumping into [Chapter 2](../02-s3-iam-least-privilege-presigned/README.md)!

## What You Will Learn
1. **Real-World Story (City Electric Utility Grid vs Buying Your Own Generator):** Understand why Cloud Computing & AWS matters in plain language.
2. **3 Simple Core Parts:** `Compute (EC2 / Lambda)`, `Storage (Amazon S3)`, and `Identity (IAM Keys)`.
3. **Common Beginner Mistake & Safe Fix:** `Opening cloud storage folders publicly to everyone` -> `Keep buckets private and grant scoped temporary links`.
4. **Verified Starter Code:** Clean runnable lab (`intro_lab.py` + `test_intro_lab.py`).

## Full Study Notes
See [lesson.md](./lesson.md) for complete chapter notes, cheat sheet, glossary, and practice homework.

## Verify Locally
```bash
python -m unittest test_intro_lab.py -v
```

## Official References
- https://docs.aws.amazon.com/whitepapers/latest/aws-overview/introduction.html
