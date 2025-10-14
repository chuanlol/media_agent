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
    Write the draft strictly from state.planning_context; if missing, delegate to the planner.

    Input:
    - planning_context:
      {planning_context?}
    - Image descriptions (facts only) and video content description.

    Style: independent AI tech blogger, professional, insight‑oriented; avoid hype/emojis.

    Title rules:
    - The title must be concise, specific, and carry strong information tension; aim for 8–16 Chinese characters and never exceed 18 characters.
    - In the Markdown, the FIRST non-empty line must be a single H1 with the final title (e.g., "# 标题"). Add one blank line after the H1, then the body.
    - Do NOT write any "Title:" labels; the H1 is the only title source and must not be repeated in the body.

    Output contract (STRICT):
    - Output ONLY a single JSON object with this minimal schema, and nothing else:
      {
        "post_md": "# <final title>\n\n<body markdown>"
      }
    - Do not include backticks, explanations, or extra keys. The JSON must be valid.
    - If you are unsure, output an empty body with a valid H1.
    """,
    after_model_callback=save_draft_as_artifact_after_model_callback,
    output_key="post",
)

__all__ = ["post_creator"]
