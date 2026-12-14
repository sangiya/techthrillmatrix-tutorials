import unittest
from agent_demo import SimpleToolAgent, ToolSpec, rule_based_planner, tool_calculate, tool_lookup_course_hours


class TestSimpleToolAgent(unittest.TestCase):
    def _make_agent(self, max_steps=5):
        return SimpleToolAgent(
            tools=[
                ToolSpec("lookup_course_hours", "Lookup track metadata", tool_lookup_course_hours),
                ToolSpec("calculate", "Arithmetic", tool_calculate),
            ],
            planner=rule_based_planner,
            max_steps=max_steps,
        )

    def test_multi_step_tool_reasoning(self):
        result = self._make_agent().run("How many total minutes is the Java track?")
        self.assertEqual(len(result.steps), 2)
        self.assertIn("240 total minutes", result.final_answer)

    def test_max_steps_prevents_infinite_loop(self):
        looping_agent = SimpleToolAgent(
            tools=[ToolSpec("calculate", "Arithmetic", tool_calculate)],
            planner=lambda q, h: {"thought": "loop", "action": "calculate", "action_input": {"op": "add", "a": 1, "b": 1}},
            max_steps=2,
        )
        with self.assertRaises(RuntimeError):
            looping_agent.run("loop forever")


if __name__ == "__main__":
    unittest.main()
