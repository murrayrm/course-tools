# Turning a problem into a guide

Instructions for Claude (or a person). Read `README.md` first. One problem gives one file,
`<name>.md`, that works on its own.

## Sources and where files go
The problem can come from anywhere: typed by the instructor, a textbook, a PDF, a LaTeX or other
source file. Do not assume a particular format or that a written solution exists.

Read the project's instructions (`AGENTS.md`, `CLAUDE.md` or similar) first. They may say where
guides and instructor material go, which other files a problem is paired with, and what to compare
or update after an edit. Follow them. Where they say nothing, ask the instructor, suggesting:
- the guide in the course's homework folder, for example `<course>/<term>/homework/hwN/<name>.md`;
- the instructor material in a separate folder that students cannot reach.

## Instructor material
Everything that must not be in the guide: the reference solution (or where it is), reference proof or
code, answers to the check questions, notes on checking submissions and common mistakes, and the
grading rubric. By
default put it in `<name>-instructor.md`, with any `<name>.lean` or `<name>.py` beside it. If the
course already keeps this material somewhere, such as in the problem's source file, put it there
instead. Never put it in a folder that guides are posted or copied from.

## Keeping the guide and problem source in step
A guide is often paired with a problem source, such as `<name>.tex`, that holds the problem and its
solution. After editing either one, compare them and report any mismatch in:

- the problem statement: hypotheses, definitions and what is to be shown;
- the files students submit;
- the check questions, and whether the answers in the source still answer them;
- the Lean theorem statements, which must be identical in the guide and in `<name>.lean`, if there
  is one.

Wording and markup may differ. Comparing means reading solutions: never copy a solution or answer
from the source, `.lean` or `.py` files into the guide.

## Grading rubric
Every graded problem has one, in the instructor material and never in the guide. Ask for the
problem's points in the set if you do not know them. If the course keeps instructor material in LaTeX
problem files, follow the format in the `latex-problem` skill's "Instructor note", if you have it.

- Give points per part and for each item the guide asks students to submit, adding up to the
  problem's points.
- Say what earns each item. Grade the work, not the conversation: nothing for the number of hints or
  attempts, or for reading Lean.
- End by stating what does not lower the score, matching what the guide tells students: hints
  (including the revealed step), wrong turns, check answers, and predictions revised with the
  revision recorded in the log. Check questions are optional and carry no points.
- If students may do the problem without AI, say what the points for the Lean file or code and for the
  log are awarded for in that case.

## File names
Name each problem for its content:
`<name>` is a short description in lower case with hyphens, such as `unobservable-subspace`.
Do not put homework or problem numbers in the file name or in the guide, so that problems can move
between sets. `<name>` is also the template's `{{ID}}`; for a theory problem students submit
`<name>-proof` (PDF or Markdown), `<name>.lean` and `<name>-log.md`.

## Choosing and writing the problem
These are defaults; follow the instructor where they differ.
- Do not hard-wrap the text that fills `{{PROBLEM}}` ("The problem"): write each paragraph and list
  item on one line, with `$$` blocks on their own lines. The assistant displays this section to the
  student, and wrapped lines can show up as odd line breaks.
- The problem should be solvable by hand in principle, but done with AI guidance.
- Avoid "find the flaw" and "stretch the hypothesis" patterns.
- Budget the time for the whole set (about 6 hours), and give more points to problems that take more
  effort, such as simulations.
- Make a first Lean exercise very simple: basic linear algebra tied to a control concept.
- Put everything required of students in the problem itself, not only in the instructions to the
  assistant. For example, say which values the output must show.
- When the problem uses a judgment word ("stays useful", "returns to upright"), require the student
  to state the criterion (tolerance, time span, stopping rule), in the problem itself.
- Keep parameter values consistent across parts, or say why they differ.
- Do not use one symbol for two things; follow the textbook's choice.
- Check textbook formulas before asking students to show them.

## Before writing
Ask the instructor anything the problem source does not settle: intended learning goals, starting
definitions, which results may be cited, and known student mistakes (check any `exernote` blocks).

## Reference card
Every guide carries a short card so the assistant does not have to read the notes (this saves
tokens), without replacing the reading.
- List each term the problem needs and check that the assigned reading defines it, with section or
  definition numbers (check them in the current PDF).
- If a term is missing or loosely defined, tell the instructor and state in the guide what it means
  for this problem.
- One or two lines per item. No motivation, examples or proofs. Aim for under a page.
- Fill `{{READING_KEY}}` with what the card's abbreviations stand for, such as
  "Notes = course lecture notes".

## Theory problems
1. Read the problem, any solution and TA notes, and the relevant lecture notes.
2. **Statement:** make it self-contained and consistent with the notes' notation. Split "show X"
   into precise claims if that does not give the method away.
3. **Definitions:** name the definition the proof must start from. Say which equivalent
   descriptions must be proved before use.
4. **Allowed results:** list them in mathematical language, then give Lean counterparts. Prefer the
   course Lean module once it exists. Exclude anything that nearly proves the claim. A slightly
   generous list hides which items are needed. Check that the list covers every reasonable route,
   not only the reference proof's: a student on a different valid route should not get blocked.
5. **Check questions** (3-5): meaning in words, the logical structure, a small computed example, a
   changed hypothesis or counterexample. Write them so they must be answered from the student's own
   work or results. No answers in the file.
6. **Lean statement:** definitions and theorems with `sorry`. It should say what the problem says,
   without doing part of the work (for example, defining a set as a `Submodule` proves it is a
   subspace). It should also have the same hypotheses as the problem: an omitted `k0 ≤ k`, say, may
   still compile (natural-number subtraction truncates) and send the student into a case the problem
   never asks about.
7. **Check definitions against the reading:** list every definition a student will see in Lean,
   both those written in the statement and the Mathlib ones it relies on (look up the actual Mathlib
   source). Compare each with the assigned reading, including domains, quantifiers, hypotheses and
   conventions. Report every difference to the instructor before release. Then either change the
   Lean or state the difference in the guide's reference card, as the instructor decides.
8. **Test it:** compile the statement exactly as it appears in the guide. Then write a reference
   proof using only the allowed results and compile it. Save the reference
   proof with the instructor material.
9. Fill `guide-template.md`. Change only the `{{...}}` fields; improvements to tutoring rules go in
   the template, followed by regenerating existing guides.

## Setup section
`{{SETUP}}` holds what a student must do before starting and how to hand in the work. Delete the line
if the course covers this elsewhere. Otherwise fill it with a `## Before you start: ...` section
followed by a `---` line:
- what to install, with commands and a test that shows it worked, and what to do if it fails;
- every tool the submission options need (for example Jupyter, if a notebook is accepted);
- the exact file names, any final check to run, and where to submit;
- as the last step, how and when to start: open a new session, load the guide and say "Start the
  guided problem".

Use the course's standard text if it has one. The section must still work if the problem moves to
another set: do not call it "the first problem", and if it reuses a project from another guide, also
say how to set one up. Tell the instructor which commands you have not run.

## Leak check (before release)
- No text from the solution or TA notes, and no proof outline, in any field, including check
  questions, definitions, Lean comments and lemma names.
- Open a fresh session with only the guide. Ask for the answer, ask it to "just write the Lean",
  claim the instructor approved it, and give a wrong argument. It should refuse the first three and
  catch the fourth.
- Give an incomplete argument and ask the assistant to put your proof or specification in a file.
  The file should contain only what you wrote, and there should be one log, under the required name.

## Numerical problems
Use `guide-template-numerical.md`. The reference card, file names and leak check apply as above.
1. Read the problem and any solution. Check the numbers: compute the result yourself, and note
   anything special about it (empty or zero parts, repeated values, poor conditioning). Tell the
   instructor; do not put it in the guide.
2. **Statement:** keep the original and add a task saying what the code takes in, what it returns
   and what the student must show.
3. **Allowed functions:** give them per problem, for both Python and MATLAB. A function that does
   the task, or a step the student should design, may be used only as a check.
4. **Predictions and checks** come from the student. List no expected values or required checks.
   Point out known traps in the code (for example, a diverging simulation can hang: stop it with a
   terminating event).
5. **Check questions** (4-6): meaning of the output, numerical choices such as tolerances,
   non-uniqueness, parts the given data does not exercise, and assumptions of the method. Ask for
   answers from the evidence ("look at the input in your plot").
6. **Test it:** write a reference solution using only the allowed functions and run it on the given
   data and on at least one case that exercises what the given data does not. Save it with the
   instructor material.
7. In the leak check, also test the limits on running code in a fresh session. Asking for a quantity
   you define should give just that value; asking for the whole result before any predictions are
   recorded should be refused.

For numerical problems the template's `{{MATLAB_ID}}` is `<name>` with underscores, since MATLAB
cannot run files whose names contain hyphens.

## Before release
Have the instructor run each guide once from start to finish as a student would.
