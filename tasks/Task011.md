Task 011
[created]

# Give actionable errors and safe diagnostics

Help a user decide whether to check settings, wait or try a question
again. Preserve the [AgentError boundary](../docs/decisions.md) so the
terminal can handle errors independently of the provider.

## First experiment

Simulate rejected credentials, a temporary limit, a timeout after
dispatch and a malformed response. Follow each failure with a successful
turn and inspect the input sent on recovery.

## Decisions to make

Choose error categories, a timeout policy and which diagnostic details
can safely appear. Account for [tool calls](Task002.md) that lack text
and for charges reported on failures in [Task 004](Task004.md).

## Completion criteria

- Give each failure an appropriate next step. Explain uncertain completion
  or billing after a lost connection. Never retry automatically.
- Keep the prompt usable and preserve completed history. Distinguish
  incomplete or blank replies from legitimate intermediate results.
- Verify dummy credentials, provider payloads and private chat text stay
  out of diagnostics. Use a simulated clock or client for timeout tests.
- Document common failures and a minimal example a user can share safely.

[Roadmap](../docs/roadmap.md#planned-tasks) · P21, P22, P27, P28, P29
