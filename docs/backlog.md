# BuildCraft Development Backlog

| Priority | Development task | Related requirements | Target milestone |
|---|---|---|---|
| Must | Review the SRS and acceptance criteria. Record the AI-assisted review and decisions, including the proposed task categories. | FR-01–FR-11 | P2 |
| Must | Document the request flow and the Build, BuildTask, and TaskCategory ERD. Show each task’s required build and optional category. | FR-01, FR-02, FR-03, FR-09, FR-11, NFR-005 | P2 |
| Must | Implement `POST /builds` with a generated ID and optional game and description. Trim names and reject empty or whitespace-only names. | FR-01 | P2 |
| Must | Implement `GET /builds`. Check the empty list and verify that two saved builds appear in ID order. | FR-02 | P2 |
| Must | Verify the local demo in `/docs`. Compare IDs and fields before and after a restart. Check that an invalid name leaves the list intact and `/health` responds. | FR-01, FR-02, NFR-002, NFR-004 | P2 |
| Must | Cover creation, validation, listing, and persistence with isolated SQLite tests. Run pytest from a fresh environment and verify the CI result. | FR-01, FR-02, NFR-005, NFR-006 | P2 |
| Must | Add tasks to saved builds and allow players to edit task titles. Verify that each task appears only under its assigned build. | FR-03, FR-08 | P3 |
| Must | Allow players to change task priority, optional due date, and status. Verify that the latest values are saved. | FR-04, FR-05 | P3 |
| Must | Add build detail and edit operations. Verify that details show the saved fields and only the tasks assigned to the selected build. | FR-07, FR-09 | P3 |
| Must | Show the number of completed tasks out of the total for each build. Verify that changing a task’s status updates the completed count. | FR-05, FR-06 | P3 |
| Must | Extend Pytest and CI coverage to the new build and task endpoints. Verify that saved tasks and their build associations survive an app restart. | FR-03–FR-09, NFR-004, NFR-005 | P3 |
| Must | Measure listing and detail response times against the SRS workload. Complete the create and list workflow in `/docs` by keyboard and check visible focus. | NFR-001, NFR-003 | Module 4 |
| Could | Add optional image links to builds. Verify that a saved link appears in the build details and that a build can be saved without one. | FR-10 | Module 4 |
| Could | Let players label tasks as Gear, Stat, or Skill. Verify that labels persist, uncategorized tasks work, and unsupported labels are rejected. | FR-11 | Module 4 |
| Could | Evaluate Ready to Play separately from the all-task progress count. The proposed rule requires at least one required task and completion of all required tasks. | FR-06, open question in SRS §10 | Module 4 |
| Must | Run the regression suite and confirm that GitHub Actions passes before the release demo. | FR-01–FR-09, NFR-005 | Module 4 |
| Must | Prepare release documentation and use FastAPI’s interactive docs to create a strength build, add a sword task, mark it complete, and show the updated progress. | FR-01, FR-03, FR-05, FR-06, FR-09 | Module 5 |

The P2 prototype implements the Build entity for FR-01 and FR-02. Task and progress operations are scheduled for P3.
