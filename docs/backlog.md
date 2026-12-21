# BuildCraft Development Backlog

| Priority | Development task | Related FRs | Target milestone |
|---|---|---|---|
| High | Review the preliminary requirements, refine the acceptance criteria, and confirm which optional features fit the five-week schedule. | FR-01–FR-12 | P2 |
| High | Design the database so one character build can have multiple tasks and each task belongs to one build. | FR-01, FR-03, FR-09 | P2 |
| High | Implement and verify database-backed build creation and listing. Confirm that a saved build appears in the list and that a blank name produces a validation error. | FR-01, FR-02 | P2 |
| High | Implement viewing and editing saved builds. Verify that each build displays its saved details and its own tasks. | FR-07, FR-09 | P3 |
| High | Implement task creation and editing. Verify that players can save a task title, set its priority and optional due date, and update its status. | FR-03–FR-05, FR-08 | P3 |
| High | Implement the build progress summary. Verify that completing a task updates the completed count while the total stays the same. | FR-05, FR-06 | P3 |
| Medium | Add Gear, Stat, and Skill task categories and the **Ready to Play** indicator. Verify that categories are saved and that the indicator appears only when at least one task is required and all required tasks are complete. | FR-11, FR-12 | Module 4 |
| Low | Add optional image links to builds. Verify that a saved link appears in the build details and that a build can be saved without one. | FR-10 | Module 4 |
| High | Run automated regression tests and verify that they pass in CI. Cover build creation, task assignment, status changes, and progress updates. | FR-01–FR-09, plus any optional FRs implemented | Module 4 |
| Medium | Prepare the release documentation and demo. Use FastAPI’s interactive docs to create a strength build, add a sword task, mark it complete, and show the updated progress. | FR-01, FR-03, FR-05, FR-06, FR-09 | Module 5 |

`FR-11` and `FR-12` are proposed IDs for the two Part 4 enhancements.
