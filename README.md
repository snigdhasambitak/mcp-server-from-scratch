# mcp-server-from-scratch

A first MCP server on the current MCP spec (2026-07-28). It lets an AI assistant search and read on-call runbooks: one tool, one resource and one prompt, in about 40 lines of Python.

Walkthrough: [MCP Crash Course: What It Is, How It Differs From an API, and Your First Server](https://snigdhasambit.com/blog/mcp-server-from-scratch/)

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
uv run pytest -q            # 6 passed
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
