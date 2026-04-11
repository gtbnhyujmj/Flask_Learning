from datetime import datetime, timezone

from fish_ai_agent.agent import FishAIAgent
from fish_ai_agent.models import TankSnapshot


def test_decide_pigment_feed_when_saturation_low() -> None:
    agent = FishAIAgent()
    snapshot = TankSnapshot(
        timestamp=datetime.now(timezone.utc),
        saturation=0.2,
        activity=0.6,
        temp_c=26.0,
    )

    decision = agent.decide(snapshot)

    assert decision.feed_type == "pigment"
    assert decision.feed_grams > 1.0
    assert "low_saturation" in decision.reason


def test_decide_reduces_feed_in_hot_water() -> None:
    agent = FishAIAgent()
    snapshot = TankSnapshot(
        timestamp=datetime.now(timezone.utc),
        saturation=0.6,
        activity=0.6,
        temp_c=30.0,
    )

    decision = agent.decide(snapshot)

    assert decision.feed_type == "base"
    assert decision.feed_grams < 1.0
    assert "high_temp" in decision.reason
