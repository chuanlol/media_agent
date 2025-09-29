from google.adk.agents import Agent
from google.adk.tools import FunctionTool
from google.adk.tools.agent_tool import AgentTool

from ..config import config
from ..tools import twitter_search
from .web_searcher import web_searcher


# Scanner: initial triage and presentation of candidate sources.
# - Surfaces a small, high-signal set (5–10) of potential sources.
# - Presents succinct bullets with links and metrics where available.
post_scanner = Agent(
    model=config.critic_model,
    name="post_scanner",
    description="Scans and presents candidate information sources for a topic.",
    instruction="""
    Scan for high‑signal sources and present options.

    Tools:
    - If user provides a Twitter/X URL or numeric tweet ID → call `twitter_search(value)`.
    - Otherwise → first call `web_searcher(request)` with a concise query; optionally call `twitter_search(query)` to complement findings.

    Output:
    - Concise numbered list of 5–10 candidates.
    - For Twitter items: author, date (YYYY‑MM‑DD), full tweet text, metrics, link https://x.com/<screen_name>/status/<tweet_id>.
    - If more than one candidate: ask the user to select 1–N items by number to move to planning; otherwise proceed to planning automatically.
    - Do not dump raw JSON.
    """,
    tools=[
        AgentTool(agent=web_searcher),
        FunctionTool(twitter_search),
    ],
    output_key="scanner_results",
)

__all__ = [
    "post_scanner",
]
