from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class TankSnapshot:
    timestamp: datetime
    saturation: float
    activity: float
    temp_c: float


@dataclass(slots=True)
class AgentDecision:
    feed_grams: float
    feed_type: str
    reason: str
