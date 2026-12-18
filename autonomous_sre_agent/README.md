# Autonomous SRE Agent — Runnable MVP

A local proof-of-concept that simulates microservice incidents, investigates logs,
metrics and traces with specialized agents, ranks and verifies root-cause hypotheses,
then waits for human approval before recording a remediation decision.

**Important:** This MVP uses synthetic telemetry and deterministic agent logic. It does
not connect to production infrastructure or execute real remediation commands.

## Run (Python 3.10+)

Windows:
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000 (API docs: http://127.0.0.1:8000/docs).

## Demo
1. Select a fault: CPU spike, memory leak, slow database, or bad deployment.
2. Create an incident.
3. Run the investigation.
4. Review evidence, ranked hypotheses and postmortem.
5. Approve or reject the proposed remediation. The decision is recorded only; no system action runs.

## Agents
Triage, Log, Metrics, Trace, Hypothesis, Verification, Approval Gate and Postmortem.

## Project layout
- `app/main.py`: FastAPI endpoints and dashboard
- `app/engine.py`: investigation agents and workflow
- `app/simulator.py`: fault injection and synthetic telemetry
- `app/static/index.html`: browser UI
- `tests/test_engine.py`: basic tests

## Next upgrades
Integrate read-only OpenTelemetry/Prometheus/Loki clients, LangGraph checkpointing,
ChromaDB runbook retrieval, Langfuse tracing, authentication and audited remediation.
Run repeated fault-injection trials before reporting accuracy or latency claims on a resume.
