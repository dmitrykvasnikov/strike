from openai import APIError, OpenAI
from conversation import Message

class AgentError(Exception):
    pass

class Agent:
    def __init__(self, model: str, client: OpenAI) -> None:
        self._model = model
        self._client = client

    def generate(self, messages: list[Message]) -> str:
        try:
            response = self._client.responses.create(model=self._model, input=messages)
        except APIError as error:
            raise AgentError("Request failed!") from error
        
        if response.status != "completed":
            raise AgentError("Generation did not complete!")
        
        result =  response.output_text

        if not result.strip():
            raise AgentError("Generation returned no text!")

        return result
