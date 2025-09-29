# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from google.adk.agents import Agent
from google.adk.tools import FunctionTool

from ..config import config
from ..tools import twitter_fetch_context
from ..agent_utils import (
    suppress_output_callback,
    capture_planning_context_callback,
)

# Planner: enrich selected sources with deeper context (image parsing, audio transcription, etc.)
# Input expectation: the scanner or user provides selected sources (URLs, tweet IDs, image paths).
# Output: a concise, structured context pack ready for content creation.
post_planner = Agent(
    model=config.worker_model,
    name="post_planner",
    description="Enriches a selected tweet with minimal, high‑value context and stores the tool result in state.",
    instruction="""
    Given a tweet URL or numeric ID, call `twitter_fetch_context(id_or_url)` exactly once to fetch minimal context (local media, image descriptions, video transcript when available).
    """,
    tools=[
        FunctionTool(twitter_fetch_context),
    ],
    # Capture tool result into session.state["planning_context"] and suppress UI
    after_tool_callback=capture_planning_context_callback,
    after_agent_callback=suppress_output_callback,
)
