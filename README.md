# 🛡️ SENTINEL

### *Autonomous Infrastructure Monitoring & Incident Response Platform*

A **Python-powered infrastructure monitoring platform** designed to collect system metrics, monitor application hosts, detect unhealthy behaviour, and support structured incident response.

**Monitor. Detect. Investigate. Respond.**

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-4169E1?logo=postgresql)
![Supabase](https://img.shields.io/badge/Database-Supabase-3ECF8E?logo=supabase)
![SQLAlchemy](https://img.shields.io/badge/ORM-SQLAlchemy-D71F00)
![Alembic](https://img.shields.io/badge/Migrations-Alembic-6BA81E)
![Pytest](https://img.shields.io/badge/Testing-Pytest-0A9EDC?logo=pytest)
![Status](https://img.shields.io/badge/Status-In_Development-orange)

**Infrastructure problems should be detected before they become major incidents.**

---

# 📖 Overview

Modern applications depend on reliable infrastructure. High CPU usage, memory exhaustion, disk pressure, and unexpected service failures can affect application availability.

**SENTINEL** is an infrastructure monitoring and incident-response platform designed to monitor host health through lightweight monitoring agents.

These agents will collect system-level metrics such as:

- CPU usage
- Memory usage
- Disk usage

The collected metrics will be sent to a FastAPI backend, where they will be validated, stored, and analyzed to identify potentially unhealthy infrastructure behaviour.

The long-term vision is to evolve SENTINEL into an intelligent incident-response platform that provides evidence-based insights and supports safe, controlled self-healing actions.

---

# 🌟 Project Highlights

- 🖥️ Infrastructure and host-level monitoring
- 📊 Metric ingestion and retrieval APIs
- ⚡ FastAPI-powered backend
- 🗄️ PostgreSQL database hosted on Supabase
- 🔄 SQLAlchemy ORM and Alembic migrations
- 🔍 Complete Agent CRUD APIs
- 📥 Metric creation and retrieval endpoints
- ❤️ Application and database health checks
- 🧪 Automated API testing using Pytest
- 🗃️ SQLite in-memory test database setup
- 🚨 Rule-based incident detection (planned)
- 🤖 Future AI-powered infrastructure insights
- 🛡️ Safe and controlled self-healing vision

---

# ✨ Features

## 🖥️ Agent Management

SENTINEL maintains a registry of monitoring agents.

Implemented capabilities:

- Register new monitoring agents.
- Retrieve all registered agents.
- Retrieve a specific agent using its ID.
- Update agent hostname and status.
- Delete registered agents.
- Handle requests for nonexistent agents with appropriate 404 responses.
- Track agent hostname and status.

## 📊 Metric Management

SENTINEL provides APIs to store and retrieve infrastructure metrics associated with registered agents.

Implemented capabilities:

- Accept CPU, memory, and disk usage metrics.
- Associate metrics with agents using foreign key relationships.
- Validate incoming metric data using Pydantic schemas.
- Store metric records in PostgreSQL.
- Retrieve all stored metrics.
- Retrieve metrics belonging to a specific agent.
- Serialize SQLAlchemy ORM objects using Pydantic response schemas.

## 🗄️ Database Management

- PostgreSQL database hosted on Supabase.
- SQLAlchemy 2.x for database interaction.
- Alembic for database schema migrations.
- Structured Agent and Metric database models.
- Database sessions managed through FastAPI dependencies.
- Database migration version tracking.

## ❤️ Health Monitoring

- Application liveness endpoint.
- Database readiness endpoint.
- Database connectivity verification.

## 🧪 Automated Testing

- Pytest for automated testing.
- FastAPI TestClient for API testing.
- Basic Python unit tests.
- Application liveness endpoint test.
- Agent CRUD API tests.
- Metric creation API test.
- Success and failure scenario testing.
- SQLite in-memory database configuration for test isolation.
- Database setup and cleanup fixture.
- FastAPI dependency overrides for isolated database testing.

## 🚨 Incident Management — Planned

- Configurable monitoring rules.
- Abnormal behaviour detection.
- Incident generation with supporting evidence.
- Incident acknowledgement and resolution workflows.

---

# 🧠 How It Works

The planned SENTINEL architecture:

```text
                 Monitored Host
                       |
                       ▼
                Monitoring Agent
                       |
              CPU / Memory / Disk
                       |
                       ▼
                 FastAPI Backend
                       |
                       ▼
                 Data Validation
                       |
                       ▼
               PostgreSQL Database
                    (Supabase)
                       |
                       ▼
                 Rule Evaluation
                       |
                       ▼
                Incident Detection
                       |
                       ▼
                 Operator Response
                       |
                       ▼
              Safe Self-Healing
                 (Future Scope)
```

---

# 🏗️ Tech Stack

| Category | Technology |
|---|---|
| Programming Language | Python 3.13 |
| Backend Framework | FastAPI |
| Database | PostgreSQL (Supabase) |
| ORM | SQLAlchemy 2.x |
| Database Migrations | Alembic |
| Database Driver | pg8000 |
| Data Validation | Pydantic |
| Configuration | Pydantic Settings |
| Testing Database | SQLite (in-memory) |
| Automated Testing | Pytest |
| API Testing | FastAPI TestClient |
| HTTP Communication | HTTPX |
| Monitoring Agent | Python, psutil (planned) |
| Background Jobs | Redis, Celery/RQ (planned) |
| Containerization | Docker (planned) |
| Cloud Deployment | AWS (planned) |
| AI Integration | Groq (planned) |

---

# 🔌 API Endpoints

SENTINEL currently provides Agent Management CRUD APIs and Metric ingestion/retrieval APIs.

| Method | Endpoint | Description | Status |
|---|---|---|---|
| GET | `/health/live` | Check application health | ✅ |
| GET | `/health/ready` | Check database connectivity | ✅ |
| POST | `/agents` | Register a new agent | ✅ |
| GET | `/agents` | Retrieve all agents | ✅ |
| GET | `/agents/{agent_id}` | Retrieve an agent by ID | ✅ |
| PATCH | `/agents/{agent_id}` | Update agent details | ✅ |
| DELETE | `/agents/{agent_id}` | Delete an agent | ✅ |
| POST | `/metrics` | Ingest a new metric record | ✅ |
| GET | `/metrics` | Retrieve all metric records | ✅ |
| GET | `/agents/{agent_id}/metrics` | Retrieve metrics for a specific agent | ✅ |

## Example: Register an Agent

**Request**

```http
POST /agents
```

```json
{
  "hostname": "server-01",
  "status": "online"
}
```

**Example Response**

```json
{
  "id": 1,
  "hostname": "server-01",
  "status": "online"
}
```

## Example: Ingest Metrics

**Request**

```http
POST /metrics
```

```json
{
  "agent_id": 1,
  "cpu_usage": 45.5,
  "memory_usage": 72.3,
  "disk_usage": 60.0
}
```

**Example Response**

```json
{
  "id": 1,
  "agent_id": 1,
  "cpu_usage": 45.5,
  "memory_usage": 72.3,
  "disk_usage": 60.0,
  "recorded_at": "2026-12-08T00:46:58.820871Z"
}
```

## Example: Retrieve Agent Metrics

```http
GET /agents/1/metrics
```

Returns metric records associated with the specified agent.

## API Documentation

FastAPI automatically generates interactive API documentation.

- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`

---

# 🧪 Testing

SENTINEL uses Pytest for automated testing and FastAPI TestClient for testing API endpoints.

### Run Tests

From the project root:

```bash
python -m pytest -v
```

### Current Test Coverage

**Agent APIs:**

- Agent creation.
- Retrieving all agents.
- Retrieving an agent by ID.
- Handling nonexistent agents.
- Updating an agent.
- Handling updates for nonexistent agents.
- Deleting an agent.
- Handling deletion of nonexistent agents.

**Metric APIs:**

- Metric creation.
- Validating the returned metric data.

**Other tests:**

- Basic Python function tests.
- Application liveness endpoint test.

**Confirmed results:**

- Agent CRUD test suite: 8 tests passing.
- Metric creation test: 1 test passing.

### Test Database Setup

SENTINEL includes an SQLite in-memory test database configuration.

The test setup uses:

- A separate SQLite test engine.
- SQLAlchemy session factory for test database sessions.
- FastAPI dependency overrides.
- A Pytest fixture to create and clean up test tables.
- Database isolation between individual tests.

This keeps automated database tests separate from the development PostgreSQL database.

---

# 📂 Project Structure

```text
Sentinel/
│
├── alembic/
│   ├── versions/
│   │   └── 6ad6f03df117_create_agents_and_metrics_tables.py
│   ├── env.py
│   └── script.py.mako
│
├── app/
│   ├── core/
│   │   └── config.py
│   │
│   ├── database/
│   │   ├── base.py
│   │   └── connection.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── agent.py
│   │   └── metric.py
│   │
│   ├── schemas/
│   │   ├── agent.py
│   │   └── metric.py
│   │
│   └── main.py
│
├── tests/
│   ├── conftest.py
│   ├── test_basic.py
│   ├── test_health.py
│   ├── test_agents.py
│   └── test_metrics.py
│
├── .env.example
├── .gitignore
├── alembic.ini
├── pytest.ini
├── requirements.txt
└── README.md
```

*The project structure will evolve as new modules and features are implemented.*

---

# ⚙️ Installation & Setup

## 1. Clone Repository

```bash
git clone https://github.com/Harshit-pundir/Sentinel.git
cd Sentinel
```

## 2. Create Virtual Environment

### Windows

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
APP_NAME=Sentinel
DATABASE_URL=postgresql+pg8000://USER:PASSWORD@HOST:5432/DATABASE
DEBUG=True
```

Replace the database placeholders with your PostgreSQL or Supabase connection details.

**Important:**

- Never commit your `.env` file.
- Never expose database credentials publicly.
- Keep `.env` in `.gitignore`.
- Use the appropriate database connection details for your environment.

## 5. Apply Database Migrations

Apply all pending migrations:

```bash
python -m alembic upgrade head
```

Check the current migration:

```bash
python -m alembic current
```

Generate a migration after modifying SQLAlchemy models:

```bash
python -m alembic revision --autogenerate -m "Describe your changes"
```

Always review generated migration files before applying them.

## 6. Run the Application

Start the FastAPI server from the project root:

```bash
python -m uvicorn app.main:app --reload --http h11
```

## 7. Run Automated Tests

Execute the test suite:

```bash
python -m pytest -v
```

## 8. Verify the Application

Once the server is running:

| Endpoint | Purpose |
|---|---|
| `http://127.0.0.1:8000/health/live` | Application health |
| `http://127.0.0.1:8000/health/ready` | Database connectivity |
| `http://127.0.0.1:8000/docs` | Interactive API documentation |

---

# 📌 Current Development Status

**Phase 1 — Backend Core**

SENTINEL is currently under active development. The backend foundation, database integration, migration workflow, Agent CRUD APIs, Metric APIs, and initial automated testing have been implemented.

## ✅ Completed

- [x] Initial FastAPI application setup
- [x] Application liveness endpoint
- [x] Database readiness endpoint
- [x] PostgreSQL connection configuration
- [x] Supabase PostgreSQL integration
- [x] SQLAlchemy 2.x declarative base
- [x] Initial Agent model
- [x] Initial Metric model
- [x] Alembic initialization and configuration
- [x] Initial database migration generated
- [x] Agent and Metric tables created
- [x] Migration successfully applied to Supabase
- [x] Alembic migration version tracking
- [x] Pydantic Agent schemas
- [x] Pydantic Metric schemas
- [x] FastAPI dependency injection for database sessions
- [x] Agent creation API
- [x] Retrieve all Agents API
- [x] Retrieve Agent by ID API
- [x] Update Agent API
- [x] Delete Agent API
- [x] Metric ingestion API
- [x] Retrieve all metrics API
- [x] Retrieve metrics by Agent ID API
- [x] Initial Pytest setup
- [x] FastAPI TestClient setup
- [x] Basic Python tests
- [x] Application liveness endpoint test
- [x] SQLite in-memory test database configuration
- [x] Test database setup and cleanup fixture
- [x] Agent CRUD automated tests
- [x] Agent CRUD success and failure scenario testing
- [x] Metric creation automated test

## 🚧 In Progress / Upcoming

- [ ] Expand Metric API test coverage
- [ ] Verify complete project test suite
- [ ] Service registry and Service model
- [ ] Authentication and authorization
- [ ] Monitoring agent implementation
- [ ] Alert rules and incident management

### Database Tables

| Table | Purpose |
|---|---|
| `agents` | Stores monitoring agent information |
| `metrics` | Stores CPU, memory, and disk usage metrics |
| `alembic_version` | Tracks applied database migrations |

---

# 🗺️ Development Roadmap

| Phase | Focus | Status |
|---|---|---|
| Phase 1 | Backend Core, Database, APIs, Authentication, Testing | 🚧 In Progress |
| Phase 2 | Redis and Background Jobs | ⏳ Planned |
| Phase 3 | Monitoring Agent and Real-time Metrics | ⏳ Planned |
| Phase 4 | Docker and Containerization | ⏳ Planned |
| Phase 5 | CI/CD with GitHub Actions | ⏳ Planned |
| Phase 6 | AWS Deployment | ⏳ Planned |
| Phase 7 | AI-powered Insights and Safe Self-Healing | ⏳ Planned |

---

# 🔐 Security Principles

SENTINEL aims to follow security-first engineering principles:

- Secure agent authentication.
- Least-privilege access.
- Evidence-based incident analysis.
- Allowlisted remediation actions.
- Human approval for sensitive operations.
- Audit logging for important actions.

AI-generated recommendations will not be allowed to execute arbitrary system commands.

---

# 🌱 Project Vision

SENTINEL aims to evolve from a basic infrastructure monitoring backend into an intelligent incident-response platform.

The goal is not just to detect infrastructure problems, but also to understand their causes, provide useful evidence, and enable safe and controlled remediation.

The project is being developed incrementally, with a strong focus on understanding backend fundamentals, reliable database design, and practical software engineering.

---

# 🤝 Contributing

Contributions and suggestions are welcome!

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Commit your changes.
5. Open a Pull Request.

---

<div align="center">

## ⭐ Support the Project

If you find SENTINEL interesting, consider giving the repository a **Star ⭐** on GitHub.

**Made with ❤️ by Harshit Pundir**

</div>