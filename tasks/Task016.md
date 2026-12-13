Task 016
[created]

# Branch a conversation at an earlier turn

Let a user explore two solutions from the same discussion. Reuse the
agent while keeping each branch's history independent.

## First experiment

Create three completed turns and fork after turn two. Ask a different
question on each branch. Compare captured inputs and verify that the
child never sees the original third turn.

## Decisions to make

Choose how to identify and switch branches with [local commands](Task010.md).
Decide what to copy from instructions and context settings, how to
account for shared history and whether [saved chats](Task015.md) retain
branch metadata.

## Completion criteria

- Support a fork at the start and at the latest complete turn. Reject an
  invalid position without changing the active conversation.
- Test independent replies, failures and resets on both sides. Keep full
  tool exchanges together and never replay file operations on a fork.
- Make switching and branching local. Preserve recorded charges without
  billing or counting the shared prefix twice in aggregate reports.
- Document a two-branch example and explain how a fork differs from
  delegating work to a supervisor's child session.

[Roadmap](../docs/roadmap.md#planned-tasks) · P34
