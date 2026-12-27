# BuildCraft Software Requirements Specification

**COMP 490 · P2 prototype · 2026-12-27**

## 1. Purpose and Scope

### 1.1 Product Goal

BuildCraft helps RPG players turn character build ideas into checklists they
can return to between play sessions. A player can keep a strength build and a
dexterity build for the same game and track each character’s goals separately.

### 1.2 In Scope

| Milestone | Player workflow |
| --- | --- |
| P2 | Save a named build and find it again after restarting the app (FR-01, FR-02). |
| P3 | Open and edit a build, manage its tasks, and see progress (FR-03–FR-09). |
| Module 4 candidates | Add an image link to a build and label tasks as Gear, Stat, or Skill (FR-10, FR-11). |

### 1.3 Out of Scope

The five-week project assumes manual entry. Account management, cloud sync,
game imports, and automatic progress detection fall outside this release.
Deletion and the proposed Ready to Play indicator remain open scope decisions.

## 2. Stakeholders and Users

| Role | Need |
| --- | --- |
| RPG player | Save multiple plans and find the right one when returning to a game. |
| Developer | Reproduce the player workflow with isolated tests and explain how the app stores a build. |
| Course reviewer | Verify the acceptance criteria using FastAPI’s interactive docs and the test suite. |

## 3. Product Overview

### 3.1 User Environment

One player runs the app locally and opens `http://127.0.0.1:8000/docs` in a
browser. For P2, the saved builds list contains all records in that local
database. Each record has its own ID, even when two builds have the same name.

### 3.2 Assumptions and Dependencies

- The player can write to the local data directory and uses the same database
  file across restarts. The default path from the project root is `data/app.db`.
- FastAPI provides the interactive API documentation. The browser needs access
  to the Swagger UI assets referenced by the page.

### 3.3 Constraints

The project uses Python 3.12 or newer, FastAPI, Pydantic 2, SQLAlchemy 2, and
file-backed SQLite. The [backlog](backlog.md) assigns the work to milestones.

## 4. Functional Requirements

**Must** identifies the core workflow for the assigned milestone. **Could**
identifies an optional enhancement.

| ID | Requirement | Priority | Acceptance criteria |
| --- | --- | --- | --- |
| FR-01 | A player can create a character build with a required name and an optional game and description. | Must | Saving `Strength Build` with the optional fields blank or omitted returns the build and a generated ID. Surrounding whitespace is trimmed from the name. A missing, empty, or whitespace-only name produces a validation error and saves nothing. |
| FR-02 | A player can list saved character builds in ascending ID order. | Must | A fresh database returns an empty list. After saving `Strength Build` and `Dexterity Build`, listing shows both IDs, names, games, and descriptions. Restarting with the same database returns the same records. |
| FR-03 | A player can add a task with a title to a selected build. | Must | Adding `Obtain a sword` to `Strength Build` makes the task appear only in that build’s task list. |
| FR-04 | A player can set or change a task’s priority (Low, Medium, or High) and its optional personal due date. | Must | After setting a task to High with a due date, reopening the task shows both saved values. Changing the priority to Medium and setting a different date displays the new values. A task can also be saved with the due date blank. |
| FR-05 | A player can change a task’s status to To Do, In Progress, or Complete. | Must | After saving each allowed status in turn and reopening the task, the task shows the most recently saved status. |
| FR-06 | A player can view progress for a selected build as the number of its tasks marked Complete out of its total number of tasks. | Must | A build with one completed task and two open tasks shows `1 of 3` complete. Marking a second task Complete changes the summary to `2 of 3`. |
| FR-07 | A player can edit the name, game, or description of a saved build. | Must | After changing the name, game, and description of a saved build, reopening that build shows all three updated values. |
| FR-08 | A player can edit the title of a saved task. | Must | Renaming `Obtain a sword` to `Upgrade a sword` updates the title on the same task in the build’s task list. |
| FR-09 | A player can open a saved build and view its details and the tasks assigned to that build. | Must | Given two builds with different tasks, opening one shows its saved details and only its assigned tasks. |
| FR-10 | A player can save an optional image link for a build and see that link when viewing the build’s details. | Could | After saving an image link, opening the build shows the saved link. A build can also be saved with the link blank. |
| FR-11 | A player can label a task as Gear, Stat, or Skill. | Could | Label `Obtain a sword` as Gear, `Reach 30 Strength` as Stat, and `Unlock Power Strike` as Skill. Reopening the build shows each saved label. A task can also be saved without a category. An unsupported label is rejected. |

## 5. Non-Functional Requirements

| ID | Category | Requirement and measure |
| --- | --- | --- |
| NFR-001 | Performance | Module 4 target for one local user with 100 builds and 10 tasks per build. At least 95 of 100 consecutive requests for each of the list and detail operations should complete within 500 ms after startup. Record the test machine and results. |
| NFR-002 | Local data | The demo listens on the loopback interface. With the default configuration, saved builds reside in `data/app.db`. Each build response exposes only ID, name, game, and description in P2. |
| NFR-003 | Accessibility | In Module 4, a keyboard user must be able to open the create and list operations in `/docs`, enter a name, submit it, and reach the result. Every interactive control in that sequence must show visible focus. |
| NFR-004 | Reliability | After a rejected create, the list must match its prior contents and `/health` must return HTTP 200. After an app restart using the same database, all committed IDs and fields must match their prior values. |
| NFR-005 | Maintainability | A code review must locate HTTP handling in `app/api`, validation in `app/schemas`, build operations in `app/services`, and table and session definitions in `app/models` and `app/database`. Each build operation must have a passing API test. |
| NFR-006 | Reproducibility | From a clean Python 3.12 environment, installing `requirements.txt` and running `python -m pytest` from the project root must pass without preloading any builds. The build tests must use temporary databases. |

## 6. Data Requirements

| Entity | Fields and rules | Milestone |
| --- | --- | --- |
| Build | Generated integer ID, name, optional game and description. Names may repeat. Missing or null optional fields are returned as `null`. An empty string stays empty. | P2 |
| BuildTask | A title and exactly one parent build ID. Priority is Low, Medium, or High. Status is To Do, In Progress, or Complete. A due date is optional. | P3 |
| TaskCategory | A unique label shared by tasks across builds. A task may refer to one category or have none. | Module 4 candidate |

The local database retains builds across sessions. Anyone with access to this
instance can list its builds. The demo uses fictional character data.

## 7. External Interfaces

The player uses **Try it out** and **Execute** in Swagger UI at `/docs`.
`POST /builds` accepts a JSON object and returns the saved build with its ID.
`GET /builds` returns a JSON array. `GET /health` reports whether the app
responds. The [architecture](architecture.md#6-interfaces-and-contracts)
summarizes the expected responses.

## 8. Key Use Cases

### UC-001 — Resume a build after restarting the app

A player opens the running app with a writable local database (FR-01, FR-02,
NFR-004).

1. Create `Strength Build` and note the ID. Save a second build with a game
   and description.
2. List both builds and record their IDs and fields.
3. Restart the app against the same database. List the builds again and
   compare each record by ID.
4. Try saving a whitespace-only name. Verify that the response identifies
   the invalid name, both earlier records are intact, and `/health` succeeds.

### UC-002 — Track a strength build in P3

A player opens a saved build and adds `Obtain a sword` (FR-03, FR-05, FR-06,
FR-09). Marking that task Complete changes progress from `0 of 1` to
`1 of 1`. Changing it back to In Progress restores `0 of 1`. A second
build’s tasks and counts stay independent.

## 9. Requirements Traceability

| Requirement | Component | Verification |
| --- | --- | --- |
| FR-01, FR-02, NFR-004 | Build routes, schemas, service, SQLite | [Build tests](../tests/test_builds.py) and UC-001 with a full server restart. |
| FR-03–FR-09 | Build and task operations planned for P3 | UC-002, edit and reopen checks, and two-build isolation tests. |
| FR-10, FR-11 | Optional image link and task category | Module 4 checks for saved and omitted values and invalid category labels. |
| NFR-001, NFR-003 | Local API and interactive docs | Timed requests and keyboard walkthrough in Module 4. |
| NFR-002, NFR-005, NFR-006 | Local server, application packages, and tests | Review the bind address and returned fields, inspect layer responsibilities, and run the suite in a fresh environment. |

## 10. Open Questions and Risks

| Topic | Next decision or check |
| --- | --- |
| Task defaults and empty builds | Decide starting priority and status and how to show progress for zero tasks in P3. |
| Changing plans | Decide whether to support removing tasks or builds and how removal affects progress. |
| Ready to Play | Evaluate separately from FR-06. The proposal requires at least one required task and completion of every required task. |
| Database location | Starting from a different directory can select a different file. Use the same project root and database setting for the restart test. |

## 11. Glossary

- **Build** — A plan for a character in a role-playing game (RPG).
- **Task** — One step toward that plan, such as obtaining a sword.
- **Progress** — The number of completed tasks out of all tasks for one build.

## AI-Assisted Requirements Review

Codex reviewed the original FR-01–FR-10 draft. The findings below describe
that draft. The review decisions explain how the P2 design evolved.

[Project proposal](project-proposal.md) ·
[Development backlog](backlog.md) · [Architecture](architecture.md)

### Ambiguities

- **Build creation and editing (FR-01, FR-07).** Define whether a whitespace-only
  name counts as blank, whether duplicate names are allowed, and any field length
  limits. Specify how omitted, `null`, and empty values for game and description
  are handled. For updates, define how a player clears an optional field and
  confirm that renaming a build preserves its identity and task associations.
- **Build listing (FR-02, FR-09).** Specify what the list shows before any builds
  exist and which fields identify a build well enough to open it later. If duplicate
  names are allowed, the acceptance test should open each build by its own ID.
- **Task creation and updates (FR-03–FR-05, FR-08).** Define title validation and
  the starting priority and status when a player supplies only a title. Decide
  whether a due date is a calendar date, whether past dates are valid, and how to
  clear a saved date. Specify the result for invalid priorities or statuses.
- **Progress and image links (FR-06, FR-10).** Define how a build with zero tasks
  displays progress and verify that reopening a completed task reduces the count.
  If image links ship, decide which URL schemes are accepted, whether the player
  can edit or clear a link, and whether details show a link or an image preview.

### Missing Assumptions

- **Deployment and ownership (§§2–3, FR-02).** The proposal describes manual data
  entry and an interactive API demo. Confirm whether the release is local and
  single-user. That decision determines whether "their saved character builds"
  means all builds in the local database or builds scoped to an authenticated
  account. Record supported environments and any reliance on network access or
  game integrations. In NFR-002, state who can access the app and where build and
  task data are stored.
- **Release boundaries (§§1, 6).** Record whether players can remove tasks or
  builds. If build deletion is included, specify what happens to its tasks.
  Also identify the supported user interface for the release and who will use
  it for acceptance testing.

### Inconsistencies

- **Theme enhancements (proposal, backlog, §4).** The proposal described Gear,
  Stat, and Skill categories and Ready to Play. The original backlog marked both
  `Could` pending an SRS definition. Decide their release status. If Ready to Play
  is included, verify that a build with zero required tasks is unready, that an open
  optional task leaves a build ready once all required tasks are complete, and that
  reopening a required task clears readiness. FR-06 still counts all tasks.
- **Non-functional requirements (backlog, §§5, 7).** The backlog calls for restart
  persistence, CI, response-time measurements, and keyboard and focus checks.
  The original SRS had only template examples. Define restart persistence
  and CI pass criteria for P2. For performance, state the workload, environment,
  and target. For accessibility, identify whether the checks apply to `/docs`,
  a separate player interface, or both.
- **Traceability (§§8–9).** The template used a different numbering scheme from
  the backlog. Use the established IDs in use cases and traceability.
  Start by mapping FR-01, FR-02, and the restart check to their planned tests.

### Implementation Concerns

- **P2 API and persistence.** The backlog calls for `POST /builds` and `GET /builds`.
  The starter supplies `/` and `/health` plus the database session setup. Define
  the success and validation responses, including what a new build returns. Test
  creation and listing from a fresh SQLite database. Verify that two created builds
  retain their IDs and saved fields after restarting against that same database,
  that a rejected create leaves no row, and that `/health` still responds.
- **P2 ERD and task ownership.** The backlog asks for at least three related
  entities. The original SRS identified only Build and Task.
  Choose it based on an agreed requirement or confirm whether a reference entity
  such as Task Status qualifies. For P3, enforce that each task belongs to one
  existing build. Test requests for an unknown build and attempts to read or update
  a task under a different build.

### Review Decisions

- **Build creation and listing — Accepted for P2.** FR-01 and FR-02 now specify
  how to handle blank names, repeated names, and an empty list. A generated ID
  makes it possible to check the same build after restarting.
- **Third entity — Modified for P2.** The design uses TaskCategory because one
  Gear, Stat, or Skill label can apply to many tasks. FR-11 schedules the
  optional feature for Module 4. Only Build needs a table in P2.
- **Ambiguities — Rejected for P2.** Codex flagged unclear task defaults and
  how progress should display for a build with zero tasks. I decided to leave
  those details open for now because P2 only implements creating and listing
  builds. I’ll revisit them in P3 when task tracking and progress reporting are
  implemented.
- **Implementation concerns — Rejected for P2.** Codex suggested defining the
  API responses in more detail. I decided the current scope only needs enough
  detail to verify build creation, listing, and input validation. I’ll revisit
  the API contract when more endpoints are added. I’ll still verify that builds
  persist after a restart and document the required three-entity ERD.
