import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from agent import Agent, AgentError, Generation, ToolCall
from session import Session


def response(text, *items):
    return SimpleNamespace(status="completed", output_text=text, output=list(items))


class ChatTests(unittest.TestCase):
    def setUp(self):
        client = Mock()
        self.create = client.responses.create
        self.agent = Agent("fake-model", client)
        self.call = SimpleNamespace(
            type="function_call",
            call_id="call_1",
            name="read_file",
            arguments='{"path":"notes.txt"}',
        )

    def test_agent_accepts_a_call_without_text(self):
        self.create.return_value = response("", self.call)
        messages = [{"role": "user", "content": "Read notes.txt"}]

        result = self.agent.generate(messages)

        expected = ToolCall("call_1", "read_file", '{"path":"notes.txt"}')
        self.assertEqual(result, Generation("", [expected]))

    def test_agent_rejects_blank_text_without_calls(self):
        self.create.return_value = response("  ")
        with self.assertRaises(AgentError):
            self.agent.generate([])

    def test_session_returns_final_text(self):
        self.create.return_value = response("Hello!")
        session = Session(self.agent)

        self.assertEqual(session.chat("Hi"), "Hello!")

    def test_session_keeps_unsupported_call_out_of_history(self):
        session = Session(self.agent)
        self.create.return_value = response("Checking...", self.call)
        with self.assertRaises(AgentError):
            session.chat("Read notes.txt")

        self.create.return_value = response("  ")
        with self.assertRaises(AgentError):
            session.chat("Hi")
        self.assertEqual(
            self.create.call_args.kwargs["input"],
            [{"role": "user", "content": "Hi"}],
        )

    def test_agent_accepts_multiple_calls(self):
        second_call = SimpleNamespace(
            type="function_call",
            call_id="call_2",
            name="read_file",
            arguments='{"path":"second.txt"}',
        )
        self.create.return_value = response("", self.call, second_call)
        result = self.agent.generate([])
        expected = [
            ToolCall("call_1", "read_file", '{"path":"notes.txt"}'),
            ToolCall("call_2", "read_file", '{"path":"second.txt"}'),
        ]
        self.assertEqual(result, Generation("", expected))
