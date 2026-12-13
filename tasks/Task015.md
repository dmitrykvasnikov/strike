Task 015
[created]

# Save and restore conversations locally

Let a user resume a selected conversation after restarting Strike. Keep
the current in-memory default until the user chooses to save.

## First experiment

Save two completed turns with Unicode and multiline text in a temporary
directory. Load them in a new process and compare the next fake request
with a conversation that never left memory.

## Decisions to make

Choose a versioned format, file location and overwrite policy. Decide
how to represent the original model, tool history, instructions and
usage. Consider whether a saved file can be read by other local users.

## Completion criteria

- Preserve role order and text exactly. Exclude credentials, environment
  settings, pending operations and permissions. Explain transcript privacy.
- Validate size, version, roles and structure before replacing the current
  session. Test damaged files, interrupted saves and unsupported versions.
- Loading alone makes no requests and executes no actions. Require consent
  before forwarding history to another provider under [Task 003](Task003.md).
- Add save and resume examples to the [terminal commands](Task010.md)
  documentation and verify a new unsaved session remains independent.

[Roadmap](../docs/roadmap.md#planned-tasks) · P32, P33
