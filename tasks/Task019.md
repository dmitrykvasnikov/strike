Task 019
[created]

# Enforce session spending limits

Use [Task 004](Task004.md) totals to decide whether Strike may start
another request. Explain the difference between a threshold checked
before dispatch and a guaranteed maximum charge.

## First experiment

Set a synthetic RUB 0.10 threshold. Simulate charges of RUB 0.03 and
RUB 0.07. Assert the next request never reaches the client. Repeat with
an unknown charge and with a final charge that exceeds the threshold.

## Decisions to make

Choose how to configure and change limits, what to do with unknown
costs and how to handle multiple currencies. Consider a separate output
allowance where supported. Define reset and model-switch behavior.

## Completion criteria

- Check before each dispatch, including tool follow-ups and manual retries.
  Count billed failures even when Conversation rolls back.
- Use precise amounts and keep currencies separate. Test zero, missing
  usage, a threshold reached mid-turn and two independent sessions.
- Show why a request stopped and what the user can do. Preserve completed
  tool actions and distinguish known spending from estimates.
- Document possible overshoot and how a user can inspect the active limit.
  A model or tool response cannot change the limit.

[Roadmap](../docs/roadmap.md#planned-tasks) · P66, P67
