from openai import APIError, OpenAI
from conversation import Message
from dataclasses import dataclass


@dataclass
class ToolCall:
    call_id: str
    name: str
    arguments: str


@dataclass
class Generation:
    text: str
    calls: list[ToolCall]


class AgentError(Exception):
    pass


class Agent:
    def __init__(self, model: str, client: OpenAI) -> None:
        self._model = model
        self._client = client

    def generate(self, messages: list[Message]) -> Generation:
        try:
            response = self._client.responses.create(model=self._model, input=messages)
        except APIError as error:
            raise AgentError("Request failed!") from error

        if response.status != "completed":
            raise AgentError("Generation did not complete!")

        calls = [
            ToolCall(call_id=item.call_id, name=item.name, arguments=item.arguments)
            for item in response.output
            if item.type == "function_call"
        ]
        text = response.output_text
        if not calls and not text.strip():
            raise AgentError("Generation returned neigher text or tool calls!")

        return Generation(text=text, calls=calls)
