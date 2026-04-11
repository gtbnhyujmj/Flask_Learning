# fish-ai-agent (MVP scaffold)

Minimal Python scaffold for a home-scale fish color/feeding AI agent.

## What is included

- Rule-based decision engine (`FishAIAgent`)
- Placeholder input adapter (`read_dummy_snapshot`)
- CLI entrypoint (`fish-agent --once`)
- Basic unit tests

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
pytest
fish-agent --once
```

## Next steps

- Replace dummy input with real camera + sensor data
- Add MQTT publisher/subscriber
- Persist readings/decisions to PostgreSQL
- Add dashboard integration (Grafana)
