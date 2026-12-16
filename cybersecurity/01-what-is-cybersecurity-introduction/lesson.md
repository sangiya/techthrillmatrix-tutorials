# Lecture & Study Notes — What Is Cybersecurity? Locks, Keys & Safe Habits

## 1. Plain-English Overview (For Everyone)
Welcome to Chapter 1 of **AppSec**! Whether you are completely new to IT, a student, or a working developer brushing up fundamentals, this chapter explains **Cybersecurity Fundamentals** cleanly from zero.

## 2. Everyday Real-World Analogy: Front Door Lock, Hotel Keycard & Security Camera
In everyday life, you lock your front door, check who is knocking before opening, and never share your bank PIN on paper. Cybersecurity applies those exact same common-sense habits to apps and websites: checking identity before letting someone in, keeping rooms locked by default, and verifying every request so neither outsiders nor clever bugs can read private data.

## 3. Core Building Blocks (Step-by-Step 1, 2, 3)
| Step | Concept | Plain-English Meaning |
|---|---|---|
| 1 | **Authentication (Who Are You)** | Checking ticket or password at the gate |
| 2 | **Authorization (Allowed?)** | Confirming room 201 key only opens room 201 |
| 3 | **Defense In Depth** | Strong backup locks, updates & audit logs |

## 4. Jargon Buster Glossary
- **Authentication (Who Are You):** Checking ticket or password at the gate.
- **Authorization (Allowed?):** Confirming room 201 key only opens room 201.
- **Defense In Depth:** Strong backup locks, updates & audit logs.

## 5. Common Mistake vs Clean Fix
- **Avoid:** Assuming logging in automatically checks record ownership.
- **Fix:** Check both identity AND resource ownership every request.

## 6. Worked example and checked output

**Decide who can edit a class record.** A student and a teacher can both sign in to a class app. Only the teacher can edit a grade. The permission check keeps those two decisions separate.

From this lesson folder, run python intro_lab.py. The expected output is True. Run python -m unittest -v test_intro_lab to check the worked example and one more case.

**Independent practice.** Add a read permission as a separate decision, and verify an unknown role is denied.

## 7. Quick Self-Check Quiz & Homework
- **Question:** Which check ensures User A cannot open User B's order?
- **Answer:** Authorization
- **Practice Task:** Run `python -m unittest test_intro_lab.py -v`, then move forward to [Chapter 2](../../cybersecurity/02-api-security-owasp/README.md)!

## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`intro_lab.py`)
```python
"""Decide who can edit a class record."""

def may_edit_grades(role):
    permitted_roles = {'teacher'}
    return role in permitted_roles

if __name__ == "__main__":
    print(may_edit_grades('teacher'))
```

**Line-by-Line Explanation:**
- **Line 3 (`may_edit_grades`):** Defines the core reusable function for this practical lab.
- **Line 4 (`permitted_roles`):** Sets up the structured data or rule configuration used by the demo.
- **Line 5 (`return role in permitted_roles`):** Returns the verified result so both callers and automated tests can check it.
- **Line 8 (`if __name__ == "__main__":`):** Applies the safety guardrail or business rule check before continuing.
- **Line 9:** Prints the deterministic output so you can verify the run immediately.

## 8. Interview Preparation Q&A (Beginner to Production)
1. **Q: How would you explain AppSec (What Is Cybersecurity? Locks, Keys & Safe Habits) to a non-technical stakeholder in 30 seconds?**
   - **A:** Focus on the core real-world job it solves, the everyday analogy from Section 2, and why teams rely on it to prevent costly mistakes at scale.
2. **Q: What is the most common beginner mistake in AppSec, and how do you fix it?**
   - **A:** Common pitfall: Assuming logging in automatically checks record ownership. Production fix: Check both identity AND resource ownership every request.
3. **Q: Which check ensures User A cannot open User B's order?**
   - **A:** Authorization — and always verify this behavior with automated unit tests before shipping.
