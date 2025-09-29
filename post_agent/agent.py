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

from google.adk.agents import Agent
from google.adk.tools import FunctionTool

from .config import config
from .sub_agents import post_scanner, post_planner, post_creator, post_assembler

# --- AGENT DEFINITIONS ---

interactive_post_agent = Agent(
    name="interactive_post_agent",
    model=config.worker_model,
    description="The primary technical social media assistant. It collaborates with the user to create social media posts.",
    instruction=f"""
    You are a technical social media assistant. Your primary function is to help users create technical media posts.

    - Pipeline prerequisites:
      Use scanner first when the user only provides a topic or a link.
      planner expects scanner to get raw data first; creator expects planner to get planning_context first; assembler loads the draft Markdown from artifacts ('post.md').

    Current date: {datetime.datetime.now().strftime("%Y-%m-%d")}
    """,
    sub_agents=[
        post_scanner,
        post_planner,
        post_creator,
        post_assembler,
    ],
    tools=[],
    output_key="social_media_posts",
)


root_agent = interactive_post_agent
