Task 006
[created]

# Automate the offline checks from Task 001

Capture the behavior of [the first chat loop](Task001.md) before adding
tools. Start with [the package layout](Task005.md) so contributors can
run the tests from a clean checkout.

## First experiment

Use a fake client that records each request and returns a success, an
incomplete response and another success. Retry the second question. The
last two inputs should match exactly. See the [example test](../docs/roadmap.md#a-first-test-to-type).

## Decisions to make

Compare a small scripted fake with a recording mock. Choose a test runner
and decide which reusable pieces could also support [the demo](Task007.md).

## Completion criteria

- Check exact message order, preservation of formatting, defensive copies
  and independent sessions sharing one agent.
- Cover blank replies, incomplete output and request failures. Ensure a
  failed turn adds no history and makes no automatic retry.
- Exercise missing settings, blank input, quit, EOF, interrupts and client
  cleanup. Fail on unexpected network access.
- Document one command that discovers and runs the suite without a key.
  Temporarily break an assertion to confirm the command reports failure.

[Roadmap](../docs/roadmap.md#planned-tasks) · P02, P26
