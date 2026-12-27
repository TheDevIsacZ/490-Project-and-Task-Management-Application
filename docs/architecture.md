# BuildCraft Software Architecture

**COMP 490 · P2 prototype and planned task design · 2026-12-27**

## 1. Architecture Overview

### 1.1 Summary

BuildCraft is a FastAPI application for planning RPG character builds and
tracking their tasks. Routes serve the HTTP interface, Pydantic defines the
request and response data, and services coordinate operations against SQLite
through SQLAlchemy. P2 covers creating and listing builds (FR-01 and FR-02).
P3 adds task management and progress tracking. [Requirements](requirements.md) ·
[Backlog](backlog.md)

### 1.2 Architecture Goals

- Return the same IDs and field values after a restart so a player can
  recognize saved builds (FR-01, FR-02, NFR-004).
- Reject invalid input before any write. Keep the HTTP, validation, service,
  and persistence code in separate modules (NFR-005).
- Allow build operations to be tested against an empty, temporary database
  without relying on saved player data (NFR-006).

### 1.3 Constraints and Assumptions

One player runs a local Python 3.12+ application. The default SQLite location
is relative to the working directory. The demo assumes the player starts the
server from the same project root each time and can write to `data/`.

## 2. System Context

The player enters build information manually. For the P2 demo, the player
sends requests from FastAPI’s interactive documentation at `/docs`. The app
stores records in a local SQLite file. [Project proposal](project-proposal.md)

## 3. Solution Structure

| Component | P2 responsibility | Related requirements |
| --- | --- | --- |
| `app/api` | Receives `POST /builds` and `GET /builds` and calls the build service. | FR-01, FR-02 |
| `app/schemas` | Validates a create request and defines the fields returned for a saved build. | FR-01, FR-02 |
| `app/services` | Creates builds and retrieves saved builds through the request’s database session. | FR-01, FR-02 |
| `app/models` | Maps the `Build` entity to a SQLite table and defines its columns. | FR-01, FR-02 |
| `app/database` | Provides the existing engine, declarative base, and request-scoped sessions. | FR-01, FR-02 |

### 3.1 System Architecture Diagram

```mermaid
flowchart TD
    Player["Player in /docs"] -->|POST or GET| Route["FastAPI build route"]
    Route -->|POST body| Input["Pydantic BuildCreate"]
    Input -->|Valid build| Service["Build service"]
    Route -->|List builds| Service
    Service <-->|Save or query| Session["SQLAlchemy session and Build model"]
    Session <-->|Read or write| Database[("SQLite file")]
    Service -->|Saved records| Output["Route uses Pydantic BuildRead"]
    Output -->|JSON response| Player
    Input -->|Invalid name| Error["HTTP 422 before any write"]
```

On a create request, FastAPI uses `BuildCreate` to reject blank or
whitespace-only names before the service writes anything. A valid request
reaches the service, which saves the build through the SQLAlchemy session.
On a list request, the service reads saved builds through the same session
dependency. FastAPI uses `BuildRead` to shape each returned build, including
its saved ID. The list endpoint returns a collection of those records.

### 3.2 Dependency Rules

- Routes handle HTTP and delegate build operations to the service.
- The service uses the ORM model with the database session supplied by the
  route. Pydantic schemas define the data returned to the player.

## 4. Data Architecture

### 4.1 Entity-Relationship Diagram

The ERD shows the proposed schema across milestones. P2 implements `Build`.
`BuildTask` supports the P3 task workflow, and `TaskCategory` supports the
optional Gear, Stat, and Skill labels in Module 4 (FR-11).

```mermaid
erDiagram
    BUILD ||..o{ BUILD_TASK : contains
    TASK_CATEGORY |o..o{ BUILD_TASK : classifies

    BUILD {
        int id PK
        string name "required"
        string game "optional"
        string description "optional"
    }
    BUILD_TASK {
        int id PK
        int build_id FK "required"
        int category_id FK "optional"
        string title "required"
        string priority
        string status
        date due_date "optional"
    }
    TASK_CATEGORY {
        int id PK
        string name UK
    }
```

Each entity has an integer primary key. A build can contain zero or more tasks.
Every task belongs to exactly one build through the required `build_id` foreign
key. A category can classify zero or more tasks. A task can have zero or one
category through the optional `category_id` foreign key, so creating a task can
still start with a title. Category names are unique, and their records can be
shared across builds.

For FR-06, progress is calculated from the task rows assigned to the selected
build. The service counts tasks marked Complete and compares that count with
the total. Task defaults and the display for zero tasks are P3 decisions. If
FR-10 is scheduled, the optional image link belongs on `Build`.

### 4.2 Persistence Decisions

The [database module](../app/database/connection.py) defines the engine,
declarative base, and session factory. On startup the FastAPI lifespan calls
`initialize_schema()`. The imported `Build` model registers the `builds`
table with SQLAlchemy, and `create_all()` creates it if missing. Existing rows
survive startup. Changes to existing columns will need a migration plan.

FastAPI injects one session per build request through `get_db`. Its context
manager closes the session after use. The service wraps insertion in
`session.begin()`, which commits on success and rolls back on failure.
The service refreshes the saved record before the route returns it.

## 5. Runtime Behavior

### 5.1 Create a build

1. A player sends `{"name": "  Strength Build  "}` to `POST /builds`.
2. `BuildCreate` trims the name. A missing or blank name produces a validation
   error before the route calls the service.
3. The service saves the row. SQLite assigns an integer ID.
4. The route constructs `BuildRead` from the saved record. The player receives
   the ID, the name `Strength Build`, and null values for the two omitted fields.

### 5.2 List builds after restarting

The server opens the same SQLite file. A new request to `GET /builds` runs
a query ordered by `Build.id`. The route converts each result to `BuildRead`.
Comparing the IDs and fields before and after restarting verifies that the
database holds the records across processes. Two builds with the same name
can be distinguished by ID.

## 6. Interfaces and Contracts

| Operation | Expected result |
| --- | --- |
| `POST /builds` | HTTP 201 with the saved build. Invalid names return HTTP 422 with the field location. |
| `GET /builds` | HTTP 200 with an array of builds, including `[]` for a new database. |
| `GET /health` | HTTP 200 with `{"status":"ok"}` when the app responds. |

FastAPI generates the interactive documentation at `/docs` from the routes and
Pydantic schemas. The machine-readable description is at `/openapi.json`.

## 7. Cross-Cutting Concerns

### 7.1 Local access and privacy

The demo binds to `127.0.0.1`. All clients that can reach the app share one
list of builds. `BuildRead` exposes only ID, name, game, and description.
Use fictional data for demonstrations and keep the SQLite file local.

### 7.2 Reliability and error handling

After a rejected request, compare the list with its previous contents. A
successful health response confirms that the server can respond. Listing
saved IDs separately checks database access and persistence.

### 7.3 Performance and accessibility

The list operation reads all saved builds. The Module 4 performance check
uses the workload in NFR-001 to determine whether that remains fast enough.
For NFR-003, follow the create and list workflow in `/docs` by keyboard,
checking focus and access to the returned results.

### 7.4 Observability and test strategy

Record HTTP status codes, generated IDs, and the before-and-after comparison
for the demo. The [build tests](../tests/test_builds.py) point both startup
and request sessions at a temporary SQLite file. They dispose of the first
engine, start a second client with a fresh engine, and compare every field.
A separate Uvicorn restart checks the full process boundary. The starter
tests also cover the welcome and health routes, session creation, and SQLite
foreign-key enforcement.

## 8. Local Setup and Verification

From the project root, create a virtual environment with Python 3.12 or newer.
The following PowerShell commands use the environment’s interpreter directly.
Run the first command only when creating a new environment.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

On macOS or Linux, create the environment with `python3 -m venv .venv`
and use `.venv/bin/python` for the remaining commands.

### 8.1 Swagger UI walkthrough

1. Open [the local API docs](http://127.0.0.1:8000/docs). Expand
   `POST /builds`, select **Try it out**, enter `{"name":"Strength Build"}`,
   and select **Execute**. Record the ID from the 201 response.
2. Repeat with `{"name":"Dexterity Build","game":"Example RPG"}`. Execute
   `GET /builds` and find both records by ID.
3. Stop the server with **Ctrl+C** and repeat the Uvicorn command in the
   same directory. Reload the docs and execute `GET /builds` again. Compare
   both records, including their IDs, with the earlier response.
4. Submit `{"name":"   "}` to `POST /builds`. Check for 422, confirm the
   list is intact, and execute `GET /health` to verify a 200 response.

## 9. Architecture Decisions

| Decision | Rationale and tradeoff |
| --- | --- |
| ADR-001 · File-backed SQLite | One local file supports repeatable restart checks without a separate database service. The working directory determines the default path. |
| ADR-002 · Separate Pydantic and ORM models | The player supplies a name and optional details. The database assigns the ID. Separate schemas make that distinction visible at the cost of mapping the returned row. |
| ADR-003 · One implemented entity in P2 | A build can exist before any task is added. Deferring the task and category tables keeps the prototype focused on FR-01 and FR-02. |

## 10. Risks and Technical Debt

| Risk | Mitigation |
| --- | --- |
| The player sees an empty list after starting in a different directory. | Confirm the working directory and `DATABASE_URL` before concluding that data is lost. |
| Future schema changes affect existing rows. | Before changing stored fields, plan the migration and test opening a database created by the prior version. |
| The Swagger UI assets are unavailable during a demo. | Check the page ahead of time. The HTTP endpoints and automated tests can still verify the underlying operations. |

## 11. Requirements Traceability

| Requirement | Architecture response | Verification |
| --- | --- | --- |
| FR-01 | [Create route](../app/api/builds.py), [schemas](../app/schemas/build.py), [service](../app/services/builds.py), and [Build model](../app/models/build.py) | Save a valid build. Reject blank and whitespace-only names. |
| FR-02, NFR-004 | Ordered SQLite query and startup initialization | Compare saved IDs and fields after restarting. Check the list after an invalid create. |
| FR-03–FR-09 | Planned build and task services with required `build_id` | In P3, edit a build and its tasks, verify isolation between builds, and check progress after status changes. |
| FR-10, FR-11 | Optional image link and shared task category | In Module 4, verify that both omitted and supplied values work. |
| NFR-001–NFR-003 | Local access, list query, and Swagger UI | Check loopback binding and response fields in P2. Measure latency and keyboard access in Module 4. |
| NFR-005, NFR-006 | Separate application packages and isolated test sessions | Inspect the module boundaries and run pytest in a fresh environment. |

## 12. Open Questions

P3 will establish task defaults and how to display progress for an empty build.
If deletion enters scope, decide how removing a build affects its tasks before
setting a foreign-key deletion policy.
