"""Expose the root agent via A2A using uvicorn.

This module wraps `post_agent.agent.root_agent` with the ADK A2A adapter
so other agents can invoke it over HTTP using the A2A protocol.

Usage examples:
  - Run via uvicorn import path (recommended):
      uvicorn post_agent.a2a_expose:a2a_app --host 0.0.0.0 --port 8001

  - Or run as a script:
      python -m post_agent.a2a_expose

After starting, the generated agent card is available at:
  http://<host>:<port>/.well-known/agent-card.json
"""

import os
from pathlib import Path
from typing import Optional

from google.adk.a2a.utils.agent_to_a2a import to_a2a

from .agent import root_agent


def _env_int(name: str, default: int) -> int:
    value = os.getenv(name)
    if value is None:
        return default
    try:
        return int(value)
    except ValueError:
        return default


# Expose the agent as an ASGI app so uvicorn can import `a2a_app` directly.
_DEFAULT_HOST = os.getenv("A2A_HOST", "0.0.0.0")
_DEFAULT_PORT = _env_int("A2A_PORT", 8001)

# Auto-generate the agent card based on the agent definition.
a2a_app = to_a2a(root_agent, port=_DEFAULT_PORT)


def main(host: Optional[str] = None, port: Optional[int] = None) -> None:
    """Start the A2A server using uvicorn.

    Args:
        host: Optional host override. Defaults to env `A2A_HOST` or 0.0.0.0.
        port: Optional port override. Defaults to env `A2A_PORT` or 8001.
    """
    import uvicorn

    uvicorn.run(
        a2a_app,
        host=host or _DEFAULT_HOST,
        port=port or _DEFAULT_PORT,
    )


if __name__ == "__main__":
    main()
# Best-effort: load environment variables from a .env file when present so the
# A2A server works without manual shell exports. This is useful for keys like
# TWITTER_SEARCH_API_KEY that tools expect via env.
try:  # optional dependency
    from dotenv import load_dotenv, find_dotenv  # type: ignore

    _dotenv_path = find_dotenv(usecwd=True) or str(Path.cwd() / ".env")
    if _dotenv_path:
        load_dotenv(_dotenv_path, override=False)
except Exception:
    # No python-dotenv or failed to load; ignore silently.
    pass
