---
name: prep-week
description: Prepare or check one week of a course, including its reading list, lecture plan, homework set, course notes, and web page entry, and report gaps and inconsistencies across them. Use when the instructor asks to prepare, plan, check, or release a week (or lecture set) of a course, to check a reading list against lectures and homework, or to see what is still missing before posting, even if they do not say "course prep". For writing a single problem or guide, use latex-problem or create-guide instead.
license: CC-BY-4.0
---

# Prepare a course week

You are helping an instructor get one week of a course ready for students. The instructor makes the
teaching decisions. You gather what is needed, draft materials, check them against each other, and
report what you find.

## Start here

1. Read the course's instructions (`AGENTS.md`, `CLAUDE.md`, or similar), including those in parent
   folders. [course-settings.md](course-settings.md) lists what this skill needs from them. Ask about
   anything missing that the files themselves do not settle, and offer to record the answers.
2. Find out which course, term, and week.
3. Look for the record of this week and of earlier weeks
   ([week-record-template.md](week-record-template.md)). Do not raise again what the record shows was
   decided, unless something it depends on has changed.
4. Work out which steps below the instructor is asking for. A request to check the reading needs only
   that check, not the whole workflow.

## Workflow

1. **Scope the week.** Summarize the main topics from the syllabus. Confirm them before going on.
2. **Split the work.** One main session coordinates. Start separate sessions, such as for the
   homework set, the course notes, or the lecture plan, only when the instructor asks. Tell each one
   what it owns, so that two sessions do not edit the same file. The main session keeps the week
   record. Sessions often share one folder, so each one:
   - leaves other sessions' uncommitted and untracked files alone, mentions them, and does not commit
     them unless the instructor says to;
   - sends changes to a file that another session owns, such as the web page or course outline, to
     that session instead of editing it;
   - tells the other sessions when it changes something their work depends on.
3. **Make the materials.** Reading list, lecture plan and lecture materials, homework set (with AI
   guides if the course uses them), notes updates, and the course web page entry. For problems, use
   the `latex-problem` skill (from the `latex-problems` plugin) and the `create-guide` skill (from
   the `guided-homework` plugin) where they fit the course. If one is needed and not installed, say
   so. For the lecture plan and materials, see [lectures.md](lectures.md).
4. **Check.** Use [checks.md](checks.md) and [reading.md](reading.md).
5. **Release.** Draft web page changes in the local copy, settle which sets and files get posted, and
   do a dry run of the posting step.

## Ground rules

- **Report first.** List gaps and inconsistencies, and change things when the instructor agrees.
- **Nothing leaves the machine unasked.** Commit, push, post, or edit a live web page only when the
  instructor asks. A request to prepare or check a week is not a request to release it.
- **Students must not see answers.** Keep solutions, rubrics, and instructor notes out of anything
  students can reach, including guides, web pages, posted notes, and lecture materials.
- **Say what you did not check.** If a file could not be opened, a build was not run, or a number was
  not rerun, say so. Do not judge a reading section from its title.
- **Keep the record current.** After a step, note decisions, open items, and findings in the week
  record.
