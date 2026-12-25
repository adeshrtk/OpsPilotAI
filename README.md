# OpsPilot AI

**Agentic AI-powered IT Operations and Incident Management Platform**

OpsPilot AI is a multi-agent application designed to investigate IT incidents, identify probable root causes, recommend corrective actions, execute approved remediation steps, verify recovery, and generate incident reports.

The application uses specialized AI agents coordinated through LangGraph workflows. It supports cloud-based models through OpenAI and locally hosted models through Ollama.

---

## 1. Project Vision

The objective is to build an intelligent IT Operations assistant that can investigate incidents across enterprise applications and infrastructure.

Example request:

> Investigate why the Payment API is experiencing increased failures. Check application logs, database health, dependencies, recent deployments, identify the likely root cause, and recommend corrective actions.

### Expected Incident Investigation Workflow

1. Receive and classify an incident.
2. Supervisor agent creates an investigation plan.
3. Execute relevant investigations in parallel.
4. Collect evidence from logs, monitoring, databases, deployments, and dependencies.
5. Analyze evidence and identify probable root causes.
6. Request additional investigation when evidence is insufficient.
7. Generate a resolution plan with risk assessment.
8. Request human approval for sensitive actions.
9. Execute approved remediation.
10. Verify service recovery.
11. Generate an incident report and postmortem.

### Initial Scope

- Standalone Python CLI application.
- Simulated infrastructure and operational data.
- Multi-agent orchestration using LangGraph.
- OpenAI and Ollama model support.
- Persistent incident workflow state.
- Structured logging and observability.
- Human-in-the-loop approval.
- Automated testing and evaluation.

**Not included in the initial version:** Web dashboard, REST API, FastAPI, Docker deployment, vector databases, embeddings, or RAG pipelines.

---

## 2. Technology Stack

| Area | Technology |
|---|---|
| Programming language | Python 3.12 |
| Package manager | uv |
| AI framework | LangChain |
| Agent orchestration | LangGraph |
| AI observability | LangSmith |
| Cloud LLM | OpenAI |
| Local LLM | Ollama |
| Data validation | Pydantic |
| Configuration | Pydantic Settings |
| Operational database | SQLite |
| Database access | SQLAlchemy |
| Async SQLite driver | aiosqlite |
| Workflow persistence | LangGraph SQLite Checkpointer |
| CLI | Typer |
| Terminal UI | Rich |
| Logging | structlog |
| HTTP client | httpx |
| Retry handling | Tenacity |
| Testing | Pytest |
| Async testing | pytest-asyncio |
| HTTP mocking | respx |
| Code quality | Ruff |
| Static type checking | mypy |
| Git hooks | pre-commit |

---

## 3. Development Environment

The initial development environment is:

- Operating System: Windows 11
- Terminal: PowerShell
- IDE: Visual Studio Code
- Python: 3.12.x
- Package manager: uv
- Source control: Git

### Verify Installed Tools

```powershell
python --version
git --version
uv --version
code --version
ollama --version
```

Python 3.12 is the project target. Other Python versions may be installed on the machine, but the project must use its pinned Python version.

---

## 4. Project Setup

### Step 1: Create the Project Directory

```powershell
mkdir D:\Projects\OpsPilotAI
cd D:\Projects\OpsPilotAI
```

### Step 2: Install uv

If uv is not already installed:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify:

```powershell
uv --version
```

### Step 3: Install Python 3.12

```powershell
uv python install 3.12
```

Verify installed Python versions:

```powershell
uv python list --only-installed
```

### Step 4: Pin the Project Python Version

```powershell
uv python pin 3.12
```

This creates a `.python-version` file.

Verify:

```powershell
Get-Content .python-version
uv python find 3.12
```

### Step 5: Create the Virtual Environment

```powershell
uv venv --python 3.12
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution for the current session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

Verify:

```powershell
python --version
python -c "import sys; print(sys.executable)"
```

The Python executable should point to the project's `.venv` directory.

**Note:** `uv run` can automatically use the project's virtual environment. Manual activation is convenient but not mandatory.

---

## 5. Dependency Management with uv

`uv` manages Python versions, virtual environments, dependencies, and lockfiles.

### Initialize a Project

For a new project:

```powershell
uv init --package
```

For the existing OpsPilot AI project, do not initialize it again.

### Add Production Dependencies

```powershell
uv add pydantic pydantic-settings python-dotenv
uv add langchain langchain-core langgraph
uv add langchain-openai langchain-ollama
uv add langsmith
uv add sqlalchemy aiosqlite
uv add typer rich structlog
uv add httpx pyyaml tenacity
```

These commands document the dependency categories. The existing `pyproject.toml` is the authoritative dependency configuration; do not add these packages again unnecessarily.

### Add Development Dependencies

```powershell
uv add --dev pytest pytest-asyncio pytest-cov respx
uv add --dev ruff mypy pre-commit
```

Development dependencies are stored under the `dev` dependency group in `pyproject.toml`.

### Install Dependencies

Install production and development dependencies:

```powershell
uv sync --all-groups
```

Install production dependencies only:

```powershell
uv sync --no-dev
```

### Run Python Through uv

```powershell
uv run python --version
uv run python -c "print('OpsPilot AI environment is ready')"
```

### View Installed Dependencies

```powershell
uv tree
```

Check a particular dependency:

```powershell
uv tree --package langgraph
```

### Add a New Dependency

Production dependency:

```powershell
uv add package-name
```

Development dependency:

```powershell
uv add --dev package-name
```

### Remove a Dependency

```powershell
uv remove package-name
```

### Update Dependencies

Update the lockfile:

```powershell
uv lock --upgrade
```

Install the updated versions:

```powershell
uv sync --all-groups
```

Avoid upgrading dependencies unnecessarily. Perform upgrades deliberately and run the full test suite afterward.

### Lockfile Management

The following files have different responsibilities:

| File | Purpose |
|---|---|
| `pyproject.toml` | Project metadata and dependency declarations |
| `uv.lock` | Exact resolved dependency versions |
| `requirements.txt` | Exported requirements for pip-based environments |
| `.python-version` | Project Python version |
| `.venv` | Local virtual environment |

`uv.lock` is the authoritative dependency lockfile.

Generate or refresh it:

```powershell
uv lock
```

Generate `requirements.txt` from the lockfile:

```powershell
uv export --format requirements-txt --no-dev --output-file requirements.txt
```

The exported requirements file includes dependency hashes by default. These hashes help verify package integrity. Do not edit this generated file manually.

Commit `pyproject.toml`, `uv.lock`, and `requirements.txt` to source control. Do not commit `.venv`.

---

## 6. Project Configuration: pyproject.toml

The project uses `pyproject.toml` as its central configuration file.

It defines:

- Project metadata.
- Python version compatibility.
- Runtime dependencies.
- Development dependencies.
- CLI entry point.
- Build configuration.
- Ruff configuration.
- Pytest configuration.
- Coverage configuration.
- mypy configuration.

The current configuration is:

```toml
[project]
name = "opspilot-ai"
version = "0.1.0"
description = "Agentic AI-powered IT Operations and Incident Management Platform"
readme = "README.md"
requires-python = ">=3.12,<3.13"
dependencies = [
    "aiosqlite>=0.22.1",
    "httpx>=0.29.0",
    "langchain>=1.7.1",
    "langchain-core>=1.9.6",
    "langchain-ollama>=1.2.0",
    "langchain-openai>=1.8.11",
    "langgraph>=1.3.6",
    "langgraph-checkpoint-sqlite>=3.2.0",
    "langsmith>=0.18.3",
    "pydantic>=2.14.4",
    "pydantic-settings>=2.16.4",
    "python-dotenv>=1.2.4",
    "pyyaml>=6.0.5",
    "rich>=15.0.0",
    "sqlalchemy>=2.1.10",
    "structlog>=26.1.0",
    "tenacity>=9.2.1",
    "typer>=0.29.0",
]

[project.scripts]
opspilot = "opspilot.cli.app:app"

[dependency-groups]
dev = [
    "mypy>=2.5.0",
    "pre-commit>=4.7.0",
    "pytest>=9.2.0",
    "pytest-asyncio>=1.5.0",
    "pytest-cov>=7.1.0",
    "respx>=0.23.1",
    "ruff>=0.17.8",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["src/opspilot"]

[tool.ruff]
line-length = 100
target-version = "py312"
src = ["src", "tests"]
exclude = [".venv", "build", "dist"]

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP"]
ignore = []

[tool.ruff.format]
quote-style = "double"
indent-style = "space"

[tool.pytest.ini_options]
testpaths = ["tests"]
asyncio_mode = "auto"
addopts = "-ra"
pythonpath = ["src"]

[tool.coverage.run]
branch = true
source = ["opspilot"]
omit = ["*/__init__.py"]

[tool.coverage.report]
show_missing = true
skip_covered = true

[tool.mypy]
python_version = "3.12"
strict = true
mypy_path = "src"
files = ["src/opspilot"]
warn_unreachable = true
show_error_codes = true
```

**Important:** This is the intended configuration based on our current setup. Keep the committed `pyproject.toml` and `uv.lock` consistent. If you change dependency versions, regenerate the lockfile using `uv lock`.

---

## 7. Application Configuration

OpsPilot uses Pydantic Settings to manage application configuration.

Configuration values are loaded from:

1. Environment variables.
2. `.env` file.
3. Application defaults.

Environment variables take precedence over `.env` values, which take precedence over defaults.

### Environment Variable Prefix

All application-specific environment variables use:

```text
OPSPILOT_
```

For example:

```text
OPSPILOT_LOG_LEVEL=DEBUG
OPSPILOT_ENVIRONMENT=development
OPSPILOT_OPENAI_MODEL=gpt-4.1-mini
```

### Environment Configuration

Create a local `.env` file using `.env.example` as a template.

```dotenv
# Application
OPSPILOT_ENVIRONMENT=development
OPSPILOT_LOG_LEVEL=INFO
OPSPILOT_LOG_FORMAT=console

# Database
OPSPILOT_DATABASE_URL=sqlite+aiosqlite:///./data/opspilot.db

# OpenAI
OPSPILOT_OPENAI_API_KEY=
OPSPILOT_OPENAI_MODEL=gpt-4.1-mini

# Ollama
OPSPILOT_OLLAMA_BASE_URL=http://localhost:11434
OPSPILOT_OLLAMA_MODEL=llama3.1

# LangSmith
OPSPILOT_LANGSMITH_TRACING=false
OPSPILOT_LANGSMITH_API_KEY=
OPSPILOT_LANGSMITH_PROJECT=opspilot-ai-dev
```

Create the file:

```powershell
Copy-Item .env.example .env
```

Update `.env` with the required API keys and configuration.

**Security requirements:**

- Never commit `.env`.
- Never hardcode API keys.
- Never print API keys in application logs.
- Use Pydantic `SecretStr` for sensitive configuration.
- Keep `.env.example` free of actual credentials.

### Configuration Reference

| Variable | Default | Description |
|---|---|---|
| `OPSPILOT_ENVIRONMENT` | `development` | Runtime environment |
| `OPSPILOT_LOG_LEVEL` | `INFO` | Logging level |
| `OPSPILOT_LOG_FORMAT` | `console` | Console or JSON logging |
| `OPSPILOT_DATABASE_URL` | SQLite URL | Operational database |
| `OPSPILOT_OPENAI_API_KEY` | Empty | OpenAI API key |
| `OPSPILOT_OPENAI_MODEL` | `gpt-4.1-mini` | Default OpenAI model |
| `OPSPILOT_OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama server endpoint |
| `OPSPILOT_OLLAMA_MODEL` | `llama3.1` | Default local model |
| `OPSPILOT_LANGSMITH_TRACING` | `false` | Enable LangSmith tracing |
| `OPSPILOT_LANGSMITH_API_KEY` | Empty | LangSmith API key |
| `OPSPILOT_LANGSMITH_PROJECT` | `opspilot-ai-dev` | LangSmith project name |

### Supported Environments

```text
development
testing
staging
production
```

### Logging Levels

```text
DEBUG
INFO
WARNING
ERROR
CRITICAL
```

### Logging Formats

- `console`: Human-readable development output.
- `json`: Structured machine-readable output for production and log aggregation.

---

## 8. AI Model Configuration

OpsPilot supports multiple model providers.

### OpenAI

OpenAI is the initial cloud model provider.

Configure:

```dotenv
OPSPILOT_OPENAI_API_KEY=your-openai-api-key
OPSPILOT_OPENAI_MODEL=gpt-4.1-mini
```

The API key must be obtained from your OpenAI account.

### Ollama

Ollama enables locally hosted LLM inference.

Install Ollama and verify:

```powershell
ollama --version
```

Start the Ollama service if it is not already running.

Download a model:

```powershell
ollama pull llama3.1
```

List installed models:

```powershell
ollama list
```

Run a model:

```powershell
ollama run llama3.1
```

Configure OpsPilot:

```dotenv
OPSPILOT_OLLAMA_BASE_URL=http://localhost:11434
OPSPILOT_OLLAMA_MODEL=llama3.1
```

Model selection will eventually be configurable independently for each agent.

**Model allocation principle:**

- Complex reasoning and root-cause analysis: capable cloud model.
- Routine classification and evidence summarization: local model where quality is sufficient.
- Resolution recommendations: capable reasoning model.
- Reporting: configurable model depending on cost and quality.

Local models must be tested for structured-output and tool-calling compatibility before being assigned to agents that depend on those capabilities.

---

## 9. LangSmith Configuration

LangSmith will provide observability and evaluation for agent workflows.

It will be used to track:

- Agent execution traces.
- Model inputs and outputs.
- Token usage.
- Execution latency.
- Tool invocation.
- Workflow execution.
- Errors and retries.
- Model comparisons.
- Evaluation results.

Configure:

```dotenv
OPSPILOT_LANGSMITH_TRACING=true
OPSPILOT_LANGSMITH_API_KEY=your-langsmith-api-key
OPSPILOT_LANGSMITH_PROJECT=opspilot-ai-dev
```

Keep tracing disabled when not required.

Never send sensitive production data or credentials to tracing systems without appropriate security and data-handling controls.

---

## 10. Logging

OpsPilot uses `structlog` for structured logging.

Logging should support both development and production environments.

Example:

```python
logger.info(
    "incident_investigation_started",
    incident_id="INC-1001",
    service="payment-api",
)
```

Example JSON output:

```json
{
  "event": "incident_investigation_started",
  "incident_id": "INC-1001",
  "service": "payment-api",
  "level": "info",
  "timestamp": "2026-12-25T10:00:00Z"
}
```

Logging guidelines:

- Use structured event names.
- Include incident and correlation identifiers.
- Do not log secrets or sensitive payloads.
- Use appropriate log levels.
- Keep logs useful for debugging and incident investigation.

---

## 11. CLI Usage

The primary interface is a Python command-line application built with Typer and Rich.

### Display Help

```powershell
uv run python -m opspilot --help
```

After installation, the registered CLI command can also be used:

```powershell
uv run opspilot --help
```

### Display Version

```powershell
uv run python -m opspilot version-info
```

### Display Application Information

```powershell
uv run python -m opspilot info
```

### Validate Configuration

```powershell
uv run python -m opspilot check-config
```

The configuration command checks application settings and reports missing optional credentials.

The initial CLI is the foundation for future commands such as:

```text
opspilot incident create
opspilot incident investigate
opspilot incident status
opspilot incident report
opspilot agents list
opspilot models list
opspilot config validate
```

These are planned commands, not necessarily implemented in the current version.

---

## 12. Testing and Code Quality

OpsPilot uses automated tests and static analysis to maintain code quality.

### Run All Tests

```powershell
uv run pytest -v
```

### Run Tests with Coverage

```powershell
uv run pytest --cov=opspilot --cov-report=term-missing
```

### Run a Specific Test File

```powershell
uv run pytest tests/unit/test_config.py -v
```

### Run Ruff Linting

```powershell
uv run ruff check .
```

Automatically fix supported lint issues:

```powershell
uv run ruff check . --fix
```

### Check Formatting

```powershell
uv run ruff format --check .
```

Format files:

```powershell
uv run ruff format .
```

### Run mypy

```powershell
uv run mypy src/opspilot
```

### Recommended Quality Gate

Before committing changes:

```powershell
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run mypy src/opspilot
```

All checks should pass before moving to the next development phase.

---

## 13. Initial Project Structure

The project follows a modular monolith architecture with clear separation of responsibilities.

```text
OpsPilotAI/
│
├── .venv/
├── .env
├── .env.example
├── .gitignore
├── .python-version
│
├── pyproject.toml
├── requirements.txt
├── uv.lock
├── README.md
│
├── src/
│   └── opspilot/
│       ├── __init__.py
│       ├── __main__.py
│       │
│       ├── cli/
│       │   ├── __init__.py
│       │   └── app.py
│       │
│       └── core/
│           ├── __init__.py
│           ├── config.py
│           └── logging.py
│
├── tests/
│   └── unit/
│       ├── test_config.py
│       └── test_logging.py
│
└── data/
```

The structure will expand incrementally as new capabilities are implemented.

---

## 14. Planned Agent Architecture

OpsPilot will eventually contain ten specialized agents.

| Agent | Responsibility |
|---|---|
| Supervisor Agent | Coordinates the incident workflow |
| Incident Management Agent | Classifies incidents and determines priority |
| Monitoring Agent | Investigates metrics and service health |
| Log Analysis Agent | Identifies errors and patterns in logs |
| Deployment Analysis Agent | Checks recent releases and configuration changes |
| Database Diagnostics Agent | Investigates database performance and availability |
| Dependency Analysis Agent | Checks upstream and downstream services |
| Root Cause Analysis Agent | Correlates evidence and identifies likely causes |
| Resolution Agent | Recommends and executes approved remediation |
| Incident Reporting Agent | Generates incident reports and postmortems |

### Agent Design Principles

- Each agent has a clearly defined responsibility.
- Agents return structured outputs using Pydantic models.
- Agents share incident context through LangGraph state.
- Agents provide evidence references for their conclusions.
- Facts and hypotheses must be clearly distinguished.
- Deterministic operations should use Python rather than LLM reasoning.
- The supervisor controls workflow routing and completion.

---

## 15. Planned LangGraph Workflow

LangGraph will coordinate the multi-agent investigation.

Conceptually:

```text
Incident Intake
      |
      v
Incident Classification
      |
      v
Supervisor / Investigation Planner
      |
      v
Parallel Investigation
      |
      +-------------------+
      |         |         |
      v         v         v
    Logs     Metrics    Database
      |         |         |
      +---------+---------+
                |
                v
       Deployment Analysis
                |
                v
       Dependency Analysis
                |
                v
        Root Cause Analysis
                |
         +------+------+
         |             |
     Insufficient   Sufficient
      Evidence       Evidence
         |             |
         v             v
   More Investigation Resolution Plan
                       |
                       v
                 Risk Assessment
                       |
                       v
                Human Approval
                       |
                       v
               Remediation Action
                       |
                       v
               Recovery Verification
                       |
                       v
                Incident Report
```

LangGraph capabilities to be introduced progressively:

- StateGraph.
- Typed workflow state.
- Nodes and edges.
- Conditional routing.
- Parallel execution.
- Reducers.
- Supervisor-worker patterns.
- Subgraphs.
- Checkpointing.
- Interrupts and human approval.
- Workflow resume.
- Retries and error handling.
- Streaming.
- Runtime context.

---

## 16. Security and Remediation Policies

OpsPilot must not allow an LLM to independently authorize sensitive infrastructure operations.

Tools will be categorized by risk.

| Category | Example | Execution policy |
|---|---|---|
| Read-only | Check logs, metrics, DB health | Automatic |
| Low-risk | Clear an approved application cache | Policy-controlled |
| High-risk | Restart production service, modify database | Human approval required |

Additional safeguards:

- Tool-level permission validation.
- Input validation.
- Execution timeouts.
- Audit logging.
- Idempotency protection.
- Action result tracking.
- Recovery verification.
- Rollback information where applicable.

Initial remediation will use simulated infrastructure adapters.

---

## 17. Persistence and Memory Strategy

OpsPilot will use SQLite initially.

Two distinct persistence concerns will be maintained:

### Operational Database

Stores application-level entities such as:

- Incidents.
- Incident events.
- Investigation tasks.
- Agent executions.
- Evidence.
- Root-cause hypotheses.
- Resolution plans.
- Approval requests.
- Action executions.
- Incident reports.
- Audit logs.

### LangGraph Checkpoint Database

Stores workflow execution state so that an investigation can resume after interruption or application restart.

### Structured Operational Memory

Historical information can be stored and queried using structured database records, such as:

- Previously confirmed incident causes.
- Service dependencies.
- Successful remediation actions.
- Historical incident patterns.
- Operational constraints.

The initial design does not require embeddings, vector databases, or RAG.

---

## 18. Development Roadmap

| Phase | Scope |
|---|---|
| 1 | Project foundation, configuration, logging, CLI |
| 2 | LangChain model integration and model factory |
| 3 | Tool engineering and simulated infrastructure adapters |
| 4 | Individual specialist agents |
| 5 | LangGraph fundamentals |
| 6 | Supervisor and multi-agent orchestration |
| 7 | Advanced workflows and iterative investigation |
| 8 | SQLite persistence, checkpointing, and structured memory |
| 9 | Human-in-the-loop approvals and secure remediation |
| 10 | LangSmith tracing and agent evaluation |
| 11 | Testing, reliability, and security |
| 12 | End-to-end incident scenarios and production readiness |

Each phase must be implemented, tested, documented, and validated before moving to the next.

---

## 19. Git Workflow

Initialize Git if not already initialized:

```powershell
git init
```

Check changes:

```powershell
git status
```

Stage and commit:

```powershell
git add .
git commit -m "Initialize OpsPilot AI project foundation"
```

Recommended commit practices:

- Commit small, logical changes.
- Do not commit `.env` or `.venv`.
- Commit `uv.lock` whenever dependencies change.
- Keep generated `requirements.txt` synchronized with the lockfile.
- Run tests and quality checks before committing.

---

## 20. Troubleshooting

### Python Version Is Incorrect

```powershell
uv python pin 3.12
uv sync --all-groups
uv run python --version
```

### Virtual Environment Is Missing

```powershell
uv venv --python 3.12
uv sync --all-groups
```

### Dependency Installation Fails

```powershell
uv lock
uv sync --all-groups
```

### TOML Parsing Error

Check that `pyproject.toml` starts with:

```toml
[project]
```

The file must be valid UTF-8 TOML without a UTF-8 BOM or accidental PowerShell here-string markers.

Validate it:

```powershell
uv run python -c "import tomllib; from pathlib import Path; tomllib.loads(Path('pyproject.toml').read_text(encoding='utf-8-sig')); print('TOML is valid')"
```

### Ollama Is Not Responding

```powershell
ollama list
ollama run llama3.1
```

Verify the Ollama service is running and that the configured endpoint is correct.

### CLI Command Is Not Recognized

Use the module entry point:

```powershell
uv run python -m opspilot --help
```

Then synchronize the environment:

```powershell
uv sync --all-groups
```

---

## 21. Current Project Status

**Current phase: Phase 1 – Project Foundation**

| Component | Status |
|---|---|
| Windows development environment | Configured |
| Python 3.12 | Installed and pinned |
| uv | Installed |
| Virtual environment | Created |
| Core dependencies | Installed |
| Development dependencies | Configured |
| pyproject.toml | Configured |
| Pydantic Settings | Implemented |
| Structured logging | Implemented |
| Typer CLI | Implemented |
| Configuration tests | Implemented |
| Logging tests | Implemented |
| LangChain model factory | Planned |
| Specialist agents | Planned |
| LangGraph orchestration | Planned |

*Update this status as each implementation phase is completed and validated.*

---

## 22. Development Principles

1. Build a working application incrementally.
2. Prefer simple, modular architecture over unnecessary abstraction.
3. Keep business logic independent of LLM providers.
4. Use structured Pydantic schemas for agent inputs and outputs.
5. Use deterministic Python logic for calculations, policies, and security checks.
6. Keep infrastructure integrations behind well-defined interfaces.
7. Treat evidence traceability as a core requirement.
8. Require human approval for sensitive operations.
9. Test every component before integrating it into the workflow.
10. Measure agent quality, reliability, latency, and cost using LangSmith.

**Long-term objective:** Build OpsPilot AI into a reliable, extensible, provider-independent agentic IT Operations platform capable of investigating and resolving complex enterprise incidents with controlled human oversight.