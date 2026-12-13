Task 012
[created]

# Run offline checks on contributions

Use continuous integration to check proposed changes automatically. A
contributor should be able to reproduce a failed check locally.

## First experiment

Rehearse a fresh checkout with locked dependencies, no local settings
and no provider secrets. Run [the tests](Task006.md) and a scripted
[demo](Task007.md) including a follow-up question and clean exit.

## Decisions to make

Choose a CI service, triggers and an initial supported Python version.
Decide how to detect an empty test run and distinguish setup failures
from failed assertions.

## Completion criteria

- Check the locked environment and run the documented offline checks on
  proposed changes with minimal permissions and no provider credentials.
- Demonstrate that a failing assertion and zero discovered tests each fail
  the check. Verify a clean run passes after restoring the suite.
- Keep simulated input synthetic and prevent live provider requests.
- Document the checks, how to read failures and the local equivalents.

[Roadmap](../docs/roadmap.md#planned-tasks) · P09
