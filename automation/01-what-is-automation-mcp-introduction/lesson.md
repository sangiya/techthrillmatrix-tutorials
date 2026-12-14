# Lecture & Study Notes — What Is Automation & MCP? Connect Apps Cleanly

## 1. Plain-English Overview (For Everyone)
Welcome to Chapter 1 of **Automation MCP**! Whether you are completely new to IT, a student, or a working developer brushing up fundamentals, this chapter explains **Workflow Automation & MCP** cleanly from zero.

## 2. Everyday Real-World Analogy: Universal USB-C Charger vs Custom Messy Wires
Remember carrying five different phone chargers because every gadget used a different plug? Today one universal USB-C cable connects laptops, phones, and monitors instantly. Automation saves hours of boring copy-pasting between apps, and Model Context Protocol — called MCP — acts like a universal USB-C plug letting any AI assistant talk cleanly to databases, calendars, or files.

## 3. Core Building Blocks (Step-by-Step 1, 2, 3)
| Step | Concept | Plain-English Meaning |
|---|---|---|
| 1 | **Trigger (When It Starts)** | Email arrives, file saved, or scheduled morning timer |
| 2 | **Action Steps (Workflow)** | Repeatable steps running accurately while you rest |
| 3 | **MCP Standard Plug** | Universal bridge sharing tools & read-only context |

## 4. Jargon Buster Glossary
- **Trigger (When It Starts):** Email arrives, file saved, or scheduled morning timer.
- **Action Steps (Workflow):** Repeatable steps running accurately while you rest.
- **MCP Standard Plug:** Universal bridge sharing tools & read-only context.

## 5. Common Mistake vs Clean Fix
- **Avoid:** Building fragile custom glue scripts with hardcoded passwords.
- **Fix:** Expose clear schemas and scoped read-only permissions.

## 6. Worked example and checked output

**Check inputs before an action.** A student gives a packing helper a list of supplies. The helper checks the list and returns a checklist for the student to review. This is a local example of what a tool can do with structured input.

From this lesson folder, run python intro_lab.py. The expected output is ['[ ] notebook', '[ ] pen']. Run python -m unittest -v test_intro_lab to check the worked example and one more case.

**Independent practice.** Add another supply and test what happens when an item is blank. In the next chapter you can expose a tool over MCP.

## 7. Quick Self-Check Quiz & Homework
- **Question:** What everyday hardware plug is MCP most like?
- **Answer:** Universal USB-C Cable
- **Practice Task:** Run `python -m unittest test_intro_lab.py -v`, then move forward to [Chapter 2](../../automation/02-mcp-servers-explained/README.md)!

*You have completed this module. Explore the course playlist for more practical examples and new lessons.*


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*
