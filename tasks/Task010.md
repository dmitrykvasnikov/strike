Task 010
[created]

# Handle terminal commands locally

Make commands discoverable and prevent a mistyped command from sending
an unintended paid request. Keep command handling outside Agent.

## First experiment

Run a fake session through a chat message, /help, /history, an unknown
command, /new, another message and /quit. Inspect every model request.

## Decisions to make

Choose how to parse arguments and escape a literal leading slash.
Compare a simple dispatcher with a command registry. Leave room for
[model selection](Task003.md) and [usage reports](Task004.md).

## Completion criteria

- List supported commands and examples in /help. Handle invalid names and
  arguments locally with a useful explanation.
- Show only successful turns from the active session in /history. Make
  /new start an empty conversation without affecting other sessions.
- Test that only the two chat messages in the experiment reach the client.
  Verify literal slash text, blank lines, EOF and interrupts separately.
- Document the commands and what a reset does to any available usage data.

[Roadmap](../docs/roadmap.md#planned-tasks) · P11, P12, P13
