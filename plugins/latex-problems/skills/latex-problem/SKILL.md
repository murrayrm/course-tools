---
name: latex-problem
description: Write or revise a homework, exam or textbook problem as a LaTeX file with its solution and instructor notes, in the style used with the exercises package (problem, solution and exernote environments), and add it to a homework set. Use whenever the user wants a new problem written up, a solution or grading notes added to one, a problem adapted from a book or another course, or a problem put into a set, even if they do not mention LaTeX.
license: CC-BY-4.0
---

# Write a LaTeX problem file

One file holds one problem, its solution and the instructor's notes. A set file includes it, and
package options decide which parts are printed, so the same source gives the student copy, the
solutions and the instructor copy.

## Before writing
1. Read the project's instructions (`AGENTS.md`, `CLAUDE.md` or similar) for where problem files and
   sets live, which macros the course uses, and what a problem is paired with.
2. Read two or three recent problem files in the destination folder and one set file that includes
   them. Where their habits differ from this skill, follow them.
3. Ask about anything that is not settled: what the problem should teach, the source to adapt, the
   textbook or notes whose notation to follow, and points.

The files use the `exercises` LaTeX package. Check that `kpsewhich exercises.sty` or the course folder
finds it, and use that one. If neither does, offer to copy [exercises.sty](exercises.sty) from this
skill's folder to the homework folder, rather than substituting other environments. The document
must also load `graphicx` and, for points in the margin, `marginnote`, which a course's macro file
usually does.

## The file
Start from [problem-template.tex](problem-template.tex). Name the file for its content, in lower case
with hyphens (`discrete-time-system.tex`), with no homework or problem number, so it can move between
sets.

- **Header comment:** file name and a one-line description; author and date; then anything a later
  reader needs, such as the source of an adapted problem or a related file.
- **Order:** `problem`, `solution`, `exernote`, unless the folder's files do otherwise.
- **`\begin{...}` and `\end{...}`** of these environments go on their own lines. Hidden versions are
  removed line by line, so anything else on the line can break the build or be lost.
- **Parts:** an `enumerate` inside the problem, answered in the same order in the solution. Use one
  part only when there is only one question.
- **Hints** go at the end of the problem or part, in parentheses.
- **Points** are normally set where the set file includes the problem. Put points on parts only if
  the course does.
- **Equations:** `displaymath`, indented, punctuated as part of the sentence, with no blank line
  before or after unless a new paragraph is meant. Number an equation only if something refers to it,
  with a label `eq:<folder>:<name>-<what>`.
- **Notation:** follow the textbook or notes, using the course's macros. Do not use one symbol for
  two things. Refer to book equations and examples by their labels, not typed numbers.
- Wrap source lines at about 72 columns.

## Writing the problem
- Make it self-contained: define the symbols, give the dimensions and hypotheses, and say what is to
  be shown or computed and what to hand in.
- When it uses a judgment word ("small enough", "performs well"), ask the student to state the
  criterion.
- Keep parameter values consistent across parts, or say why they differ.
- Check formulas taken from a textbook before asking students to show them.
- Do not change the wording of a problem that has been published or already handed out without
  asking. If it has an error, say so and record it in the notes.

## Solution and notes
- Answer every part, with the steps a grader needs. For an existing solution by someone else, keep
  their attribution and add to it.
- Check the solution independently. Compute numbers with code instead of by hand, and keep the script
  next to the problem as `<name>.py` or `<name>.m`. Try small cases for a claim that is to be proved.
  Say what you could not check.

## Instructor note
`exernote` holds what only instructors should see.

1. Open with a short paragraph on what the problem is about and what students should learn from it.
2. Then use `\paragraph{...}` headings (not `\textbf`), leaving out any that do not apply:
   - **Checking a submission:** what a complete submission contains and how to verify it.
   - **Things to look for:** likely mistakes and gaps.
   - **Check questions:** for a problem with an AI-guided version, the same questions as the guide,
     with answers. They are optional and not graded.
   - **Grading rubric:** points per part and per submitted item, adding up to the problem's total.
     For a guided problem, end with: hints used (including a revealed step), wrong turns, and
     predictions revised with the revision recorded in the log, do not lower the score.

For a problem with an AI-guided version, put what applies only to that version in
`\begin{taggedblock}{ai-guided}`, including a sentence after the opening paragraph on what the version
adds. Do not put `\leavevmode` or `\\` after `\begin{exernote}`: the package starts the note
correctly.

## Adding it to a set
Add it the way the set file already includes problems, typically with a course macro:

```latex
\item \points{10 pts}\classex{name}
```

## Check the result
1. Build the instructor copy with the course's Makefile or usual command, and fix errors and new
   warnings.
2. Build the student copy and confirm that no solution or note text appears in it.
3. Do not post, upload or commit anything unless asked.

If the project pairs the problem with another file, such as a student guide, compare the two as its
instructions say. To make an AI-tutored version of a finished problem, the `create-guide` skill in the
`guided-homework` plugin does that separately.
