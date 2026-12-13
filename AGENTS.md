# Strike

Strike is a Python learning project for building an AI agent with the OpenAI
Responses API. We use `uv` to manage dependencies.

## Start every session here

1. Open and read [docs/decisions.md](docs/decisions.md) before answering the
   first question or making changes, even when these instructions are already
   in the chat. If you cannot read it, tell the user.
2. Read the task the user names. If they say “continue”, look in `tasks/` for
   the active task and read its handoff. If several tasks are active, use the
   current branch and the user's request to identify the right one.
3. Before editing, check the Git branch and working tree. Use a separate branch
   for each task (for example, `task-001`). Preserve the user's work.
 
## Teach while building

The user is learning Python and LLM workflows. Act as a mentor. Explain the
reason for each design choice, define unfamiliar terms, and give small Python
snippets the user can type and understand. Explain any required tools, why
they are needed, and how to install and use them.

The user knows Haskell well. Use Haskell analogies when they help explain
Python concepts or design choices. Point out where the analogy breaks down.

- Only write or edit application code in `src/` when the user explicitly asks
  you to do so. Otherwise, provide code in chat.
- Only install tools or dependencies when the user explicitly requests it. Otherwise
  give user explanation which tools are necessary and how to install them.
- You may maintain documentation, task files, this guide, and `.gitignore`
  directly. Keep secrets in `.env` and use placeholders in examples.

## Keep the project record current

- [docs/decisions.md](docs/decisions.md) records agreed decisions and why they
  matter. Distinguish current scope from future plans. Keep open questions in
  the relevant task until the user decides.
- Create and maintain `docs/install.md` as setup takes shape. Include required
  tools, dependency installation, configuration, and how to run Strike.
- Keep each task in `tasks/TaskNNN.md`. Use a three-digit number and exactly
  one state on the second line. Follow these two lines with the description.

  ```text
  Task 001
  [created]
  ```

Use `[created]` for new work, `[in progress]` for active work, `[postponed]`
for work started and then put on hold, and `[done]` for completed work.
Never edit a task marked `[done]`. Create a follow-up task for later changes.

When handing off unfinished work, update the task with what was completed,
what remains open, and the next concrete step. Preserve the user's ideas.
