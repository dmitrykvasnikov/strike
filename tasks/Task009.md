Task 009
[created]

# Validate live settings and provide an example environment file

Help users identify configuration errors before contacting the provider.
Keep the three settings from [Task 001](Task001.md) easy to discover.

## First experiment

Copy a new `.env.example` with inert placeholders into a temporary checkout.
Test untouched values, blank fields, a malformed destination and a complete
synthetic configuration. Capture both normal output and errors.

## Decisions to make

Decide which URL forms to accept, how to handle a future local provider
and how to share validation with [model profiles](Task003.md). Choose
what to show before the first live request.

## Completion criteria

- Track the example only. Verify local credentials remain ignored. Report
  all invalid field names together without printing their values.
- Reject placeholder settings and URLs containing credentials before
  creating a live client. Display the model and a sanitized destination.
- Explain that prior successful turns travel with the next question and
  charges may apply. Ensure [demo mode](Task007.md) works without settings.
- Test with distinctive dummy secrets and confirm none appear in output.
  Keep [setup instructions](../docs/install.md) and the example aligned.

[Roadmap](../docs/roadmap.md#planned-tasks) · P05, P06, P23
