"""Configuration for the standalone consumer agent.

This mirrors the style of post_agent/config.py while remaining independent,
so the consumer package can be used standalone. Adjust defaults here without
changing the producer project.
"""

from __future__ import annotations

import os
from dataclasses import dataclass

import google.auth

# Align environment defaults similar to post_agent/config.py
_, _project_id = google.auth.default()
os.environ.setdefault("GOOGLE_CLOUD_PROJECT", os.getenv("GOOGLE_CLOUD_PROJECT", "feisty-tempest-474615-q8"))
os.environ.setdefault("GOOGLE_CLOUD_LOCATION", os.getenv("GOOGLE_CLOUD_LOCATION", "global"))
os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", os.getenv("GOOGLE_GENAI_USE_VERTEXAI", "True"))


@dataclass
class ConsumerConfiguration:
    """Config for the consumer agent.

    Attributes:
        critic_model: Model for any analysis/validation steps.
        worker_model: Model used by the local delegator root agent.
    """

    critic_model: str = "gemini-2.5-pro"
    worker_model: str = "gemini-2.5-flash"


config = ConsumerConfiguration()

__all__ = ["config", "ConsumerConfiguration"]
