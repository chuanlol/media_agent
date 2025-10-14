from google.adk.agents import Agent
from google.adk.tools import FunctionTool
from google.adk.tools.agent_tool import AgentTool

from ..config import config
from ..agent_utils import ensure_rednote_video_args
from ..tools import (
    md2card_generate,
    rednote_burn_subtitles,
    synthesize_narration_from_srt_artifact,
)
from .srt_generator import srt_generator


# Assembler: assemble final assets for the target channels.
# Keeps platform-specific embellishments here but remains conservative by default.
post_assembler = Agent(
    model=config.worker_model,
    name="post_assembler",
    description="Packages final content and assets for publishing.",
    instruction="""
    Assemble publishable assets with clear, deterministic steps.

    Routing:
    - If planning_context.twitter_local_media is missing or empty → image post:
      • Call `md2card_generate()` to produce card images (the tool auto-loads 'post.md').
      • The tool saves each generated image as an Artifact (named by order: 1.png, 2.png, ...), and also saves a JSON summary as 'md2card_cards.json'.
      • Return artifact filenames only plus brief next-step guidance.

    - If local videos exist in planning_context.twitter_local_media.videos → video post:
      • Do NOT call md2card_generate.
      • Pick a real local video file path (skip .m3u8).
      • If `planning_context.has_video_content_description_artifact` is true:
        - First call the agent tool `srt_generator` to create a Chinese narration SRT from the description (no inputs needed).
        - Show the generated SRT text to the user for confirmation.
        - ONLY AFTER explicit user confirmation, call `synthesize_narration_from_srt_artifact(video_path)` to synthesize and save narration.
        - If synthesis fails with an error indicating required atempo > 1.2, surface the error and ask whether to re-run `srt_generator` to adjust segment timings.
        - DO NOT burn subtitles in this narration path.
      • Otherwise if planning_context.twitter_video_transcript_text exists call `rednote_burn_subtitles(video_path)` to transcribe and burn Simplified Chinese subtitles. Do NOT optimize the SRT produced by transcription.

    Always pass real local filesystem paths (e.g., /path/to/video.mp4). Keep the output concise and actionable: list generated file paths and suggested next actions.
    """,
    tools=[
        FunctionTool(md2card_generate),
        FunctionTool(rednote_burn_subtitles),
        AgentTool(agent=srt_generator),
        FunctionTool(synthesize_narration_from_srt_artifact),
    ],
    before_tool_callback=ensure_rednote_video_args,
    output_key=None,
)

__all__ = [
    "post_assembler",
]
