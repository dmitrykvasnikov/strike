# Strike design decisions

## Configuration and provider

Use Python classes for the domain model and `uv` for dependencies. The first
provider is Polza.ai through the OpenAI Responses API.

For [Task 001](../tasks/Task001.md), load the API key, base URL, and model
from `.env` at startup and pass them to the agent. Keeping file access outside
the agent lets us add a JSON file for multiple model profiles later. Secrets
stay in `.env` and out of Git.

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
