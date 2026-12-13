from agent import Agent
from conversation import Conversation

class Session:
    def __init__(self, agent: Agent) -> None:
        self._agent = agent
        self._conversation = Conversation()
        
    def chat(self, user_text: str) -> str:
        messages = self._conversation.get_messages()
        messages.append({"role": "user", "content": user_text})
        reply = self._agent.generate(messages)
        self._conversation.add_turn(user_text, reply)
        return reply
    
