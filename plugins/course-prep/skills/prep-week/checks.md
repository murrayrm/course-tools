# Checks across the week's materials

Skip a check if the course has nothing for it to apply to, and say that you skipped it. Report
findings as a list, most serious first, saying which files disagree and where.

## Consistency

- Syllabus, course web page, lecture plan, homework, and notes agree on topics, dates, due dates, and
  points. Check the weekday of each date against a calendar.
- The lecture plan is still current after the latest homework changes: the number of problems, what
  they need, and what the lectures must not derive.
- Each homework problem's needs are covered by lecture or reading, or stated in the problem.
- Lecture plans, class notes, and demos do not work out what the homework asks students to do.
- The collaboration and AI-use policy matches the wording in the homework and guides.
- Notation is consistent across notes, lectures, and homework.
- Supporting planning documents that are now stale.

## Homework

- Each guide matches its problem source: the problem statement (hypotheses, definitions, what is to
  be shown), the files students submit, the check questions (and that the source's answers still
  answer them), and any formal theorem statement (identical to the one in its source file). Wording
  and markup may differ.
- Guides contain no solutions, reference proofs, expected results, or TA notes.
- Points add up.
- Every graded problem in the set has a grading rubric in its instructor material (by default in the
  problem's note, as the `latex-problem` skill describes). Report each one that is missing. Each
  rubric gives points per part and per submitted item, adding up to the problem's points **in the
  set**. For a guided problem, it says that hints used (including a revealed step), wrong turns, and
  predictions revised with the revision recorded in the log do not lower the score, and that check
  questions are not graded.
- The set builds with no errors in every version the course produces (for example problem, solution,
  and instructor). Check the text of the PDFs for the intended headings and wording.
- Formal proofs compile and reference code reproduces the quoted numbers. Say if not rerun.

## Release

- Everything the web page links will exist once posted: sets, guides, notes, and lecture materials.
- The dry run of posting (for example `make -n post`) uploads what is intended and no solutions.
  Read the list of files. If there is no dry-run mode, read the posting script instead of running it.
- Check which posted files students can actually reach, not only what gets uploaded: what the web
  page or a public folder exposes, including files left from earlier posts, which a dry run does not
  list. Solutions and instructor material must not be among them. Say if you could not check.
- Posted notes are the current version, and draft material is visible only to authors.
- The live web page differs from the local copy only as intended. For a wiki, read the raw page
  source.
- List what is still missing: lecture materials not yet made, and rooms, office hours, or teaching
  assistants not yet decided.
