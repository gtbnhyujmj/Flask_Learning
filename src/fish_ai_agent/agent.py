from fish_ai_agent.config import AgentConfig
from fish_ai_agent.models import AgentDecision, TankSnapshot


class FishAIAgent:
    """Rule-based agent scaffold for feeding control."""

    def __init__(self, config: AgentConfig | None = None) -> None:
        self.config = config or AgentConfig()

    def decide(self, snapshot: TankSnapshot) -> AgentDecision:
        policy = self.config.policy
        thresholds = self.config.thresholds

        feed_grams = policy.base_feed_grams
        feed_type = "base"
        reasons: list[str] = []

        if snapshot.saturation < thresholds.saturation_low:
            feed_grams *= 1 + policy.pigment_feed_boost_ratio
            feed_type = "pigment"
            reasons.append("low_saturation")

        if snapshot.activity < thresholds.activity_low:
            feed_grams *= 0.9
            reasons.append("low_activity")

        if snapshot.temp_c > thresholds.temp_high_c:
            feed_grams *= 1 - policy.hot_temp_reduction_ratio
            reasons.append("high_temp")

        reason = ",".join(reasons) if reasons else "normal"
        return AgentDecision(feed_grams=round(feed_grams, 3), feed_type=feed_type, reason=reason)
