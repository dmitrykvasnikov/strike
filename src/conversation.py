type Message = dict[str, str]


class Conversation:
    def __init__(self) -> None:
        self._messages: list[Message] = []

    def add_turn(self, user_text: str, assistant_text: str) -> None:
        self._messages.append({"role": "user", "content": user_text})
        self._messages.append({"role": "assistant", "content": assistant_text})

    def get_messages(self) -> list[Message]:
        return [message.copy() for message in self._messages]
