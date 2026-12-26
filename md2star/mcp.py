"""
md2star: Model Context Protocol (MCP) surface.

Adapter that exposes the FastAPI app defined in :mod:`md2star.api` as MCP tools,
so an MCP-aware client (Claude Desktop, custom agents, IDE integrations, …) can
call ``health`` / ``doctor`` / ``convert`` as first-class tools. Uses
:mod:`fastmcp` (https://github.com/tadata-org/fastmcp), one line wraps
the whole existing HTTP surface, so the route definitions are never duplicated.

Install the extra to pull in ``fastmcp``::

    pip install 'md2star[api,mcp]'

Then run the MCP server::

    md2star-mcp                     # entry point (see pyproject)
    # or, equivalently:
    python -m md2star.mcp

Usage Example
-------------
>>> # Register the MCP endpoint in your client. It publishes every route
>>> # defined in md2star.api (health / doctor / convert) with the same
>>> # argument names as the FastAPI endpoints.

Author
------
Warith Harchaoui, Ph.D., https://linkedin.com/in/warith-harchaoui/
"""

from __future__ import annotations

import os
import sys
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any

try:
    from fastmcp import FastMCP
except ImportError as exc:  # pragma: no cover
    _msg = "The MCP surface requires the [mcp] extra. Install with: pip install 'md2star[api,mcp]'"
    # Run as the console script, a traceback would bury this one useful line;
    # a library import keeps the ImportError its callers catch.
    if os.path.basename(sys.argv[0]).startswith("md2star-mcp"):
        raise SystemExit(_msg) from None
    raise ImportError(_msg) from exc

# Reuse the exact same FastAPI app — MCP is a thin wrapper on top.
from .api import app

# ``FastMCP`` mounts an MCP endpoint on the existing FastAPI app; we store the
# wrapped instance at module scope so downstream code (tests, ASGI runners) can
# access both the FastAPI app and the MCP handler.
mcp = FastMCP.from_fastapi(
    app=app,
    name="md2star",
    instructions=(
        "md2star MCP tools: check the environment (doctor) and convert Markdown "
        "to DOCX / PPTX / PDF via Pandoc."
    ),
)
_mcp_app = mcp.http_app(path="/mcp", json_response=True)
_orig_lifespan = app.router.lifespan_context


@asynccontextmanager
async def _mcp_lifespan(target_app: Any) -> AsyncIterator[None]:
    """Run the API's own lifespan and FastMCP's together, the MCP one inside.

    FastMCP's session manager only starts in its app's lifespan, which a mounted
    sub-app never gets: without this wrapper ``/mcp`` has no session manager
    to serve its requests.
    """
    async with _orig_lifespan(target_app):
        async with _mcp_app.lifespan(target_app):
            yield


app.router.lifespan_context = _mcp_lifespan
for _route in _mcp_app.routes:
    app.router.routes.append(_route)


def main(argv: list[str] | None = None) -> None:
    """Entry point for the ``md2star-mcp`` console script.

    Boots the FastAPI app (which now serves both the ``/…`` HTTP routes and the
    MCP endpoint) with ``uvicorn`` in single-worker mode. Meant for local /
    container usage; behind a real load balancer, run ``uvicorn`` / ``gunicorn``
    directly against :data:`md2star.api.app`. Host and port come from
    ``--host`` / ``--port`` or ``MD2STAR_HOST`` / ``MD2STAR_PORT``. A click
    command, so ``--help`` answers instead of starting the server.
    """
    import click

    @click.command(context_settings={"help_option_names": ["-h", "--help"]})
    @click.option("--host", envvar="MD2STAR_HOST", default="0.0.0.0", show_default=True)
    @click.option("--port", envvar="MD2STAR_PORT", default=8008, type=int, show_default=True)
    def serve(host: str, port: int) -> None:
        """Serve the md2star HTTP API and its MCP endpoint (/mcp)."""
        import uvicorn

        uvicorn.run(app, host=host, port=port, workers=1)

    serve.main(args=argv, prog_name="md2star-mcp")


if __name__ == "__main__":  # pragma: no cover
    main()
