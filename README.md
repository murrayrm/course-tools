# course-tools

This repository contains instructions, templates and tools shared
across Richard Murray's courses at Caltech.  Individual courses are
maintained separately and are not part of this repository.

## Contents

| Path | What it is |
|---|---|
| [`plugins/guided-homework/`](plugins/guided-homework/) | Claude Code plugin for writing homework problems that students work through with an AI tutor |
| [`plugins/latex-problems/`](plugins/latex-problems/) | Claude Code plugin for writing LaTeX problem files with solutions and instructor notes |
| [`plugins/course-prep/`](plugins/course-prep/) | Claude Code plugin for preparing and checking one week of a course |
| [`AGENTS.md`](AGENTS.md) | Instructions for AI coding assistants working in the course folders |

## Guided homework

A student loads one Markdown file per problem into an AI chat or
coding tool. The assistant leads them through the problem, asks them
to work out and explain the details, and limits the help it
gives. Theory problems are checked with Lean; numerical problems are
implemented in Python or MATLAB.

Start with the [framework README](plugins/guided-homework/skills/create-guide/README.md), then
[authoring.md](plugins/guided-homework/skills/create-guide/authoring.md) to turn a problem into a guide.

### Install the skill

Instructors can install it in Claude Code:

```bash
claude plugin marketplace add murrayrm/course-tools
```

```bash
claude plugin install guided-homework@murrayrm-course-tools
```

Then type `/guided-homework:create-guide`. Students do not need the skill, only the guide files.

The framework is under development. A guide is a set of instructions
to a model, not an enforcement mechanism.

## LaTeX problems

The `latex-problem` skill writes one problem per file, with its solution and instructor notes, and
adds it to a homework set. It uses the `exercises` LaTeX package and includes a copy of
`exercises.sty`. Install it from the same marketplace:

```bash
claude plugin install latex-problems@murrayrm-course-tools
```

Then type `/latex-problems:latex-problem`. It is independent of `guided-homework`.

The copy of `exercises.sty` is not edited here. Its main copy is kept in another repository, in
`~/lib/tex`, and `scripts/sync-exercises.sh` copies the committed version in. Two hooks keep the
copies in step:

- a commit is stopped unless the main copy is committed and the staged copy matches it;
- a push is stopped unless the main copy has also been pushed and matches what is being pushed.

Both pass where `~/lib/tex` does not exist. To copy more files the same way, add them to `FILES` in
the script. Turn the hooks on once in each clone:

```bash
git config core.hooksPath .githooks
```

## Weekly course prep

The `prep-week` skill helps prepare one week of a course: scope, reading, lectures, homework, notes,
and web page. It checks them against each other, reports gaps before changing anything, and releases
nothing unless asked. Facts about a course come from its `AGENTS.md`; see
[course-settings.md](plugins/course-prep/skills/prep-week/course-settings.md). Installing it also
installs the two plugins above, which it uses for homework problems:

```bash
claude plugin install course-prep@murrayrm-course-tools
```

Then type `/course-prep:prep-week`.

## Tracked files

The `.gitignore` excludes everything by default. To add a top-level
file or folder, add a line such as `!/name/`.

## License

Copyright 2026 Richard Murray. Licensed under [Creative Commons
Attribution 4.0
International](https://creativecommons.org/licenses/by/4.0/) (CC BY
4.0); see [LICENSE](LICENSE).

The exception is `exercises.sty`, which is distributed under the [LaTeX
Project Public License](https://www.latex-project.org/lppl.txt), version 1.3c
or later, as stated in the file.
