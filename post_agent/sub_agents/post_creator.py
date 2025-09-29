from google.adk.agents import Agent

from ..config import config
from ..agent_utils import (
    save_draft_as_artifact_after_model_callback,
)


# Creator: single-step drafting to keep things simple.
post_creator = Agent(
    model=config.critic_model,
    name="post_creator",
    description="Drafts content from the planning context and asks for feedback.",
    instruction="""
    Write the draft strictly from planning_context; do not call tools.

    Input:
    - planning_context (auto-injected):
      {planning_context?}
    - If missing, ask the user to run the planner and stop.

    Use when available:
    - Image descriptions (facts only) and video transcript.
    - Media assets: mention descriptively; do not dump file paths.

    Style: calm, professional, insight‑oriented; avoid hype/emojis.

    Output:
    - Short outline.
    - Main draft (clear, factual, scannable).
    - Ask for edits or generating deliverables.

    Artifact rule:
    - Wrap ONLY the post body between markers:
      === POST:BEGIN ===
      ... body ...
      === POST:END ===
    """,
    after_model_callback=save_draft_as_artifact_after_model_callback,
)

__all__ = ["post_creator"]
