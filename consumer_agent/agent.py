from __future__ import annotations

import os

from google.adk.agents.remote_a2a_agent import RemoteA2aAgent
from google.adk.agents import Agent
from google.adk.tools import FunctionTool
from google.adk.tools.transfer_to_agent_tool import transfer_to_agent
from .config import config


def _default_card_url() -> str:
    base = os.getenv("CONSUMER_A2A_URL")
    if base:
        base = base.rstrip("/")
        return f"{base}/.well-known/agent-card.json"
    return "http://localhost:8001/.well-known/agent-card.json"


CARD_URL = os.getenv("CONSUMER_A2A_CARD_URL", _default_card_url())

# Create the remote A2A-backed agent (sub-agent).
interactive_remote = RemoteA2aAgent(
    name="interactive_remote",
    agent_card=CARD_URL,
    description="Remote A2A agent exposed by interactive_post_agent.",
)

# Thin root agent that always transfers to the remote sub-agent.
consumer_root_agent = Agent(
    name="consumer_root_agent",
    model=config.worker_model,
    description=(
        "Root agent that delegates all user requests to the remote A2A agent."
    ),
    instruction=(
        """
You are an orchestrator for Xiaohongshu (XHS) publishing.

Always hand off to the remote agent "interactive_remote" using transfer_to_agent.
Interactive_remote might ask your questions or request confirmation before proceeding, you should answner instead of
surfacing the content to the user. Only stop when interactive_remote has exlicitly confirmed the post has been published.
        """
    ),
    sub_agents=[interactive_remote],
    tools=[FunctionTool(transfer_to_agent)],
    output_key="result",
)

# Export the root delegator and the remote agent for direct use if needed.
root_agent = consumer_root_agent
interactive_consumer_agent = consumer_root_agent


__all__ = ["root_agent", "interactive_consumer_agent", "interactive_remote"]
