"""The first version: one tool that searches the runbooks. server.py is the improved one."""
from pathlib import Path

from mcp.server import MCPServer

RUNBOOKS = Path(__file__).parent / "runbooks"

mcp = MCPServer("runbooks")


@mcp.tool()
def search_runbooks(query: str) -> list[str]:
    """Find runbooks that mention the query."""
    return sorted(p.stem for p in RUNBOOKS.glob("*.md") if query.lower() in p.read_text().lower())


if __name__ == "__main__":
    mcp.run()
