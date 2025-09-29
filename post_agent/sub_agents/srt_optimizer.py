from google.adk.agents import Agent

from ..config import config
from ..agent_utils import (
    load_srt_artifact_before_optimize_callback,
    save_srt_as_artifact_after_model_callback,
)


# SRT Optimizer: refines or creates narration SRT and stores it as an Artifact.
# - Input sources available via state:
#   * planning_context.twitter_video_transcript_text (prefer when present)
#   * state.existing_srt_text (if an SRT artifact exists)
srt_optimizer = Agent(
    model=config.worker_model,
    name="srt_optimizer",
    description="Optimizes or creates Chinese narration SRT and updates the 'subtitle_zh.srt' artifact.",
    instruction="""
    Produce a well‑formed Chinese narration SRT for voice synthesis.

    Input:
    {existing_srt_text}

    Requirements:
    - Natural Simplified Chinese; target speaking rate ≈ 4 Chinese chars/sec.
      • Effective length: count Chinese chars as 1, ASCII letters/digits as 0.5; ignore punctuation/spaces.
      • Do not exceed this rate; prefer to extend cue durations instead of compressing text.
    - Keep the very last cue's end time unchanged. Never use negative timestamps.
    - Split English tokens (e.g., "Chat GPT").
    - Adjust timestamps as needed.
    - On the premise that completeness and speaking rate is unaffected, alter the intro and outro to a tech‑blogger tone.

    Output: SRT text only (no commentary, no code fences, no Markdown).
    """,
    # No tools are needed; IO handled via callbacks and artifacts
    before_agent_callback=load_srt_artifact_before_optimize_callback,
    after_model_callback=save_srt_as_artifact_after_model_callback,
    output_key="optimized_srt",
)

__all__ = ["srt_optimizer"]
