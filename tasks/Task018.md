Task 018
[created]

# Give each session its own instructions

Let a user ask one session to act as a Python tutor and another as a
reviewer while both share an Agent. Keep guidance separate from chat
messages and credentials.

## First experiment

Send the same question through two sessions with distinct guidance.
Capture both requests, edit one session's instructions, then repeat.
Check that the other session and the shared agent are unchanged.

## Decisions to make

Choose where instructions live and how to include them in each stateless
request. Decide what happens on reset, [model switch](Task003.md),
[restore](Task015.md) and [fork](Task016.md).

## Completion criteria

- Provide local ways to inspect, set, replace and clear guidance. Editing
  instructions alone makes no request and creates no conversation turn.
- Verify the current instructions reach each applicable request exactly
  once, including follow-ups. Test an empty instruction and a failed turn.
- Keep imported messages and tool results separate from user-configured
  guidance. Instructions cannot grant permissions or raise budgets.
- Document the lifecycle with a two-session example and explain what the
  configured provider receives.

[Roadmap](../docs/roadmap.md#planned-tasks) · P65
