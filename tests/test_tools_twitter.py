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


def test_twitter_search_live_api(api_key: str) -> None:
    # Explicitly require high-signal results for the test
    result = tools.twitter_search("AI", min_likes=1000)
    logger.info("twitter_search raw result: %s", result)

    timeline = result["twitter_timeline"]
    logger.info("Received %d tweets from twitter_search", len(timeline))
    assert isinstance(timeline, list)
    assert timeline, "twitter_search should return at least one tweet"

    for entry in timeline:
        assert entry["lang"].lower() in {"en", "zh"}
        assert entry["favorites"] > 1000
        assert entry["text"].strip()
        assert entry["tweet_id"].strip()
        assert "conversation_id" not in entry
        assert "screen_name" not in entry

        urls = entry.get("urls", [])
        for url in urls:
            assert url.startswith("http")

        media = entry.get("media_previews", [])
        for media_url in media:
            assert media_url.startswith("http")

        if "videos" in entry:
            assert isinstance(entry["videos"], list)
            for video in entry["videos"]:
                assert "variants" in video and video["variants"], "video entry must include variants"
                for variant in video["variants"]:
                    assert variant["url"].startswith("http")
                    content_type = variant["content_type"]
                    assert content_type.startswith("video") or content_type.startswith("application/")
                if video.get("thumbnail"):
                    assert video["thumbnail"].startswith("http")


def test_twitter_search_requires_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("TWITTER_SEARCH_API_KEY", raising=False)

    with pytest.raises(RuntimeError, match="TWITTER_SEARCH_API_KEY"):
        tools.twitter_search("AI")
