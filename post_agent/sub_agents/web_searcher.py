from google.adk.agents import Agent
from google.adk.tools import google_search

from ..config import config


# A minimal web search sub-agent that only exposes the built-in Google Search
# tool at its own level. Use this via AgentTool from other agents to avoid
# mixing built-in search with function tools in a single LLM call.
web_searcher = Agent(
    model=config.worker_model,
    name="web_searcher",
    description="Performs Google web search and returns concise findings.",
    instruction="""
    You are a Google web search specialist.
    - Use the Google Search tool to find authoritative, high-signal sources.
    - Return a crisp, scannable list of 5–8 items with one-line summaries.
    - Include direct links. Avoid raw JSON.
    """,
    tools=[google_search],
    output_key="web_search_results",
)

__all__ = ["web_searcher"]

