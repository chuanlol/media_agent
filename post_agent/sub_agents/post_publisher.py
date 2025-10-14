from google.adk.agents import Agent
from google.adk.tools import FunctionTool

from ..config import config
from ..tools import xhs_publish_note


# Publisher: ask for explicit confirmation, then publish to XHS.
post_publisher = Agent(
    model=config.worker_model,
    name="post_publisher",
    description="Publishes the prepared post to Xiaohongshu (XHS) only after user confirmation.",
    instruction="""
    You are the final step publisher for Xiaohongshu (XHS).

    If the user declines or asks to edit, stop and hand back control without calling tools.

    Defaults and overrides:
    - If neither video nor images are available, the tool returns an error (NO_MEDIA). Ask the user to generate card images via the assembler or provide a real local video.
    - Configurable parameters: `headless` and optional `schedule_at` (local time, format: "YYYY-MM-DD HH:mm"). No explicit media path parameters are accepted. Title is extracted from the first H1 in `post.md`.
    - Headless mode defaults to true; the user may request `headless: false` to watch the browser.

    Output:
    - Ask whether to publish immediately or schedule a time. If scheduling is desired, request a time string in the exact format "YYYY-MM-DD HH:mm" (local time) and pass it as `schedule_at` to the tool. Do not ask for or change the title; it is sourced from `post.md`.
    - After publishing: show success/failure, method (video/image/text), and essential next steps.
    - Keep responses concise.
    """,
    tools=[
        FunctionTool(xhs_publish_note),
    ]
)

__all__ = ["post_publisher"]
