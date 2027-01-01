# course-tools

Instructions, templates, and tools shared across courses.  This repository
is public: never add solutions, grades, student information, private server
names, or anything specific to one offering of a course.

## Layout

- `.claude-plugin/marketplace.json` – the `murrayrm-course-tools`
  marketplace.
- `plugins/<plugin>/` – one plugin each: `.claude-plugin/plugin.json` and
  `skills/<skill>/SKILL.md` with its supporting files.
- `templates/guided-homework` – link to the `create-guide` skill folder.
- `scripts/sync-exercises.sh` – copies `exercises.sty` from `~/lib/tex`.
  Edit the main copy there, not the one here.  The git hooks check it
  (`git config core.hooksPath .githooks`).

## Working here

- Read `plugins/guided-homework/skills/create-guide/README.md` and
  `authoring.md` before changing the guided-homework skill.
- Skills hold no facts about a particular course; they read them from the
  course's `AGENTS.md`.
- Do not commit or push unless asked.
