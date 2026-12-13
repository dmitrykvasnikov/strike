Task 017
[created]

# Manage how much history reaches the model

Help users understand and control growing requests. Separate the full
local conversation from the messages selected for one request.

## First experiment

Use a fake model with a small context allowance. Compare full history
and a recent-turn policy on identical questions. Inspect which facts
remain available and whether the stored conversation changes.

## Decisions to make

Choose how to estimate size, reserve output space and handle an unknown
model limit. Compare recent turns, pinned facts and reviewed summaries.
Start with one predictable policy and leave optional strategies for
follow-up work.

## Completion criteria

- Keep full history as the default. Let the user preview exclusions and
  return to the full local conversation. Label approximate counts.
- Keep instructions, the new question and complete tool exchanges intact.
  Explain when essential input alone exceeds the allowance.
- Test exact boundaries, an unknown limit, a model change and independent
  sessions. Use [usage data](Task004.md) where available.
- Document the trade-off between cost and recall. If summaries use another
  request, disclose it and allow review before applying the summary.

[Roadmap](../docs/roadmap.md#planned-tasks) · P37, P38, P39, P40
