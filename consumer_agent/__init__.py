"""Standalone A2A consumer package.

Exports `root_agent` that connects to a remote interactive_post_agent
via the A2A protocol.
"""

from .agent import root_agent, interactive_consumer_agent

__all__ = ["root_agent", "interactive_consumer_agent"]

