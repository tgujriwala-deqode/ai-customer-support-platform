# AI-Powered Customer Support & Resolution Platform

An AI-powered customer support platform that helps support teams understand customer complaints, retrieve company policies, check refund eligibility, and prepare responses.

**Important:** Refund decisions require human approval. This project uses simulated refunds only.

## Project Goals

- Understand and classify customer complaints.
- Retrieve relevant company policies.
- Validate customer order IDs.
- Apply business rules to refund requests.
- Generate helpful customer responses.
- Require human approval for refunds.
- Analyse historical customer support tickets.

## Technology Stack

- Python
- FastAPI
- Pydantic
- PostgreSQL
- PySpark
- Large Language Models (LLMs)
- RAG
- LangGraph
- MCP
- Pytest

## Project Structure

```text
support-platform/
├── app/
├── core/
├── services/
├── search/
├── agents/
├── mcp_server/
├── spark_jobs/
├── ui/
├── data/
│   ├── policies/
│   ├── tickets/
│   └── orders/
├── eval/
├── docs/
├── tests/
├── .github/
│   └── workflows/
├── requirements.txt
├── README.md
└── .env.example
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd support-platform
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run tests

```bash
python -m pytest -v
```

## Current Progress

- [x] Project structure
- [x] Order ID validation
- [x] Automated tests
- [x] Sample company policies
- [x] Sample customer tickets
- [x] GitHub Actions workflow
- [ ] Backend API
- [ ] Database integration
- [ ] AI-powered ticket understanding
- [ ] Policy-based RAG
- [ ] AI agent workflow
- [ ] Human approval workflow

## Project Status

Currently under development. The project will be built incrementally, stage by stage.
\nCI automation test.
