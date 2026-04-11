from pydantic import BaseModel, Field


class Thresholds(BaseModel):
    saturation_low: float = 0.35
    activity_low: float = 0.25
    temp_high_c: float = 28.0


class FeedPolicy(BaseModel):
    base_feed_grams: float = 1.0
    pigment_feed_boost_ratio: float = 0.10
    hot_temp_reduction_ratio: float = 0.15


class AgentConfig(BaseModel):
    tank_id: str = "tank-001"
    thresholds: Thresholds = Field(default_factory=Thresholds)
    policy: FeedPolicy = Field(default_factory=FeedPolicy)
