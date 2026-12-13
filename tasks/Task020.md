Task 020
[created]

# Inspect how Strike executes a turn

Give learners a local view of the steps between a question and the
committed answer. Start with plain chat and extend it when [tools](Task002.md)
and [usage](Task004.md) are available.

## First experiment

Trace a successful turn and a failed retry with a scripted client.
Compare the request preview with the recorded messages. Then simulate
two requests separated by a file read and show them under one turn.

## Decisions to make

Choose how to represent events, how long to keep them and which details
require explicit inspection. Separate time spent waiting for the model,
running tools and waiting for the user.

## Completion criteria

- Use [local commands](Task010.md) to inspect a turn without sending a
  request, changing history or replaying an action.
- Show event order, final outcome and whether history changed. Distinguish
  requests from turns and display reported usage once per request.
- Keep credentials out of the view. Hide private text and tool contents
  by default. Isolate traces by session and avoid automatic disk logging.
- Test durations with a controllable clock. Include a documented example
  of a tool succeeding before a final reply fails.

[Roadmap](../docs/roadmap.md#planned-tasks) · P14, P70, P71, P74
