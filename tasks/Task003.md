Task 003
[created]

# Load multiple model profiles from JSON and switch inside Strike

Let a user configure at least two models, see the active model, list the
alternatives and switch without restarting Strike. Keep credentials in
environment variables. A shareable JSON example must contain no secrets.

## First experiment

Sketch a JSON file with a default profile and two named entries. Start
with two model IDs on one provider. Use a fake client to verify which
model receives each request before and after a switch. Test an invalid
selection between two valid messages.

## Decisions to make

- Choose the file location, schema and startup precedence. Decide whether
  the existing `MODEL` setting remains a fallback when JSON is absent.
  If providers differ, bind each base URL to its own credential reference.
- Compare terminal commands such as `/models` and `/model NAME` with an
  interactive picker. Decide whether the selection lasts after restart.
- Choose a history policy. A fresh conversation on switch matches today's
  restart behavior. Separate histories per profile allow switching back.
  Explain the choice before switching and require explicit consent before
  forwarding old messages or tool results to another provider.
- Decide how to check tool support and handle a model without search or
  function calling. Keep model identity available for [usage reporting](Task004.md).

## Completion criteria

- Load a documented example with at least two profiles. Display the active
  profile at startup and after a successful switch. Handle commands locally.
- Explain malformed JSON, duplicate names, unknown defaults, missing
  credentials and unknown selections without exposing secrets. A failed
  switch leaves the working session and its history intact.
- Verify the selected model on the next request and the documented history
  behavior when switching back. Switching one session must not change a
  shared agent used by another session. Close unused clients safely.
- Document the JSON example, migration from `.env`, switching commands and
  history policy in [the setup guide](../docs/install.md).
