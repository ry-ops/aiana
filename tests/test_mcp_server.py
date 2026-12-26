"""The MCP server starts and lists its tools with the mcp version that pyproject.toml allows."""

import asyncio

from mcp.types import ListToolsRequest

from aiana.mcp import server as aiana_server


def test_server_starts_and_lists_tools(monkeypatch, tmp_path):
    monkeypatch.setenv("HOME", str(tmp_path))
    # Nothing listens on port 1, so the test never touches a real Redis or Qdrant.
    monkeypatch.setenv("REDIS_URL", "redis://127.0.0.1:1")
    monkeypatch.setenv("QDRANT_URL", "http://127.0.0.1:1")
    monkeypatch.setattr("aiana.embeddings.get_embedder", lambda *a, **k: None)
    app = aiana_server.AianaMCPServer()
    handler = app.server.request_handlers[ListToolsRequest]
    tools = asyncio.run(handler(ListToolsRequest(method="tools/list"))).root.tools
    assert "memory_search" in {t.name for t in tools}
    assert len(tools) == 9
