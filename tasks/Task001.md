Task 001
[done]

# Build a terminal chat that remembers earlier turns

Use Polza.ai through the OpenAI Responses API. Start with one text conversation
in memory. Tools, child sessions, saved chats, and JSON model profiles come later.

## Outcome

The user implemented the terminal chat and reported a successful live
test with Qwen. See [setup](../docs/install.md), [design decisions](../docs/decisions.md)
and [project updates](../docs/update.md).

Offline checks with the saved code verified that the follow-up request
includes the first user message and assistant reply. After an incomplete
reply, a manual retry sent the same history without duplicating the question.
Two sessions sharing an agent kept independent histories. Blank input,
`/quit`, EOF and Ctrl+C caused no extra requests.

Startup checks covered missing and blank settings, disabled retries and
client cleanup. Agent checks covered timeouts, unusable replies and
preservation of valid text formatting.

## Completion criteria

- The user can set the API key, base URL, and model in `.env` and follow
  `docs/install.md` to start Strike.
- The terminal accepts messages and prints replies until the user exits.
- After “My name is Dmitry”, the follow-up “What is my name?” can be
  answered from the conversation history.
- A fresh session starts with an empty history, even with the same agent.
