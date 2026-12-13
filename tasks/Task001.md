Task 001
[in progress]

# Build a terminal chat that remembers earlier turns

Use Polza.ai through the OpenAI Responses API. Start with one text conversation
in memory. Tools, child sessions, saved chats, and JSON model profiles come later.

## Handoff

We agreed on the responsibilities of `Agent`, `Conversation`, and `Session`.
See [the design decisions](../docs/decisions.md) for the reasoning and the
future supervisor model. The design discussion is complete. Project setup
and Python implementation have not started.

**Resume here.** Walk through two turns on paper with the user. Show what
`Conversation` holds after each turn, then help the user write that class
first. Provide snippets in chat. The user wants to write the Python code.

## Open questions

- Should messages start as dictionaries with `role` and `content`, or have
  their own `Message` class?
- The user wants to change the model, base URL, and API key. Which changes
  should be possible during a session, and what happens to existing history?

## Completion criteria

- The user can set the API key, base URL, and model in `.env` and follow
  `docs/install.md` to start Strike.
- The terminal accepts messages and prints replies until the user exits.
- After “My name is Dmitry”, the follow-up “What is my name?” can be
  answered from the conversation history.
- A fresh session starts with an empty history, even with the same agent.
