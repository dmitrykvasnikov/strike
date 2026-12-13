Task 014
[created]

# Stream replies in the terminal

Show the first part of an answer as it arrives. Preserve the rule that
only complete, usable replies enter Conversation.

## First experiment

Simulate a stream containing two text fragments and a completion event.
Then disconnect after the second fragment. Compare terminal output,
stored history and the next request in the two runs.

## Decisions to make

Check support for the selected provider and model. Choose how to pass
fragments to the terminal, how to cancel and how to handle an unsupported
stream without silently sending another request.

## Completion criteria

- Show fragments in order without duplicating the final text. Preserve
  whitespace and handle an empty or incomplete stream.
- Mark partial output clearly. Release the stream on cancellation or
  failure and return to a usable prompt with unchanged history.
- Record a successful reply once. When [usage](Task004.md) is available,
  count each request once even if interrupted. Keep [tool calls](Task002.md)
  separate from visible text and wait for complete arguments.
- Test offline with controlled events. Document cancellation, possible
  charges and the behavior of ordinary chat.

[Roadmap](../docs/roadmap.md#planned-tasks) · P18, P17
