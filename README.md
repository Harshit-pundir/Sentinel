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

## 🌟 Project Highlights

- 🖥️ Infrastructure and host-level monitoring foundation
- 📊 Metric ingestion and retrieval APIs
- ⚡ FastAPI-powered backend
- 🗄️ PostgreSQL database hosted on Supabase
- 🔄 SQLAlchemy ORM and Alembic migrations
- 🔍 Complete Agent CRUD APIs
- 📥 Metric creation and retrieval endpoints
- 🔐 User registration and login APIs
- 🔑 Argon2id-based password hashing
- 🎟️ JWT access-token generation and verification
- 🔄 Refresh-token generation, hashing, validation, and rotation
- 🚪 Logout API with refresh-token revocation
- 🛡️ Bearer-token authentication for protected APIs
- 👤 Current-user authentication dependency
- 🔒 User-based Agent and Metric ownership isolation
- ❤️ Application and database health checks
- 🧪 Automated API testing using Pytest
- 🗃️ SQLite in-memory test database
- 🚨 Rule-based incident detection (planned)
- 🤖 Future AI-powered infrastructure insights
- 🛡️ Safe and controlled self-healing vision

---

# ✨ Features

## 🖥️ Agent Management

SENTINEL maintains a registry of monitoring agents.

Implemented capabilities:

- Register new monitoring agents.
- Retrieve all agents belonging to the authenticated user.
- Retrieve a specific agent using its ID.
- Update agent hostname and status.
- Delete registered agents.
- Handle nonexistent or unauthorized agents with appropriate 404 responses.
- Associate agents with their owning users.
- Prevent users from accessing other users' agents.

## 📊 Metric Management

SENTINEL provides APIs to store and retrieve infrastructure metrics associated with registered agents.

Implemented capabilities:

- Accept CPU, memory, and disk usage metrics.
- Associate metrics with agents using foreign key relationships.
- Validate incoming metric data using Pydantic schemas.
- Store metric records in PostgreSQL.
- Retrieve metrics belonging to the authenticated user.
- Retrieve metrics for a specific owned agent.
- Prevent users from submitting metrics for agents they do not own.
- Serialize SQLAlchemy ORM objects using Pydantic response schemas.

## 🔐 Identity and Security

Implemented capabilities:

- SQLAlchemy User model.
- Unique email constraint.
- Secure password storage using Argon2id.
- Password hashing and verification through `pwdlib`.
- User registration endpoint (`POST /auth/register`).
- User login endpoint (`POST /auth/login`).
- Refresh-token endpoint (`POST /auth/refresh`) with token validation and rotation.
- Logout endpoint (`POST /auth/logout`) with refresh-token revocation.
- Refresh tokens are hashed before being stored in the database.
- Invalid, expired, and revoked refresh tokens are rejected.
- Duplicate email detection with HTTP 409 Conflict.
- JWT access-token generation using PyJWT and HS256.
- Configurable access-token expiry.
- JWT signature and expiry validation.
- HTTP Bearer authentication using FastAPI's `HTTPBearer`.
- Current-user retrieval through `get_current_user` dependency.
- Protected Agent and Metric APIs.
- User-based resource ownership and access isolation.

Upcoming capabilities:

- Role-based access control.
- Additional authorization and edge-case tests.

## 🗄️ Database Management

- PostgreSQL database hosted on Supabase.
- SQLAlchemy 2.x for database interaction.
- Alembic for database schema migrations.
- Agent, Metric, User, and RefreshToken database models.
- User ownership relationship for agents.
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
- Agent ownership isolation test.
- Metric API tests.
- Registration and login API tests.
- Refresh-token validation, rotation, reuse, and expiry tests.
- Logout success, invalid-token, and already-revoked-token tests.
- Success and failure scenario testing.
- SQLite in-memory database configuration.
- Database setup and cleanup fixtures.
- FastAPI dependency overrides for isolated database testing.
- Separate test database to avoid affecting the development database.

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
| Password Hashing | pwdlib with Argon2id |
| Token Authentication | PyJWT (HS256) |
| HTTP Authentication | FastAPI HTTPBearer |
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

| Method | Endpoint | Description | Status |
|---|---|---|---|
| GET | `/health/live` | Check application health | ✅ |
| GET | `/health/ready` | Check database connectivity | ✅ |
| POST | `/agents` | Register a new agent | 🔐 |
| GET | `/agents` | Retrieve owned agents | 🔐 |
| GET | `/agents/{agent_id}` | Retrieve an owned agent | 🔐 |
| PATCH | `/agents/{agent_id}` | Update an owned agent | 🔐 |
| DELETE | `/agents/{agent_id}` | Delete an owned agent | 🔐 |
| POST | `/metrics` | Ingest a metric for an owned agent | 🔐 |
| GET | `/metrics` | Retrieve owned metric records | 🔐 |
| GET | `/agents/{agent_id}/metrics` | Retrieve metrics for an owned agent | 🔐 |
| POST | `/auth/register` | Register a new user | ✅ |
| POST | `/auth/login` | Login and issue access and refresh tokens | ✅ |
| POST | `/auth/refresh` | Validate and rotate refresh token | ✅ |
| POST | `/auth/logout` | Revoke a refresh token | ✅ |

🔐 Protected endpoints require a valid Bearer access token.

## API Documentation

FastAPI automatically generates interactive API documentation.

- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`

---

# 🧪 Testing

SENTINEL uses Pytest and FastAPI TestClient for automated API testing.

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
- Agent ownership isolation between users.

**Metric APIs:**

- Metric creation.
- Retrieving metric records.
- Retrieving metrics by agent ID.
- Validating incoming metric data.

**Authentication tests:**

- User registration and duplicate-email handling.
- User login and invalid-credential handling.
- Access-token validation.
- Refresh-token hashing, rotation, expiry, and reuse rejection.
- Logout success, invalid-token, and already-revoked-token handling.

**Other tests:**

- Basic Python function tests.
- Application liveness and database readiness tests.

Run `python -m pytest -v` to see the current test count and results. The previously recorded 16-test result is outdated and has been removed.

### Test Database Setup

SENTINEL uses an SQLite in-memory test database.

The test setup includes:

- A separate SQLite test engine.
- SQLAlchemy session factory.
- FastAPI dependency overrides.
- Pytest fixtures for creating and cleaning up test tables.
- Dependency overrides for authenticated test users.
- Separate test users for ownership testing.

This keeps automated database tests separate from the development PostgreSQL database.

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
SECRET_KEY=your-generated-secret-key
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Replace the database placeholders with your PostgreSQL or Supabase connection details.

**Important:**

- Never commit your `.env` file.
- Generate a strong random `SECRET_KEY` for JWT signing.
- Never publish real database credentials or secret keys.
- Keep `.env` in `.gitignore`.
- Configure the appropriate database connection details for your environment.

## 5. Apply Database Migrations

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

```bash
python -m uvicorn app.main:app --reload --http h11
```

## 7. Run Automated Tests

```bash
python -m pytest -v
```

## 8. Verify the Application

| Endpoint | Purpose |
|---|---|
| `http://127.0.0.1:8000/health/live` | Application health |
| `http://127.0.0.1:8000/health/ready` | Database connectivity |
| `http://127.0.0.1:8000/docs` | Interactive API documentation |

---

# 📌 Current Development Status

**Phase 1 — Backend Core, Authentication and Ownership**

SENTINEL is currently under active development.

The backend foundation, database integration, migrations, Agent CRUD APIs, Metric APIs, user registration and login, password hashing, JWT authentication, protected endpoints, user ownership isolation, refresh-token rotation, logout/revocation, and automated testing have been implemented.

## ✅ Completed

- [x] Initial FastAPI application setup
- [x] Application liveness endpoint
- [x] Database readiness endpoint
- [x] PostgreSQL connection configuration
- [x] Supabase PostgreSQL integration
- [x] SQLAlchemy 2.x declarative base
- [x] Agent, Metric and User models
- [x] Alembic initialization and configuration
- [x] Database migrations
- [x] Pydantic Agent schemas
- [x] Pydantic Metric schemas
- [x] Pydantic User schemas
- [x] FastAPI database dependency injection
- [x] Agent creation API
- [x] Retrieve all Agents API
- [x] Retrieve Agent by ID API
- [x] Update Agent API
- [x] Delete Agent API
- [x] Metric ingestion API
- [x] Retrieve all metrics API
- [x] Retrieve metrics by Agent ID API
- [x] SQLite in-memory testing database
- [x] Test database setup and cleanup fixtures
- [x] Agent CRUD automated tests
- [x] Metric API automated tests
- [x] User registration API
- [x] User login API
- [x] Refresh-token model and database migration
- [x] Refresh-token hashing and database storage
- [x] Refresh-token validation and rotation API
- [x] Expired and revoked refresh-token rejection
- [x] Logout API with refresh-token revocation
- [x] Authentication and refresh-token automated tests
- [x] Argon2id password hashing and verification
- [x] JWT access-token generation using PyJWT
- [x] Configurable access-token expiry
- [x] JWT decoding with signature and expiry validation
- [x] HTTP Bearer authentication
- [x] Current-user dependency
- [x] Protected Agent and Metric endpoints
- [x] Agent ownership isolation
- [x] Metric ownership filtering through associated agents
- [x] Agent ownership automated test

## 🚧 In Progress / Upcoming

- [ ] Dedicated Metric ownership isolation tests
- [ ] Role-based access control
- [ ] Service registry and Service model
- [ ] Associate agents with registered services
- [ ] Monitoring agent implementation
- [ ] Real-time metric collection
- [ ] Alert rules and incident management

### Database Tables

| Table | Purpose |
|---|---|
| `users` | Stores user account information and password hashes |
| `agents` | Stores monitoring agent information and ownership |
| `metrics` | Stores CPU, memory, and disk usage metrics |
| `refresh_tokens` | Stores hashed refresh tokens, expiry, and revocation details |
| `alembic_version` | Tracks applied database migrations |

---

# 🗺️ Development Roadmap

| Phase | Focus | Status |
|---|---|---|
| Phase 1 | Backend Core, Database, Authentication, Ownership and Testing | 🚧 In Progress |
| Phase 2 | Service Registry and Agent Integration | ⏳ Planned |
| Phase 3 | Monitoring Agent and Real-time Metrics | ⏳ Planned |
| Phase 4 | Redis and Background Processing | ⏳ Planned |
| Phase 5 | Alerting and Incident Management | ⏳ Planned |
| Phase 6 | Docker, CI/CD and AWS Deployment | ⏳ Planned |
| Phase 7 | AI-powered Insights and Safe Self-Healing | ⏳ Planned |

---

# 🔐 Security Principles

SENTINEL aims to follow security-first engineering principles:

- Secure password storage using dedicated password hashing.
- JWT-based authentication.
- User-based resource ownership.
- Least-privilege access.
- Evidence-based incident analysis.
- Allowlisted remediation actions.
- Human approval for sensitive operations.
- Audit logging for important actions.

AI-generated recommendations will not be allowed to execute arbitrary system commands.

---

# 🌱 Project Vision

SENTINEL aims to evolve from a backend monitoring foundation into an intelligent incident-response platform.

The goal is not just to detect infrastructure problems, but also to understand their causes, provide useful evidence, and enable safe and controlled remediation.

The project is being developed incrementally, with a strong focus on understanding backend fundamentals, reliable database design, security, and practical software engineering.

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

If you find SENTINEL interesting, consider giving the repository a **Star ⭐**.

**Made with ❤️ by Harshit Pundir**

</div>