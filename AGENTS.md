# Caltech course materials

Before doing anything else in a session, read `AGENTS-personal.md` in the
same folder as this file, if it exists.  Otherwise read `AGENTS-local.md`
there, if that exists.  These hold the instructor's or TA's own rules, and
git ignores them.  If neither exists, carry on without comment.

## All courses

- Students must never see solutions, rubrics, or instructor notes.  This
  covers guides, web pages, posted notes, and lecture materials.
- Solutions stay in private repositories.  Never push them anywhere
  public.
- After editing a guide or its problem source, compare the two and report
  any mismatch (the `create-guide` skill lists what must agree).  Never
  copy solutions or answers into a guide.
- Do not commit, push, post, or edit a live web page unless asked.

## Guided homework
Reusable framework for AI-tutored homework problems, packaged as the `create-guide` skill in
`plugins/guided-homework/skills/create-guide/` (`templates/guided-homework` links there).
- Read `README.md` (goals, AI-use rules) and `authoring.md` (procedure) before creating or editing a guide.
- Guides go in `<course>/<term>/homework/hwN/<name>.md`, where `<name>` describes the content (e.g. `unobservable-subspace`), built from `guide-template.md`.
- Students read these files: never put solutions, reference proofs or TA notes in them.
