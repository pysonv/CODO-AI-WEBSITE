# CodoAI Backend Engineering Standard

**Version:** 1.0.0
**Project:** CodoAI Product Website
**Stack:** FastAPI · PyMongo · MongoDB Atlas · Google Gemini API
**Status:** Living Document — update this file when architecture decisions change.

---

## Table of Contents

1. [Project Philosophy](#1-project-philosophy)
2. [Folder Responsibilities](#2-folder-responsibilities)
3. [Layer Rules](#3-layer-rules)
4. [API Standards](#4-api-standards)
5. [Database Standards](#5-database-standards)
6. [Error Handling Standards](#6-error-handling-standards)
7. [Logging Standards](#7-logging-standards)
8. [Security Standards](#8-security-standards)
9. [Repository Pattern Rules](#9-repository-pattern-rules)
10. [Service Layer Rules](#10-service-layer-rules)
11. [Route Layer Rules](#11-route-layer-rules)
12. [Coding Standards](#12-coding-standards)
13. [Testing Standards](#13-testing-standards)
14. [Git Workflow](#14-git-workflow)
15. [AI Development Rules](#15-ai-development-rules)
16. [Definition of Done](#16-definition-of-done)
17. [Future Scalability](#17-future-scalability)

---

## 1. Project Philosophy

This project follows a **production-first, long-term engineering mindset**. Every decision must consider maintainability, testability, and team scalability — not just immediate delivery.

### Clean Architecture

Code is organised in concentric layers where **inner layers never depend on outer layers**. The database is a detail. Business logic must not be aware of HTTP, MongoDB, or any external framework.

```
React Frontend
      │
      ▼
 FastAPI Routes
      │
      ▼
   Services
      │
      ▼
 Repositories
      │
      ▼
 MongoDB Atlas
```

The dependency rule: **each layer only communicates with the layer directly beneath it.** Routes never touch repositories. Services never touch route logic.

### SOLID Principles

| Principle | Application |
|-----------|-------------|
| **S**ingle Responsibility | Each file, class, and function has one reason to change. |
| **O**pen/Closed | Extend behaviour with new services/repositories, never by patching existing ones. |
| **L**iskov Substitution | Repository interfaces must be replaceable without breaking services. |
| **I**nterface Segregation | Keep Pydantic schemas small and purpose-specific. |
| **D**ependency Inversion | Services receive database handles via dependency injection, never by importing `db` globally. |

### Separation of Concerns

Every concern belongs to exactly one layer. HTTP handling, business rules, and database queries are never mixed in the same function.

### DRY — Don''t Repeat Yourself

If the same logic appears in two places, it belongs in a shared utility, a base repository, or a service method. Duplication is a bug waiting to happen.

### KISS — Keep It Simple

The simplest solution that correctly solves the problem is the right solution. Avoid over-engineering. Prefer readable code over clever code.

### Production-First Mindset

- All environment variables are externalised. No secrets in code.
- All inputs are validated before they reach business logic.
- All errors are caught, logged, and surfaced with meaningful messages.
- Every endpoint is documented in Swagger automatically.

---

## 2. Folder Responsibilities

```
backend/
└── app/
    ├── api/
    ├── config/
    ├── core/
    ├── database/
    ├── middleware/
    ├── models/
    ├── repositories/
    ├── schemas/
    ├── services/
    ├── utils/
    ├── database.py
    ├── main.py
    └── settings.py
```

---

### `api/`

**Purpose:** Organises all API route files grouped by feature.

**Belongs here:**
- Feature-specific routers (e.g., `contact.py`, `chat.py`, `demo.py`)
- API versioning sub-directories (`v1/`)
- Router registration

**Must never contain:**
- Business logic
- Database queries
- Pydantic model definitions
- Direct PyMongo calls

---

### `schemas/`

**Purpose:** Defines the data contracts for incoming requests and outgoing responses.

**Belongs here:**
- Pydantic `BaseModel` classes for request validation
- Pydantic `BaseModel` classes for response serialisation
- Enum definitions used in API contracts

**Must never contain:**
- Business logic
- Database interaction
- MongoDB document structures

**Naming convention:** Use descriptive suffixes — `ContactRequest`, `ContactResponse`, `DemoRequest`.

---

### `models/`

**Purpose:** Defines the structure of MongoDB documents as Python dataclasses or TypedDicts. These represent the database-layer shape of data.

**Belongs here:**
- MongoDB document structure definitions
- Field-level documentation for collections
- Any data class used specifically to represent a stored record

**Must never contain:**
- HTTP validation rules (that is schemas'' job)
- Business logic
- API response formatting

---

### `services/`

**Purpose:** Contains all business logic. Services orchestrate calls to repositories, apply rules, and return results.

**Belongs here:**
- Business rule validation
- Orchestration of multiple repository calls
- AI integrations (Gemini API calls)
- Email notification triggers
- Transformation of data between schemas and models

**Must never contain:**
- PyMongo queries
- Direct database calls
- HTTP-specific code (status codes, headers, Request/Response objects)

---

### `repositories/`

**Purpose:** Encapsulates all direct database interactions. A repository is the only place where PyMongo queries exist.

**Belongs here:**
- `insert_one`, `find_one`, `find`, `update_one`, `delete_one` calls
- Query builders
- Index creation helpers

**Must never contain:**
- Business logic
- Input validation (schemas validate at the route layer)
- Knowledge of HTTP or FastAPI

---

### `middleware/`

**Purpose:** Houses custom ASGI middleware that runs before and after every request.

**Belongs here:**
- Request/response logging middleware
- Rate limiting middleware
- Custom authentication middleware (future)
- Request correlation ID injection

**Must never contain:**
- Business logic
- Database queries

---

### `config/`

**Purpose:** Advanced configuration objects beyond the basic `settings.py`.

**Belongs here:**
- Gemini API configuration objects
- CORS configuration objects
- Feature flag definitions

---

### `core/`

**Purpose:** Foundation utilities that are framework-agnostic and project-wide.

**Belongs here:**
- Centralised exception classes (`AppException`, `NotFoundError`, `ValidationError`)
- Global exception handlers registered to the FastAPI app
- Shared dependency injection providers
- Base repository interface/class

**Must never contain:**
- Feature-specific code
- Business logic

---

### `database/`

**Purpose:** Houses database connection management and setup.

**Belongs here:**
- Connection factory functions
- Connection pool configuration
- Migration scripts (future)

---

### `utils/`

**Purpose:** Pure helper functions with no dependencies on FastAPI, PyMongo, or business logic.

**Belongs here:**
- Date/time utilities
- String formatting helpers
- Response formatting helpers
- Common validators

**Must never contain:**
- Framework-specific code
- Business logic

---

## 3. Layer Rules

### Communication Rules

```
Route → Schema (validation) → Service → Repository → MongoDB
```

| From | May communicate with | May NOT communicate with |
|------|---------------------|--------------------------|
| Route | Service, Schema | Repository, Database, Model |
| Service | Repository, Utils, External APIs | Route layer, HTTP objects |
| Repository | Database (`db`), Model | Service, Route, Schema |
| Schema | Utils | Everything else |
| Model | Nothing | Everything |

Violations of these rules are **architecture violations** and must be rejected during review.

---

### Routes

- Routes are thin controllers. Their only responsibility is to accept a validated schema, pass it to a service, and return a response.
- Routes must use FastAPI''s `Depends()` for all dependencies.
- No `if/else` business logic in routes.
- No PyMongo calls in routes.
- Maximum acceptable function body: **10 lines**.

---

### Services

- Services contain all business logic.
- Services must validate business rules (e.g., "an email may not submit more than 3 requests per day").
- Services orchestrate repository calls.
- Services must not know the difference between HTTP and a CLI call.
- Services return plain Python objects or Pydantic models — never HTTP responses.

---

### Repositories

- Repositories are pure data access objects.
- One repository per MongoDB collection.
- Method names must describe the database operation in plain English: `insert_contact`, `find_contact_by_email`, `update_status_by_id`.
- Repositories receive the `db` instance via constructor injection — they do not import `db` globally.
- Repositories return plain Python dictionaries or `None`. They do not raise HTTP exceptions.

---

### Schemas

- Request schemas validate and sanitise incoming data.
- Response schemas define the exact shape of data returned to the client.
- Never reuse the same schema for both request and response.
- Use `Field(...)` with descriptions for all fields to improve Swagger documentation.

---

### Models

- Models are documentation-grade type definitions for MongoDB documents.
- They are never used for HTTP serialisation.
- Every model must include: `_id`, `created_at`, `updated_at`, `status`.

---

## 4. API Standards

### Request Validation

All request bodies must be defined as Pydantic `BaseModel` schemas. FastAPI automatically validates and returns `422 Unprocessable Entity` for invalid payloads. Add custom validators using `@validator` or `@field_validator` for business-level rules.

### Response Models

All endpoints must declare a `response_model`. This ensures sensitive fields are never accidentally exposed and Swagger documentation is accurate.

### HTTP Status Codes

| Scenario | Status Code |
|----------|-------------|
| Successful retrieval | `200 OK` |
| Successful creation | `201 Created` |
| No content | `204 No Content` |
| Bad request | `400 Bad Request` |
| Validation error | `422 Unprocessable Entity` |
| Not found | `404 Not Found` |
| Conflict | `409 Conflict` |
| Server error | `500 Internal Server Error` |

### REST Conventions

- Use **nouns** for resource names, never verbs: `/contact`, `/demo-requests`
- Use **plural nouns** for collections: `/demo-requests`
- Use **kebab-case** for URL paths: `/demo-requests`, `/chat-messages`
- Use **snake_case** for JSON fields: `full_name`, `created_at`

### Versioning Strategy

All routes are versioned from day one:

```
/api/v1/contact
/api/v1/demo-requests
/api/v1/chat
```

When breaking changes are required, create `/api/v2/` routes. Never modify an existing versioned endpoint in a breaking way.

### Naming Conventions

| Resource | Method | Path |
|----------|--------|------|
| Submit contact form | POST | `/api/v1/contact` |
| Submit demo request | POST | `/api/v1/demo-requests` |
| Send chat message | POST | `/api/v1/chat` |
| Health check | GET | `/` |

### Pagination Strategy

All list endpoints must support offset pagination:

```
GET /api/v1/demo-requests?page=1&limit=20
```

Response envelope:

```json
{
  "data": [],
  "total": 0,
  "page": 1,
  "limit": 20
}
```

### Filtering and Sorting

- Filtering via query parameters: `?status=pending&purpose=demo`
- Sorting via query parameters: `?sort_by=created_at&order=desc`

---

## 5. Database Standards

### Collection Naming

- Use **plural snake_case**: `demo_requests`, `contact_messages`, `chat_logs`
- Never use camelCase or PascalCase for collection names.

### Document Structure

Every document in every collection must contain:

```json
{
  "_id": "ObjectId (auto-generated)",
  "status": "string (active | archived | deleted)",
  "created_at": "UTC ISO 8601 datetime",
  "updated_at": "UTC ISO 8601 datetime"
}
```

### Indexes

- Create indexes for any field used in query filters: `email`, `status`, `created_at`.
- Create compound indexes for frequent query patterns.
- Never query without an index on large collections.
- Document all indexes in `models/` files.

### ObjectId Usage

- All `_id` fields use MongoDB''s native `ObjectId`.
- When serialising to JSON, convert `ObjectId` to `str`.
- Never expose raw `ObjectId` objects in API responses.

### UTC Timestamps

- **Always store timestamps in UTC.**
- Use `datetime.now(timezone.utc)` — never `datetime.now()`.
- Always set both `created_at` on insert and `updated_at` on every update.

---

## 6. Error Handling Standards

### Central Exception Handling

All exceptions must be caught and handled by a centralised exception handler registered on the FastAPI `app` instance in `core/`.

### Error Response Format

```json
{
  "error": true,
  "message": "A human-readable message explaining the error",
  "detail": "Optional technical detail for debugging"
}
```

### HTTPException Usage

- Only raise `HTTPException` inside **route handlers** or the **core exception handler**.
- Services must raise domain-specific exceptions (e.g., `DuplicateEmailError`, `ResourceNotFoundError`).
- Repositories must raise generic exceptions (e.g., `DatabaseError`).

### Logging of Errors

All caught exceptions must be logged with the full stack trace using `logging.exception()`. Never silently swallow exceptions.

---

## 7. Logging Standards

### Log Levels

| Level | Usage |
|-------|-------|
| `INFO` | Normal operations: request received, record inserted, service called |
| `WARNING` | Unexpected but recoverable situations |
| `ERROR` | Failures: database error, external API failure, unhandled exception |

### Log Formatting

```
[TIMESTAMP] [LEVEL] [MODULE] MESSAGE

[2026-07-10 00:00:00 UTC] [INFO] [contact_service] Contact form submitted: id=abc123
[2026-07-10 00:00:01 UTC] [ERROR] [database] MongoDB insert failed: timeout
```

### Sensitive Data Rules

- **Never log** email addresses, phone numbers, or passwords in plaintext.
- **Never log** API keys, secrets, or tokens.
- Log only IDs, operation names, and timestamps for user-related events.

---

## 8. Security Standards

### Environment Variables

- All secrets, URIs, and API keys must live in `.env`.
- `.env` must be in `.gitignore` — **it must never be committed to version control**.
- Provide a `.env.example` file with placeholder values for onboarding.

### Secrets

- `MONGODB_URI` — MongoDB Atlas connection string.
- `GEMINI_API_KEY` — Google Gemini API key.
- `DATABASE_NAME` — MongoDB database name.
- `SECRET_KEY` — For future JWT signing.

### CORS

- In development: allow `http://localhost:5173` only.
- In production: restrict to the exact production domain.
- Never use `allow_origins=["*"]` in production.

### Rate Limiting

- Apply rate limiting to all public-facing endpoints from day one.
- Sensitive endpoints (chat, contact form) must have lower limits than health checks.

### Future Authentication

- Use JWT (JSON Web Tokens).
- Use short-lived access tokens (15 minutes) and long-lived refresh tokens (7 days).
- Never store JWTs in localStorage — use `httpOnly` cookies.

---

## 9. Repository Pattern Rules

### Responsibilities

The repository''s only job is to translate between the application and the database.

| Responsibility | Example |
|----------------|---------|
| Insert one document | `insert_contact(data: dict) -> str` |
| Find by field | `find_by_email(email: str) -> dict` |
| Update a field | `update_status(id: str, status: str) -> bool` |
| Count documents | `count_by_status(status: str) -> int` |

### Forbidden Practices in Repositories

- Raising `HTTPException`
- Calling Gemini API or any external service
- Applying business rules
- Importing FastAPI `Request` or `Response` objects
- Accessing `settings` directly

### Proper Responsibility Separation

```
CORRECT:
  ContactRepository:  insert_contact(data)
  ContactService:     validate no duplicate → call repository → trigger notification
  ContactRoute:       receive request schema → call service → return response

INCORRECT:
  ContactRoute:       insert directly into MongoDB
  ContactService:     db.contact_messages.insert_one(...)
  ContactRepository:  apply business rule before inserting
```

---

## 10. Service Layer Rules

- Services receive validated Pydantic schema objects from routes.
- Services call one or more repositories to read/write data.
- Services handle all decision-making and business rules.
- Services return Pydantic response models or raise domain exceptions.
- Services must not call `db` directly.
- The phrase `db.collection.find_one(...)` must **never appear** in a service file.

---

## 11. Route Layer Rules

A route function must be short. Its only responsibilities are:

1. Accept a validated request body.
2. Call one service method.
3. Return a response model.

- No business logic in routes.
- No database access in routes.
- Use FastAPI''s `Depends()` for all dependencies.

---

## 12. Coding Standards

### PEP8

All Python code must comply with PEP8. Use `black` for formatting and `ruff` for linting.

### Type Hints

All function signatures must include type hints for parameters and return types.

### Docstrings

All public functions and classes must have docstrings following Google style.

### Function Size

- Target: **under 20 lines** per function.
- Hard limit: **40 lines**.

### Naming Conventions

| Type | Convention | Example |
|------|-----------|---------|
| Variable | `snake_case` | `full_name`, `created_at` |
| Function | `snake_case` | `insert_contact`, `find_by_email` |
| Class | `PascalCase` | `ContactService`, `DemoRepository` |
| Constant | `UPPER_SNAKE_CASE` | `MAX_CHAT_HISTORY` |
| File | `snake_case` | `contact_service.py` |

### Imports

1. Standard library imports
2. Third-party library imports
3. Internal project imports

Use absolute imports only.

---

## 13. Testing Standards

### Swagger Testing

Every new endpoint must be tested in Swagger UI (`/docs`) immediately after implementation: happy path, validation failures, and edge cases.

### Manual API Testing

Use Postman or Insomnia to verify correct HTTP status codes, error response formats, and edge cases.

### Frontend Integration Testing

After a backend feature is implemented, verify with the React frontend that forms submit correctly, errors display properly, and CORS is not blocking requests.

### MongoDB Verification

After each data write, verify in MongoDB Atlas that the document was inserted with all required fields, `created_at` in UTC, and a valid `ObjectId`.

### Regression Testing

Before any deployment, re-test the health check and all existing endpoints that were not modified.

---

## 14. Git Workflow

### Feature Branches

Never commit directly to `main`.

```
feature/contact-api
feature/chat-gemini-integration
fix/demo-validation-error
docs/backend-engineering-standard
```

### Commit Message Conventions

Follow Conventional Commits:

```
feat(contact): add POST /api/v1/contact endpoint
fix(database): handle MongoClient connection timeout
docs(backend): add engineering standard document
```

**Types:** `feat`, `fix`, `docs`, `refactor`, `test`, `chore`

### Small Commits

Commit one logical change at a time. A commit should be reviewable in under 5 minutes.

### Pull Request Guidelines

Every PR must include: description of what changed and why, Swagger testing confirmation, and MongoDB data verification confirmation.

---

## 15. AI Development Rules

### General Rules

| Rule | Rationale |
|------|-----------|
| Never modify unrelated files. | Prevent scope creep and regressions. |
| Never refactor working code unless explicitly requested. | Working code must not change without a stated reason. |
| Generate one feature at a time. | Keeps changes reviewable, testable, and reversible. |
| Follow the project architecture exactly. | All new code must respect the layering defined in this document. |
| Preserve backward compatibility. | Existing APIs must not break when new features are added. |
| Ask for clarification instead of guessing. | Ambiguous requirements must be resolved before generating code. |
| Keep generated code modular. | No monolithic functions or files. |
| Avoid duplicate code. | Never recreate logic that already exists elsewhere. |

### Phase-Based Development

AI assistants must never skip phases. Each phase must be reviewed and approved before proceeding:

- **Phase 1:** Foundation (folder structure, configuration, database, health check)
- **Phase 2:** Feature APIs (routes, schemas, services, repositories per feature)
- **Phase 3:** Integrations (Gemini AI, email notifications)
- **Phase 4:** Security hardening and rate limiting

### Stop and Report

After completing any phase, AI assistants must:
1. Report all files created or modified.
2. Confirm no unrelated files were changed.
3. Confirm the server starts without errors.
4. Wait for explicit approval before continuing.

---

## 16. Definition of Done

A feature is considered **complete** only when **all** of the following are true:

| Criterion | Verification |
|-----------|-------------|
| Code compiles | `uvicorn app.main:app` starts without errors |
| API endpoint works | Swagger UI returns expected response for valid input |
| Input validation works | Invalid requests return `422` with meaningful messages |
| MongoDB stores data correctly | Document visible in Atlas with all required fields |
| Swagger documentation is accurate | `response_model` matches actual response |
| Frontend integration works | React form submits successfully |
| Error cases handled | All failure scenarios return correct status codes |
| Logging is present | Successful operations log `INFO`; failures log `ERROR` |
| Engineering standard followed | Layers respected; no cross-layer violations |
| No unrelated files modified | Git diff only shows files relevant to the feature |

---

## 17. Future Scalability

### Admin Panel

Add an `admin/` sub-directory in `api/` protected by role-based middleware. The same services and repositories are reused. No business logic changes.

### Authentication and JWT

Add an `auth` service, JWT middleware, and inject the current user via `Depends(get_current_user)` into routes. No existing services or repositories require modification.

### Role-Based Access Control

Add a `roles` field to the user document. Implement a `require_role(role: str)` dependency. Routes declare which role they require.

### File Uploads

Add a dedicated `uploads` service and repository. Files are stored in object storage (S3 or GCS). Only the URL reference is stored in MongoDB.

### Payment Gateway

Add a `payments` service that interfaces with Stripe or Razorpay. No payment logic leaks into routes or repositories.

### Notifications

Add a `notifications` service for email (SendGrid), SMS, or push notifications. Other services call the notification service after their primary operation completes.

### AI Agents

Gemini API calls are isolated within services. To add more sophisticated AI workflows, expand the `services/` layer with dedicated AI service files. The HTTP layer remains unaware of AI internals.

### Microservices

The modular structure allows each domain (contact, chat, demo, auth) to be extracted into its own FastAPI service. The repository pattern ensures database abstraction is already in place.

---

*This document is a living standard. Any architectural decision not covered here must be discussed, agreed upon, and added to this document before implementation.*

**Last Updated:** 2026-07-10
**Maintained by:** CodoAI Engineering Team
