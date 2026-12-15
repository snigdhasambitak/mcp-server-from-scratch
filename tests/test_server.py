import re

import pytest
from mcp import Client

from server import RUNBOOKS, mcp

pytestmark = pytest.mark.anyio


@pytest.fixture
def anyio_backend():
    return "asyncio"


async def test_speaks_the_2026_07_28_protocol():
    async with Client(mcp) as client:
        assert client.protocol_version == "2026-07-28"


async def test_search_returns_runbook_addresses():
    async with Client(mcp) as client:
        result = await client.call_tool("search_runbooks", {"query": "certificate"})
        assert result.structured_content == {"result": ["runbook://certificate-expiry"]}


async def test_search_needs_every_word():
    async with Client(mcp) as client:
        result = await client.call_tool("search_runbooks", {"query": "certificate latency"})
        assert result.structured_content == {"result": []}


async def test_reads_a_runbook():
    async with Client(mcp) as client:
        result = await client.read_resource("runbook://disk-full")
        assert result.contents[0].text.startswith("# Disk full on a node")


@pytest.mark.parametrize("name", sorted(p.stem for p in RUNBOOKS.glob("*.md")))
async def test_runbook_shows_when_it_was_last_updated(name):
    async with Client(mcp) as client:
        result = await client.read_resource(f"runbook://{name}")
        assert re.search(r"^Last updated: \d{4}-\d{2}-\d{2}$", result.contents[0].text, re.M)


async def test_unknown_runbook_is_an_error():
    async with Client(mcp) as client:
        with pytest.raises(Exception, match="No runbook named nope"):
            await client.read_resource("runbook://nope")


async def test_triage_prompt_names_the_alert():
    async with Client(mcp) as client:
        result = await client.get_prompt("triage", {"alert": "NodeDiskUsageHigh"})
        assert "NodeDiskUsageHigh" in result.messages[0].content.text
