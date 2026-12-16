from agent import Agent, AgentError
from conversation import Conversation


class Session:
    def __init__(self, agent: Agent) -> None:
        self._agent = agent
        self._conversation = Conversation()

    def chat(self, user_text: str) -> str:
        messages = self._conversation.get_messages()
        messages.append({"role": "user", "content": user_text})
        generation = self._agent.generate(messages)

        if generation.calls:
            raise AgentError("Tool calls are not implemented yet!")

        self._conversation.add_turn(user_text, generation.text)
        return generation.text
