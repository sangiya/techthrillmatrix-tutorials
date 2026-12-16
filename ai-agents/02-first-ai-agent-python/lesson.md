# AI Agents 01: Build Your First Tool-Using AI Agent in Python (Narration & Shorts)

**Design Family:** `ai-lab` | **Voice:** Natural Senior Engineer | **Target Pace:** 140 wpm

## Full Narration
See [storyboard.json](./storyboard.json) for scene-synchronized narration cues and [README.md](./README.md) for architecture, code, verified outputs, decision matrix, exercises, and interview Q&As.

### Key Teaching Flow
1. Hook: Why understanding the raw `Thought -> Action -> Observation` loop beats blindly wrapping frameworks.
2. Architecture: Bounded `max_steps` loop + typed `ToolSpec` dispatcher.
3. Live Code Walkthrough: Safe `tool_calculate` (explicit operator allow-list instead of `eval()`) + `lookup_course_hours`.
4. Real Verified Test Run: `python agent_demo.py` -> 240 total minutes; `test_agent_demo.py` -> 2/2 passed.
5. Technology Decision Matrix: Pure Python vs LangGraph vs n8n.

## Standalone Shorts
1. **Chatbot vs AI Agent in 35 Seconds** (`ai-01-short-1`)
2. **Never Put `eval()` Inside an AI Agent Tool!** (`ai-01-short-2`)
3. **Python vs LangGraph vs n8n: Which One?** (`ai-01-short-3`)


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`agent_demo.py`)
```python
"""Minimal, dependency-free tool-using AI agent loop for local learning."""
from __future__ import annotations

from dataclasses import dataclass, field
import json
from typing import Any, Callable


@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str
    handler: Callable[[dict[str, Any]], str]


@dataclass
class AgentStep:
    step_number: int
    thought: str
    action: str
    action_input: dict[str, Any]
    observation: str


@dataclass
class AgentResult:
    question: str
    final_answer: str
    steps: list[AgentStep] = field(default_factory=list)


def tool_calculate(args: dict[str, Any]) -> str:
    """Safely evaluate basic arithmetic without eval()."""
    op = args.get("op")
    a = float(args["a"])
    b = float(args["b"])
    ops = {
        "add": a + b,
        "sub": a - b,
        "mul": a * b,
        "div": a / b if b != 0 else float("nan"),
    }
    if op not in ops:
        raise ValueError(f"Unsupported operation: {op}")
    return json.dumps({"result": round(ops[op], 4)})


def tool_lookup_course_hours(args: dict[str, Any]) -> str:
    """Synthetic course catalog lookup."""
    catalog = {
        "java": {"lessons": 12, "minutes_per_lesson": 20},
        "python": {"lessons": 15, "minutes_per_lesson": 22},
        "cybersecurity": {"lessons": 10, "minutes_per_lesson": 25},
    }
    track = str(args.get("track", "")).lower()
    if track not in catalog:
        return json.dumps({"error": f"Unknown track '{track}'"})
    return json.dumps(catalog[track])


def rule_based_planner(question: str, history: list[AgentStep]) -> dict[str, Any]:
    """Deterministic local planner illustrating how an LLM emits structured tool calls."""
    q = question.lower()
    if not history and "java" in q and "total minutes" in q:
        return {
            "thought": "First I need the number of lessons and duration for the Java track.",
            "action": "lookup_course_hours",
            "action_input": {"track": "java"},
        }
    if len(history) == 1 and history[0].action == "lookup_course_hours":
        data = json.loads(history[0].observation)
        return {
            "thought": "Now multiply lessons by minutes_per_lesson to get total study time.",
            "action": "calculate",
            "action_input": {"op": "mul", "a": data["lessons"], "b": data["minutes_per_lesson"]},
        }
    if len(history) == 2 and history[1].action == "calculate":
        calc = json.loads(history[1].observation)
        return {
            "thought": "I have the verified total minutes and can answer directly.",
            "action": "final_answer",
            "answer": f"The Java track takes {int(calc['result'])} total minutes across 12 lessons.",
        }
    return {
        "thought": "No external tool call is needed for this direct query.",
        "action": "final_answer",
        "answer": f"Processed question safely without tools: {question}",
    }


class SimpleToolAgent:
    """Bounded ReAct-style agent loop with max_steps guard against infinite loops."""

    def __init__(self, tools: list[ToolSpec], planner: Callable[[str, list[AgentStep]], dict[str, Any]], max_steps: int = 5):
        self.tools = {t.name: t for t in tools}
        self.planner = planner
        self.max_steps = max_steps

    def run(self, question: str) -> AgentResult:
        history: list[AgentStep] = []
        for idx in range(1, self.max_steps + 1):
            decision = self.planner(question, history)
            action = decision["action"]
            if action == "final_answer":
                return AgentResult(question=question, final_answer=decision["answer"], steps=history)

            if action not in self.tools:
                observation = json.dumps({"error": f"Tool '{action}' is not registered"})
            else:
                observation = self.tools[action].handler(decision.get("action_input", {}))

            history.append(
                AgentStep(
                    step_number=idx,
                    thought=decision["thought"],
                    action=action,
                    action_input=decision.get("action_input", {}),
                    observation=observation,
                )
            )
        raise RuntimeError(f"Agent exceeded max_steps={self.max_steps} without reaching final_answer")


if __name__ == "__main__":
    agent = SimpleToolAgent(
        tools=[
            ToolSpec("lookup_course_hours", "Lookup lessons and minutes per track", tool_lookup_course_hours),
            ToolSpec("calculate", "Run safe arithmetic (add, sub, mul, div)", tool_calculate),
        ],
        planner=rule_based_planner,
    )
    res = agent.run("How many total minutes is the Java track?")
    for s in res.steps:
        print(f"Step {s.step_number}: {s.action}({s.action_input}) -> {s.observation}")
    print("Final Answer:", res.final_answer)
```

**Line-by-Line Explanation:**
- **Line 9 (`@dataclass(frozen`):** Sets up the structured data or rule configuration used by the demo.
- **Line 29 (`steps: list[AgentStep]`):** Sets up the structured data or rule configuration used by the demo.
- **Line 32 (`tool_calculate`):** Defines the core reusable function for this practical lab.
- **Line 34 (`op`):** Sets up the structured data or rule configuration used by the demo.
- **Line 35 (`a`):** Sets up the structured data or rule configuration used by the demo.
- **Line 36 (`b`):** Sets up the structured data or rule configuration used by the demo.
