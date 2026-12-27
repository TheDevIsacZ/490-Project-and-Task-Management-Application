# AI Development Journal

Use this journal to make AI-assisted development visible and reproducible.

For each substantial AI-assisted change, record:

- the goal and relevant context provided to the tool
- the suggestions or code produced
- what you accepted, changed, or rejected
- tests and other verification performed
- limitations, risks, or follow-up work

## 2026-11-18: Documentation templates

- **Goal and context:** Expand the starter's brief documentation prompts into
  simple SRS and architecture templates so students can focus on requirements
  quality and architectural reasoning during the holiday-week milestone.
- **AI assistance:** Codex proposed and drafted structured Markdown sections,
  requirement and decision tables, traceability prompts, and editable Mermaid
  diagrams. It also linked the templates from the README.
- **Review decisions:** The existing `docs/requirements.md` and
  `docs/architecture.md` locations were retained as the single, obvious places
  for evolving project documentation. The templates use optional prompts and
  stable identifiers without prescribing a student project's features or
  schema. No new documentation tooling or dependency was added.
- **Verification:** Markdown structure, internal links, placeholder consistency,
  whitespace, and Python source compilation were checked. The existing test
  suite was also attempted, but `pytest` was not installed in the available
  environment.
- **Limitations and follow-up:** Each team must replace the example content,
  remove sections that do not apply, keep requirements measurable, and update
  architecture decisions and traceability as implementation evolves.

## 2026-11-19: SQLAlchemy database foundation

- **Goal and context:** Introduce the SQLAlchemy 2.x ORM in Module 2 without
  implementing project-specific tables or taking design decisions away from
  students.
- **AI assistance:** Codex replaced the direct SQLite connection helper with an
  engine, session factory, declarative base, request-scoped session dependency,
  and SQLite foreign-key event. It also added a Pydantic schemas package,
  database configuration tests, and supporting course documentation.
- **Review decisions:** The foreign-key listener is scoped to the application
  engine, and the session dependency has an explicit generator type. Alembic,
  database drivers, sample entities, and CRUD operations were intentionally not
  added.
- **Verification:** All three tests passed, including checks that SQLite
  foreign-key enforcement is active and the database dependency yields a
  SQLAlchemy session. Python source compilation and `git diff --check` also
  passed. The test run reported one third-party Starlette deprecation warning
  on the local Python 3.14 environment.
- **Limitations and follow-up:** Students must create and explain their own ORM
  entities, relationships, constraints, validation schemas, and persistence
  behavior. The starter does not yet provide schema migrations.

## 2026-12-20 — BuildCraft theme and scope review

- **Goal and context** — I asked Codex to review BuildCraft, my RPG character
  build planner, for a five-week individual Python/FastAPI project. My prompt
  asked for unclear scope, missing core requirements, delivery risks, and
  suggested improvements. I asked Codex to leave the files untouched during the
  review.
- **AI assistance** — Codex recommended a local, single-user release with manual
  data entry and an interactive API demo. It identified task removal as a gap
  because players may change their build plans. It also recommended adding
  formal requirements for Gear, Stat, and Skill categories and for the Ready
  to Play indicator, with acceptance criteria for empty builds, optional tasks,
  and reopening a completed required task. Other gaps included persistence across
  restarts, task defaults, and validation for invalid input and unknown builds.
- **Review decisions** — This entry records the feedback for consideration.
  Feature scope and acceptance criteria are still open.
- **Verification** — Codex compared the proposal, requirements, and backlog with
  the starter code and existing tests. Verification was a read-only document and
  source review.
- **Limitations and follow-up** — Confirm that the course rubric accepts an
  interactive API demo. The suggested schedule starts with saving and loading one
  build and task in week one, with an automated test in CI. It leaves week five
  for fixes, setup instructions, and demo rehearsal. Drop the optional image
  link first if the schedule slips.

## 2026-12-27 — Journal Entry 2 · BuildCraft P2

### Goal and Codex interactions

I asked Codex to review the requirements for unclear behavior, missing
assumptions, inconsistencies, and implementation concerns. I then asked for
a repository-wide implementation plan before authorizing the prototype.
The goal was to save a character build and find it after restarting the app.

Codex documented the request flow and three-entity design, then added the
Build model, Pydantic schemas, service, FastAPI routes, and tests. The
prototype reuses the starter’s SQLAlchemy session setup. A follow-up review
identified missing nonfunctional requirements and a missing requirement for
task categories. The revised [SRS](requirements.md) and [backlog](backlog.md)
now include both.

### Decisions

- I kept P2 focused on FR-01 and FR-02. I deferred task defaults and the
  zero-task progress display to P3, when those decisions affect the player.
- I kept the P2 API description short. The saved ID and fields, validation
  error, and list response are enough to check the current workflow.
- The [ERD](architecture.md#41-entity-relationship-diagram) includes Build,
  BuildTask, and TaskCategory. A shared category lets tasks in different
  builds use the same Gear, Stat, or Skill label. FR-11 is optional for
  Module 4. The P2 database implements Build alone.

### Verification evidence

The four starter tests passed before implementation. Codex ran the expanded
suite and exercised the API over local HTTP with an isolated SQLite file.

| Check | Observed result |
| --- | --- |
| Create and list | The initial list was empty. Three creates returned HTTP 201. The list showed Strength Build (ID 1), Dexterity Build (ID 2), and a second Strength Build (ID 3). |
| Restart | The first Uvicorn process stopped. A second process opened the same file. All three IDs and every saved field matched the earlier list. |
| Invalid requests | Missing, null, empty, whitespace-only, and numeric names each returned HTTP 422. The list still contained the same three records and `/health` returned HTTP 200. |
| Automated tests | All 7 tests passed on Windows with Python 3.14.3 and in a fresh Python 3.12.12 environment using `requirements.txt`. Both runs reported one Starlette warning about the test client’s use of HTTPX. |
| Interactive docs | The `/docs` page and `/openapi.json` responded successfully. The schema showed both build operations. Browser access was unavailable for the [Swagger UI walkthrough](architecture.md#81-swagger-ui-walkthrough). |

### Module 2 reflection

Saving two builds with the same name made the purpose of the generated ID
clear. A list showing “Strength Build” after a restart could refer to either
record. Comparing the IDs and every saved field after a second server process
opened the file gave a stronger test of persistence.

The same idea applies to P3. Two characters might both have a task called
“Obtain a sword.” A useful test will complete one task and check that only
its own build’s progress changes. That test follows directly from the
`build_id` relationship in the design.
