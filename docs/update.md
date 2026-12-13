# Strike updates

## 2026-12-13 — Task 001

- Added the OpenAI Python SDK with `uv add openai`. The project requires
  `openai>=3.68.0`. The lockfile and installed SDK both report 3.68.0.
- `Conversation` stores complete turns and returns copies of its messages.
  Checks passed for two turns, independent histories and editing a copy.
- `Agent` raises `AgentError` on request failures, incomplete generation
  and blank replies. `Session` records a turn only after success.
- The terminal loads settings at startup, supports manual retries and exits
  on `/quit`, EOF or Ctrl+C. The user confirmed live chat with Qwen.

See the [Task 001 outcome](../tasks/Task001.md) for offline checks and
the [setup guide](install.md) to run Strike.

## Update a checkout

After pulling changes to the dependency files, run `uv sync --locked`
from the repository root. Follow the [setup guide](install.md) to verify
the SDK import.

## Upgrade the SDK intentionally

To select a newer SDK within the project's version constraints, run these
commands from the repository root.

```sh
uv lock --upgrade-package openai
git diff -- uv.lock
uv sync --locked
.venv/bin/python -c "import openai; print(openai.__version__)"
```

Review the lockfile changes and rerun the agent checks before committing.
Track `uv.lock` together with `pyproject.toml` so other checkouts can
reproduce the environment. See [uv locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/).
