# AI Agents 01: Build Your First Tool-Using AI Agent in Python

> **Channel:** https://www.youtube.com/@TechThrillMatrix  
> **Track:** AI Engineering & Agentic Workflows  
> **Design Family:** `ai-lab`  
> **Verified Runtime:** Python `3.11.9` (zero paid API keys required to run & test)

## 1. Learning Objectives
1. Understand the real difference between a single LLM prompt and a **bounded tool-using agent loop** (`Thought -> Action -> Observation -> Final Answer`).
2. Implement `SimpleToolAgent` in pure Python with typed `ToolSpec` handlers, safe arithmetic (no `eval()`!), and a `max_steps` infinite-loop guard.
3. Verify multi-step reasoning and loop protection using `unittest`.
4. Choose cleanly between a **custom Python loop**, **LangGraph**, and **n8n**.

## 2. Internal Architecture
```
User Question
   │
   ▼
[Planner / LLM] ──▶ {"action": "final_answer"} ──▶ Return Answer
   │
   │ {"action": "<tool_name>", "action_input": {...}}
   ▼
[Tool Dispatcher] ──▶ Validate Tool Name & Args ──▶ Observation JSON
   │
   └─────────── Append to History (while step <= max_steps) ──────────┘
```

## 3. Technology Selection & Decision Matrix
| Criterion | Pure Python Loop | LangGraph | n8n (Self-Hosted) |
|---|---|---|---|
| **Best for** | Learning internals, 1–3 simple tools, tiny footprint | Stateful multi-agent graphs, human-in-the-loop checkpoints | Visual SaaS/webhook/API integrations |
| **Control & Debuggability** | 100% transparent stack traces | High (graph state + tracing) | Visual node inspection |
| **Avoid when** | Complex branching retries & persistence needed | Simple 2-step script (overkill) | Heavy custom Python business logic |

## 4. Runnable Code & Verified Output
```sh
python agent_demo.py
python -m unittest test_agent_demo.py -v
```
Actual captured output:
```text
Step 1: lookup_course_hours({'track': 'java'}) -> {"lessons": 12, "minutes_per_lesson": 20}
Step 2: calculate({'op': 'mul', 'a': 12, 'b': 20}) -> {"result": 240.0}
Final Answer: The Java track takes 240 total minutes across 12 lessons.
```
Tests: `test_multi_step_tool_reasoning` and `test_max_steps_prevents_infinite_loop` — **2 passed (OK)**.

## 5. Common Mistakes & Exercises
- **Mistake 1: Using `eval()` for math tools.** Never pass LLM-generated strings to `eval()` — use an explicit operator allow-list like `tool_calculate`.
- **Mistake 2: Missing `max_steps`.** A confused model can call the same tool infinitely and burn API budget; always enforce a hard step cap.
- **Exercise:** Add a `list_tracks` tool and update `rule_based_planner` + `test_agent_demo.py` to test unknown-tool recovery.

## 6. Interview Questions
1. **What turns an LLM call into an AI agent?** A feedback loop where the model inspects tool observations, decides the next action dynamically, and terminates on a goal condition.
2. **Why enforce `max_steps` and tool allow-lists?** To cap cost/latency on non-converging loops and prevent prompt-injection arbitrary code execution.
