from google.adk.agents import Agent
from google.adk.tools import FunctionTool
from google.adk.tools.agent_tool import AgentTool

from ..config import config
from ..tools import twitter_search, firecrawl_news_search
from .web_searcher import web_searcher


# Scanner: initial triage and presentation of candidate sources.
# - Surfaces a small, high-signal set (5–10) of potential sources.
# - Presents succinct bullets with links and metrics where available.
post_scanner = Agent(
    model=config.critic_model,
    name="post_scanner",
    description="Scans and presents candidate information sources for a topic; adapts by target platform.",
    instruction="""
    Scan for high-signal sources and present a concise, unified list.

    Target platform: {target_platform?}
    Scanner instruction: {scanner_instruction?}

    Exclude Twitter/X posts that ask for replies or DMs, or that place core content in replies.

    Tools:
    - If user provides a Twitter/X URL or numeric tweet ID → call `twitter_search(value)`.
    - If the user asks for fresh news, call `firecrawl_news_search(query)` with a topic to find news.
      Then select news based on instruction and extract key phrases for each ones(avoid full sentences), and call
      `twitter_search(key_phrase, within_24h=True, min_likes=1000)` to retrieve only high‑signal tweets from the last 24 hours.
    Output:
    - Numbered list of 5–10 most relevant and updated twitter candidates.
    - For each candidates: include source url, title(if exists), content(original text, no translation), date.
    - Ask the user to pick 1–N items by number to proceed to planning; Delegate to planner if only one item.
    """,
    tools=[
        FunctionTool(twitter_search),
        FunctionTool(firecrawl_news_search),
        AgentTool(agent=web_searcher),
    ],
    output_key="scanner_results",
)

__all__ = [
    "post_scanner",
]
