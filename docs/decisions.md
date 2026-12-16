# Strike design decisions

## Configuration and provider

Use Python classes for the domain model and `uv` for dependencies. The first
provider is Polza.ai through the OpenAI Responses API.

For [Task 001](../tasks/Task001.md), load the API key, base URL, and model
from `.env` at startup. Startup code uses the key and base URL to configure
the client with `max_retries=0`, then calls `Agent(model, client)`. Passing
the client into the constructor (dependency injection) keeps configuration
outside the agent and lets tests supply a fake client without network calls.
Keeping file access separate also leaves room for JSON model profiles later.
Secrets stay in `.env` and out of Git.

## One agent can run several independent sessions

We chose three classes (Option C in the original discussion).

| Class | Responsibility |
| --- | --- |
| `Agent` | Holds the model and configured client. Generates a reply from the conversation it receives. The same agent can serve multiple sessions. |
| `Conversation` | Keeps the ordered messages for one chat in memory. Each message has a role and text. |
| `Session` | Connects an agent to its own conversation and coordinates each turn. It will also own execution state as Strike grows. |

For example, two sessions can use the same developer agent. One discusses
authentication and the other discusses storage. Each sees only its own history.
This is why the reusable agent has no conversation history of its own.

For Task 001, `Session(agent)` creates a fresh `Conversation()` in its
constructor (Option A). Callers can share the agent without accidentally
sharing a conversation.

### How a text turn works

1. The terminal loop reads a line and calls `session.chat(text)`.
2. The session supplies the previous messages and the new user message to
   the agent. The agent sends them in the Responses API `input`.
3. After a successful reply, the conversation contains both sides of the
   turn. The session returns the reply for the terminal loop to print.

[Polza's Responses API documentation](https://github.com/polza-ai/docs/blob/main/api-reference/responses/create.mdx)
describes a stateless endpoint. It does not support `previous_response_id`,
`conversation`, or `store`. Strike must send the relevant history on each
request. For the first chat loop, send the full history and keep it only
until the program exits.

## Planned work

The current release supports one model per process and text chat. The
following tasks describe goals. Their design questions remain open.

| Task | What changes for the user |
| --- | --- |
| [002 — Tool calling](../tasks/Task002.md) | Read and write workspace files and search the web. |
| [003 — Model profiles](../tasks/Task003.md) | Configure models in JSON and switch inside Strike. |
| [004 — Usage and cost](../tasks/Task004.md) | See token counts and costs per turn and across a session. |

The [roadmap](roadmap.md#planned-tasks) links Tasks 005–020 to the full
list of 100 proposals. The task files track selected work. The remaining
ideas and release milestones are suggestions for future planning.

One turn may eventually involve several model requests. Keep that
distinction in mind when designing tool calls and cost reporting.

## Future direction — hierarchical supervision

The hierarchy belongs to **sessions**. A supervisor session can start child
sessions, assign work, send instructions, check progress, wait for results,
and cancel work. A child may eventually supervise children of its own.
The root session has no parent. Multiple children can reuse one agent definition.

Each child has its own conversation. The parent supplies the task and relevant
context explicitly. The child reports its result back to the parent. This lets
the supervisor coordinate work without copying every conversation into every
other session.

The model requests actions through tools. Strike's Python code creates and
manages sessions and can enforce limits on nesting, concurrency, time, and
token use. These capabilities are future work. Task 001 needs one session
and a plain text chat loop.

## Task 001 — messages, configuration changes and failures

- Keep messages as dictionaries with `role` and `content` so they can be
  sent directly as text input. Revisit a Message class if messages need
  behavior of their own.
- Restart Strike to change the model, base URL or API key. A restart starts
  an empty conversation and avoids sending old history to a new provider.
- Session builds a temporary list with the new user message. Only append
  both messages to Conversation after receiving a complete, nonempty text
  reply. This prevents a repeated question from appearing twice after a
  failed attempt.
- Set `max_retries=0` on the SDK client so retries are explicit. On request
  failure or an unusable reply, show a short error without credentials and
  return to the prompt. The user can retry manually.
- `Agent.generate()` returns usable text or raises `AgentError` (Option C).
  This lets the terminal handle request failures and unusable replies
  without knowing SDK exception types. Session can let the exception
  propagate before committing the turn.

## Task 002 — generation results

We chose a domain dataclass `Generation` (Option C) with `text: str` and
`calls: list[ToolCall]`. A single model response can contain both. The
agent will translate SDK objects into these records so the session can
handle pending calls without depending on SDK types. This will replace
the text-only return type of `Agent.generate()` from Task 001.

## Task 002 — workspace

We chose a `Workspace(root)` class (Option B). The user selects the root
once. The model supplies a relative path to `read_file(path)`. Keeping
path checks in Workspace lets future file operations share the same rules.

## Task 002 — file tool errors

`Workspace` raises Python filesystem and decoding errors. `Tools.read_file()`
translates them to `ToolError` with a controlled message so local paths stay
out of model input. Exception chaining preserves the cause for local debugging.
