# Strike setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) to manage
the project. Strike requires Python 3.14 or newer. Run these commands from
the repository root.

## Set up a checkout

```sh
uv --version
uv sync --locked
.venv/bin/python --version
.venv/bin/python -c "import openai; from openai import OpenAI; print(openai.__version__)"
```

`uv sync --locked` creates or updates the project's isolated environment
in `.venv/` using the versions in `uv.lock`. It stops if the lockfile is
out of date. The last command verifies the SDK import without an API key
or a network request.

The [OpenAI Python SDK](https://github.com/openai/openai-python) is already
declared in `pyproject.toml`. See [project updates](update.md) for how to
upgrade it.

## Configuration and running Strike

Keep `.env` and `.venv/` out of Git. Both are ignored. In the repository
root, use these names in `.env`, replacing the placeholders with your
Polza settings.

```dotenv
API_KEY=your-api-key
BASE_URL=https://example.invalid/v1
MODEL=your-model-id
```

Start Strike from the repository root.

```sh
uv run --env-file .env python src/main.py
```

At the `You:` prompt, enter a message and press Enter. Each nonblank
message other than `/quit` sends the conversation to the configured provider
and may incur charges. Try “My name is Dmitry” followed by “What is my name?”
in the same session.

If a request fails, type the message again to retry. Strike keeps only
successful turns. Exit with `/quit`, Ctrl+D at an empty prompt or Ctrl+C.
Restart to load changed settings and begin with empty history.

## Planned features

The current chat needs only the three settings above. [Tool calling and
search](../tasks/Task002.md), [JSON profiles and model switching](../tasks/Task003.md)
and [usage and cost reporting](../tasks/Task004.md) are planned. No additional
packages, search keys or JSON files are needed for the current version.

## Check history offline

To try conversation history locally without credentials, start Python
from the repository root with `.venv/bin/python`, then enter the following.

```python
from src.conversation import Conversation

chat = Conversation()
chat.add_turn("My name is Dmitry", "Hello, Dmitry!")
print(chat.get_messages())
```

You should see the user and assistant messages in order. Use `exit()` to quit.
