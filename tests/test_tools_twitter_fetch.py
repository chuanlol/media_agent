import logging
import os

import pytest

from post_agent import tools


logger = logging.getLogger(__name__)


@pytest.fixture(name="api_key")
def _api_key_fixture() -> str:
    key = os.environ.get("TWITTER_SEARCH_API_KEY")
    if not key:
        pytest.skip("TWITTER_SEARCH_API_KEY is not set; live Twitter API test skipped")
    return key


def test_twitter_fetch_context_from_entry(api_key: str) -> None:
    # Fetch a small set of tweets, then prepare one directly from the entry
    search = tools.twitter_search("AI")
    timeline = search.get("twitter_timeline") or []
    assert timeline, "Expected twitter_search to return at least one item"

    first = timeline[0]
    tid = first["tweet_id"]
    # Prepare by id; function looks up raw entry from module cache
    prepared = tools.twitter_fetch_context(tid)
    logger.info("Prepared tweet context: %s", prepared)

    assert prepared["twitter_tweet_id"] == tid
    assert isinstance(prepared["twitter_tweet_raw"], dict)
    assert isinstance(prepared.get("twitter_tweet_url", ""), str)
    # Optional fields may or may not be present depending on media/transcription availability
    media = prepared.get("twitter_local_media", {})
    assert isinstance(media, dict)
