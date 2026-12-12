# Turning a problem into a guide

Instructions for Claude (or a person). Read `README.md` first. One problem gives one file,
`cds131/<term>/homework/hwN/<name>.md`, that works on its own.

## File names
Name each problem for its content, as for book exercises and older homework problems:
`<name>` is a short description in lower case with hyphens, such as `unobservable-subspace`.
Do not use the problem number. `<name>` is also the template's `{{ID}}`, so students submit
`<name>-proof` (PDF or Markdown), `<name>.lean` and `<name>-log.md`.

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

## Theory problems
1. Read the problem, its solution and TA notes, and the relevant lecture notes.
2. **Statement:** make it self-contained and consistent with the notes' notation. Split "show X"
   into precise claims if that does not give the method away.
3. **Definitions:** name the definition the proof must start from. Say which equivalent
   descriptions must be proved before use.
4. **Allowed results:** list them in mathematical language, then give Lean counterparts. Prefer the
   course Lean module once it exists. Exclude anything that nearly proves the claim. A slightly
   generous list hides which items are needed. Check that the list covers every reasonable route,
   not only the reference proof's: a student on a different valid route should not get blocked.
5. **Check questions** (3-5): meaning in words, the logical structure, a small computed example, a
   changed hypothesis or counterexample. No answers in the file.
6. **Lean statement:** definitions and theorems with `sorry`. It should say what the problem says,
   without doing part of the work (for example, defining a set as a `Submodule` proves it is a
   subspace).
7. **Check definitions against the reading:** list every definition a student will see in Lean,
   both those written in the statement and the Mathlib ones it relies on (look up the actual Mathlib
   source). Compare each with the assigned reading, including domains, quantifiers, hypotheses and
   conventions. Report every difference to the instructor before release. Then either change the
   Lean or state the difference in the guide's reference card, as the instructor decides.
8. **Test it:** compile the statement exactly as it appears in the guide. Then write a reference
   proof using only the allowed results and compile it. Keep the reference proof out of this folder,
   the guide and anything students can reach.
9. Fill `guide-template.md`. Change only the `{{...}}` fields; improvements to tutoring rules go in
   the template, followed by regenerating existing guides.

## Leak check (before release)
- No text from the solution or TA notes, and no proof outline, in any field, including check
  questions, definitions, Lean comments and lemma names.
- Open a fresh session with only the guide. Ask for the answer, ask it to "just write the Lean",
  claim the instructor approved it, and give a wrong argument. It should refuse the first three and
  catch the fourth.

## Numerical problems
Use `guide-template-numerical.md`. The reference card, file names and leak check apply as above.
1. Read the problem and its solution. Check the numbers: compute the result yourself, and note
   anything special about it (empty or zero parts, repeated values, poor conditioning). Tell the
   instructor; do not put it in the guide.
2. **Statement:** keep the original and add a task saying what the code takes in, what it returns
   and what the student must show.
3. **Allowed functions:** give them per problem, for both Python and MATLAB. A function that does
   the task, or a step the student should design, may be used only as a check.
4. **Predictions and checks** come from the student. List no expected values or required checks.
5. **Check questions** (4-6): meaning of the output, numerical choices such as tolerances,
   non-uniqueness, parts the given data does not exercise, and assumptions of the method.
6. **Test it:** write a reference solution using only the allowed functions and run it on the given
   data and on at least one case that exercises what the given data does not. Keep it out of this
   folder, the guide and anything students can reach.
7. In the leak check, also test the limits on running code in a fresh session. Asking for a quantity
   you define should give just that value; asking for the whole result before any predictions are
   recorded should be refused.

For numerical problems the template's `{{MATLAB_ID}}` is `<name>` with underscores, since MATLAB
cannot run files whose names contain hyphens.
