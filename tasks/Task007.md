Task 007
[created]

# Offer a two-turn demo without an API key

Let visitors experience session memory before they configure a provider.
Use the real terminal, Session and Conversation with simulated responses.

## First experiment

Reuse the [offline tests](Task006.md) to script “My name is Ada” and
“What is my name?”. Derive the second answer from the messages received
so that a broken history changes the result. Repeat with another name.

## Decisions to make

Choose a launch option and a short prompt guide. Decide how the demo
responds to input outside the example and how to share test support
without importing the test suite at runtime.

## Completion criteria

- Run the installed demo with no settings or network. Clearly label it as
  simulated and ensure unsupported input never starts live chat.
- Verify a new session forgets the name. Cover blank input, quit and EOF.
- Test demo mode with dummy live credentials present and assert that no
  provider client is opened. Verify live mode still requires settings.
- Add a reproducible example to [the setup guide](../docs/install.md).

[Roadmap](../docs/roadmap.md#planned-tasks) · P03
