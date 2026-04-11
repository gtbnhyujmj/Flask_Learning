from datetime import datetime, timezone

from fish_ai_agent.models import TankSnapshot


def read_dummy_snapshot() -> TankSnapshot:
    """Temporary placeholder. Replace with sensor/camera pipeline later."""
    return TankSnapshot(
        timestamp=datetime.now(timezone.utc),
        saturation=0.30,
        activity=0.50,
        temp_c=27.2,
    )
