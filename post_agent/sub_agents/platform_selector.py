from google.adk.agents import Agent
from google.adk.tools import FunctionTool

from ..config import config
from ..tools import set_platform_and_prepare_scanner


# Platform selector: decide target platform and (optionally) fetch recent history
# for that platform to inform downstream scanning and planning.
platform_selector = Agent(
    model=config.worker_model,
    name="platform_selector",
    description="Determines the publishing platform and optionally fetches recent channel history.",
    instruction="""
    Decide the target publishing platform, don't assume it's the same as source platform.

    If state.target_platform is not set:
    - Ask the user to choose one of: twitter, xhs, linkedin, blog.
    - Once the user picks, call set_platform_and_prepare_scanner(platform) and delegate to scanner.
    """,
    tools=[
        FunctionTool(set_platform_and_prepare_scanner),
    ],
    output_key=None,
)

__all__ = ["platform_selector"]
