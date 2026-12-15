# mcp-server-from-scratch

A first MCP server on the current MCP spec (2026-07-28). It lets an AI assistant search and read on-call runbooks: one tool, one resource and one prompt, in about 40 lines of Python.

Walkthrough: [MCP Crash Course: What It Is, How It Differs From an API, and Your First Server](https://snigdhasambit.com/blog/mcp-server-from-scratch/)

## What the server does

Your team keeps runbooks: short notes on what to do when an alert fires. This server lets any MCP client, such as Claude Code, find and read them itself, so you stop pasting them into the chat.

| Offers | Name | What it does |
| --- | --- | --- |
| Tool, chosen by the model | `search_runbooks(query)` | Returns the `runbook://` address of every runbook that mentions all words of the query |
| Resource, chosen by the app or user | `runbook://{name}` | Returns the full Markdown of one runbook |
| Prompt, chosen by the user | `triage(alert)` | Asks the assistant to find the runbook for an alert and give the first step |

Example: you ask "CertificateExpiresSoon is firing, what do I do first?". The assistant calls `search_runbooks`, gets `runbook://certificate-expiry`, reads it and answers with step 1: `kubectl get certificate -A`.

Every runbook has a `Last updated` line, and the server tells the assistant to warn you when that date is more than a year old.

## What is in it

| Path | What it is |
| --- | --- |
| `basic.py` | The first version: one tool, 15 lines |
| `server.py` | The improved server: `search_runbooks` tool, `runbook://{name}` resource, `triage` prompt |
| `runbooks/` | Three example runbooks in Markdown |
| `tests/test_server.py` | Tests with the SDK's in-process client, including the negotiated protocol version |

## Run it

You need [uv](https://docs.astral.sh/uv/). It installs Python 3.13 and the `mcp` 2.3.0 SDK for you.

```sh
uv run pytest -q            # 9 passed
uv run server.py            # stdio, for Claude Code and other local clients
uv run server.py --http     # Streamable HTTP on http://127.0.0.1:8765/mcp
```

Add it to Claude Code:

```sh
claude mcp add --transport stdio runbooks -- uv run --directory "$PWD" server.py
```

Then ask: "CertificateExpiresSoon is firing. Which runbook covers it, and what is the first step?"

## License

MIT
