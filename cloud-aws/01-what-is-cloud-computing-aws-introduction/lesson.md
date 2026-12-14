# Lecture & Study Notes — What Is Cloud Computing? AWS Simply Explained

## 1. Plain-English Overview (For Everyone)
Welcome to Chapter 1 of **Cloud AWS**! Whether you are completely new to IT, a student, or a working developer brushing up fundamentals, this chapter explains **Cloud Computing & AWS** cleanly from zero.

## 2. Everyday Real-World Analogy: City Electric Utility Grid vs Buying Your Own Generator
When your home needs electricity, you do not buy a noisy diesel generator, haul fuel drums, and hire mechanics! You plug into the city power grid and pay only for the lights you turn on. Cloud computing and AWS work the exact same way for websites and businesses: instead of buying expensive racks of servers upfront, you rent storage, computing, and security cleanly online.

## 3. Core Building Blocks (Step-by-Step 1, 2, 3)
| Step | Concept | Plain-English Meaning |
|---|---|---|
| 1 | **Compute (EC2 / Lambda)** | Rented computer brains scaling up on busy days |
| 2 | **Storage (Amazon S3)** | Safe durable vault for photos, PDFs & backups |
| 3 | **Identity (IAM Keys)** | Locked keycards giving each person strict least access |

## 4. Jargon Buster Glossary
- **Compute (EC2 / Lambda):** Rented computer brains scaling up on busy days.
- **Storage (Amazon S3):** Safe durable vault for photos, PDFs & backups.
- **Identity (IAM Keys):** Locked keycards giving each person strict least access.

## 5. Common Mistake vs Clean Fix
- **Avoid:** Opening cloud storage folders publicly to everyone.
- **Fix:** Keep buckets private and grant scoped temporary links.

## 6. Worked example and checked output

**Read a named object from a bucket.** Think of a bucket as a named place to keep objects. The practice bucket holds a report under one key. Ask for that key and check which object comes back.

From this lesson folder, run python intro_lab.py. The expected output is 'Draft'. Run python -m unittest -v test_intro_lab to check the worked example and one more case.

**Independent practice.** Store a second report under a different key. This dictionary models lookup locally and needs no AWS account.

## 7. Quick Self-Check Quiz & Homework
- **Question:** What AWS service stores files like photos & backups safely?
- **Answer:** Amazon S3
- **Practice Task:** Run `python -m unittest test_intro_lab.py -v`, then move forward to [Chapter 2](../../cloud-aws/02-s3-iam-least-privilege-presigned/README.md)!

*You have completed this module. Explore the course playlist for more practical examples and new lessons.*


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*
