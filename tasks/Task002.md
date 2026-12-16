Task 002
[in progress]

# Let Strike read and write files and search the web

A user should be able to ask Strike to read local notes, find relevant
sources online and save a summary with links. Start with text files in a
user-selected workspace. Keep ordinary chat working when no tool is needed.

## First experiment

Use a fake client and a temporary directory. Ask for a file and simulate a
completed response containing a function call with no text. Today
`Agent.generate()` rejects that response. Recognize the call before checking
for a final answer. Validate its arguments, run the reader and send the
original call and its result with the same `call_id` in the next request.
Repeat until the model answers or a configured limit stops the turn.

[Polza's Responses reference](https://github.com/polza-ai/docs/blob/main/api-reference/responses/create.mdx)
describes stateless requests. Decide how to represent call records alongside
text messages and which records to retain after a turn. Keep the agent
reusable and isolate each session's pending calls.

## Handoff

Reproduced the failure offline with a fake client and a temporary workspace.
A completed `read_file` call for `notes.txt` with empty text raised
`Generation returned no text!`. A plain text reply passed. No reader ran.

Defined `ToolCall` and `Generation(text, calls)` (Option C) in `src/agent.py`.
Verified construction with text alone, calls alone and both together.
`Agent.generate()` now builds a generation. Session rejects pending calls
until execution is implemented. All five offline tests in `tests/test_chat.py`
pass, including preservation of two calls in order. Run them with
`PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -v`.
Implemented `Workspace.read_file(path: str)` with a 64 KiB byte limit and
UTF-8 decoding. `Tools.read_file()` translates six failure cases to
`ToolError` and preserves the original cause. All 15 tests pass.
Next, validate JSON arguments and dispatch only known tools in `Tools.execute()`.
Before Session integration, address special files, path changes between
validation and opening, and secret policy (a dummy `.env.local` was readable).
History retention remains open.

## Options to compare

- Implement local functions for reading and writing UTF-8 files. Compare
  creating a new file, replacing an existing file and applying a targeted
  edit. Decide when to show a diff or ask permission.
- Compare `web_search` (provider search with Polza fallback),
  `polza:web_search` (Polza runs the search) and a separate search API
  called by Python. Check the selected Qwen model, source links, cost,
  privacy, extra credentials and how errors appear. Execute local calls
  once and avoid rerunning searches already handled by the provider.
- Consider listing directories, searching text within files and fetching
  one source page. Pick additions only if the example workflow needs them.

## Completion criteria

- Demonstrate read, search and write together. Show the sources used and
  the destination path. Verify the saved contents in a temporary workspace.
- Enforce workspace boundaries, including symlinks. Protect secrets such
  as `.env`. Test denied writes, overwrites and paths outside the workspace.
- Treat retrieved content as data. Test a page that asks for a secret.
  Keep local content out of search queries without user authorization.
- Handle multiple calls, bad arguments, missing files, unavailable search
  and repeated calls. Bound execution time, result size and call count.
- Report completed writes even if the final reply fails. A retry must not
  silently repeat a write. Test this separately from conversation rollback.
- Document tool permissions, limits, search setup and an example in
  [the setup guide](../docs/install.md). Record agreed choices in decisions.
