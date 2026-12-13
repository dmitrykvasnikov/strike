Task 005
[created]

# Package Strike so imports work outside the checkout

Make the terminal and future tests import the same code. The script works
today, but importing `src.session` from the repository root fails when
Python tries to find the top-level module `agent`.

## First experiment

Try a `src/strike/` package in a disposable checkout. From a different
directory, import Session and run a two-turn conversation with a fake
client. Use the same environment for the terminal entry point.

## Decisions to make

Compare a module invocation and a short executable command. Choose a
package layout, build configuration and whether to keep the old launcher.

## Completion criteria

- Import Agent, Conversation and Session outside the checkout without
  changing the import path or requiring credentials.
- Start chat through the documented entry point. Preserve configuration,
  client cleanup, manual retries and independent session histories.
- Verify setup from a clean locked checkout. Update [installation](../docs/install.md)
  and the offline example. Leave public distribution for later.

[Roadmap](../docs/roadmap.md#planned-tasks) · P01
