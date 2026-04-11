import argparse
from pprint import pprint

from fish_ai_agent.agent import FishAIAgent
from fish_ai_agent.io import read_dummy_snapshot


def main() -> None:
    parser = argparse.ArgumentParser(description="Run fish AI agent scaffold")
    parser.add_argument("--once", action="store_true", help="run one decision cycle")
    args = parser.parse_args()

    agent = FishAIAgent()
    snapshot = read_dummy_snapshot()
    decision = agent.decide(snapshot)

    if args.once:
        pprint(
            {
                "timestamp": snapshot.timestamp.isoformat(),
                "saturation": snapshot.saturation,
                "activity": snapshot.activity,
                "temp_c": snapshot.temp_c,
                "decision": decision.__dict__,
            }
        )


if __name__ == "__main__":
    main()
