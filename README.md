# 🔍 RootLens – Multi-Agent AI System for Automated Root Cause Analysis

**RootLens** is an AI-powered multi-agent incident investigation system designed to automatically identify, investigate, and explain the root causes of failures in microservices-based applications.

It combines **Agentic AI, Large Language Models (LLMs), Site Reliability Engineering (SRE), and AIOps** to transform traditional manual incident investigation into an intelligent, evidence-driven process.

## 🚨 Problem Statement

Modern applications consist of multiple interconnected microservices. A failure in one service can trigger cascading errors across several dependent services.

Traditional Root Cause Analysis (RCA) faces challenges such as:
- Large volumes of logs and complex debugging.
- Failures propagating across interconnected services.
- Scattered monitoring evidence.
- Time-consuming manual investigation.
- Incorrect assumptions delaying recovery.

**RootLens addresses these challenges through coordinated AI agents that investigate incidents using real telemetry and evidence-based reasoning.**

## 🎯 Key Objectives

- Collect and analyze logs, metrics, and distributed traces.
- Detect anomalies and extract meaningful telemetry patterns.
- Coordinate specialized AI agents for incident investigation.
- Generate ranked root-cause hypotheses with confidence scores.
- Verify hypotheses using targeted data queries.
- Recommend remediation actions with human approval.
- Generate automated postmortem reports.

## 🧠 Multi-Agent Architecture

RootLens uses specialized AI agents orchestrated through LangGraph.

| Agent | Responsibility |
|---|---|
| Triage Agent | Evaluates incident severity and identifies suspicious services. |
| Log Agent | Analyzes errors, patterns, and timestamps. |
| Metrics Agent | Detects abnormal system behavior. |
| Trace Agent | Identifies slow or failing service dependencies. |
| Hypothesis Agent | Generates and ranks potential root causes. |
| Verification Agent | Validates or rejects hypotheses using evidence. |
| Remediation Agent | Recommends fixes subject to human approval. |
| Postmortem Agent | Generates incident summaries and reports. |

## ⚙️ How It Works

1. **Incident Detection:** Receives an incident alert.
2. **Triage:** Identifies severity and suspicious services.
3. **Evidence Collection:** Log, Metrics, and Trace Agents investigate telemetry.
4. **Hypothesis Generation:** Ranks possible root causes.
5. **Verification:** Validates hypotheses against actual evidence.
6. **Human Approval:** Engineer reviews the proposed remediation.
7. **Remediation:** Executes the approved action.
8. **Postmortem:** Generates an incident report with evidence and timelines.

## 🏗️ Technology Stack

| Category | Technologies |
|---|---|
| Language | Python 3.10+ |
| Agent Orchestration | LangGraph |
| LLMs | Google Gemini / OpenAI GPT |
| Backend | FastAPI, WebSockets |
| Frontend | React |
| Telemetry | OpenTelemetry |
| Metrics | Prometheus |
| Logging | Loki |
| Distributed Tracing | Jaeger |
| Database | PostgreSQL |
| Vector Database | ChromaDB |
| Agent Observability | Langfuse |
| Containerization | Docker, Docker Compose |
| Testing | Locust, Chaos Mesh |

## 📊 Data Sources and Testing

**Data Sources:**
- [Loghub](https://github.com/logpai/loghub)
- [RCAEval](https://github.com/phamquiluan/RCAEval)
- Online Boutique microservices application.

**Fault Injection Scenarios:**
- Pod failures.
- Network delays.
- CPU and memory pressure.
- Database connection pool exhaustion.
- Faulty configuration releases.

## 📈 Evaluation Metrics

- **Root Cause Accuracy:** Top-1 and Top-3 prediction accuracy.
- **Time to Diagnosis:** Time required to identify the underlying issue.
- **Token Cost:** LLM usage cost per incident.
- **Ablation Study:** Evaluating the contribution of verification, log clustering, and RAG.

## 🔐 Safety and Reliability

- Read-only telemetry access by default.
- Evidence-backed root-cause explanations.
- Confidence-based escalation.
- Human approval before remediation.
- Bounded investigation loops and tool calls.
- Controlled LLM token usage.

## 📁 Project Structure

```text
RootLens/
├── backend/
│   ├── agents/
│   ├── orchestration/
│   ├── telemetry/
│   ├── rag/
│   ├── database/
│   └── main.py
├── frontend/
│   └── src/
├── datasets/
├── tests/
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```

*Note: Proposed logical structure; update according to the actual implementation.*

## 🔮 Future Scope

- Integration with cloud monitoring platforms.
- Support for Kubernetes-based environments.
- Learning from historical incidents.
- Advanced predictive anomaly detection.
- Enhanced multi-agent collaboration.

## 👩‍💻 About the Developer

**Made by Pragya Mishra**

B.Tech – Computer Science and Engineering (CSE)

Interested in Agentic AI, Multi-Agent Systems, Cloud Computing, and Software Engineering.

---

## 📌 Project Status

🚧 **Under Development**

RootLens aims to make microservice incident investigation faster, more transparent, and evidence-driven through autonomous AI agents and human-supervised remediation.

⭐ If you find this project interesting, consider starring the repository!
