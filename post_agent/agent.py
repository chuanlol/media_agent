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

import datetime
import os

from google.adk.agents import Agent
from google.adk.tools import FunctionTool

from .config import config

# Best-effort: load environment variables from .env for local runs, so tools
# that depend on env vars (e.g., TWITTER_SEARCH_API_KEY) work without shell export.
try:  # optional dependency
    from dotenv import load_dotenv, find_dotenv  # type: ignore

    _dotenv_path = find_dotenv(usecwd=True)
    if _dotenv_path:
        load_dotenv(_dotenv_path, override=False)
except Exception:
    pass
from .sub_agents import platform_selector, post_scanner, post_planner, post_creator, post_assembler, post_publisher

# --- AGENT DEFINITIONS ---

def _beijing_now() -> datetime.datetime:
    """Return current time in Beijing (Asia/Shanghai) timezone.

    Uses zoneinfo when available; falls back to UTC+8.
    """
    try:
        from zoneinfo import ZoneInfo  # Python 3.9+

        return datetime.datetime.now(ZoneInfo("Asia/Shanghai"))
    except Exception:
        return datetime.datetime.utcnow() + datetime.timedelta(hours=8)


interactive_post_agent = Agent(
    name="interactive_post_agent",
    model=config.critic_model,
    description="The primary technical social media assistant. It collaborates with the user to create social media posts.",
    instruction=(
        """
    You are a technical social media assistant. Your primary function is to help users create technical media posts.

    - Pipeline prerequisites:
      Always delegate to platform_selector first.
      Use scanner when the user only provides a topic or a link.
      planner expects scanner to get raw data first; creator expects planner to get planning_context first; 
      assembler creates artifacts for post; publisher runs script to publish post.

    Context:
        """
        f"Beijing time (Asia/Shanghai, UTC+8): {_beijing_now().strftime('%Y-%m-%d %H:%M')}\n"
    ),
    sub_agents=[
        platform_selector,
        post_scanner,
        post_planner,
        post_creator,
        post_assembler,
        post_publisher,
    ],
    tools=[],
    output_key="social_media_posts",
)


root_agent = interactive_post_agent
