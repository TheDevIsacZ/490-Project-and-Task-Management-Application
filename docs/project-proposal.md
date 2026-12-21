# BuildCraft Project Proposal

The name of my application is BuildCraft, which is a project and task management application for role-playing game (RPG) players who want to plan character builds and be able to track their progress toward those builds. Each character build is a project, and each step toward completing it is a task. These tasks can include obtaining a weapon, reaching a certain statistic like strength for damage, or unlocking certain skills required for that build. A player can also keep separate builds for different characters, playstyles, or even games.

Planning builds usually involves switching between guides, notes, and the game itself. As players make progress in their game or decide to change their plans by switching to a different class, it can be hard to remember which goals are complete and which ones still need attention. BuildCraft gives players one place to keep that information and decide what to work on the next time they play.

## Target users

The application is designed for gamers who enjoy playing RPGs and following build guides or designing their own builds. Many RPG players turn these guides into checklists so they can work through them at their own pace. A player who experiments with different builds at once can track each one separately and see which goals still need to be completed.

## Core workflow

A player starts with a name for the build and then perhaps adds an image, a game, and a description of the build, but usually the name of the build kind of explains what it's going to be. They then add tasks, assign priorities, and set personal due dates where useful. For example, a player preparing a strength build might need a melee weapon like a sword. They might also need to find certain artifacts at specific points to boost their damage and put their skill points toward specific stats like strength and health, since they'll be getting close to enemies or bosses, depending on the game.

## Scope

The five-week version will support creating, viewing, and updating builds and their tasks, tracking priorities and due dates, and displaying progress. Players will enter their build information and update their progress manually. The application will use Python, FastAPI, SQLAlchemy, and SQLite. The workflow can be demonstrated through FastAPI's interactive API documentation.

Part 4 — Theme-Specific Enhancements
Build task categories. Players can label each task as Gear, Stat, or Skill. This helps them see what their build still needs, whether that’s obtaining a sword, reaching 30 Strength, or unlocking a skill.

Ready to Play status. Players can mark tasks as required or optional, and BuildCraft shows Ready to Play once the build has at least one required task and all required tasks are complete. This helps players know when they can start using a build, even if they still have optional upgrades to finish.
