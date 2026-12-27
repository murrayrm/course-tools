# Guided homework

For instructors and TAs. Students see only the per-problem guide.

| File | Purpose |
|---|---|
| `README.md` | Goals, AI-use rules, submission, grading (this file) |
| `authoring.md` | How to turn a problem into a guide |
| `guide-template.md` | Student-facing tutoring instructions (theory problems) |
| `guide-template-numerical.md` | The same for numerical problems |

## Goals
- Students construct proofs from definitions and explain them.
- Theory problems: students also produce a Lean version that is a direct translation of their own
  written proof. They need not know or read Lean: the assistant writes it, and it checks the proof in
  the background. Do not grade students on understanding the Lean code.
- Numerical problems: students specify the steps, predict the results and design the checks, then
  produce a Python or MATLAB implementation.
- Students are prepared for a closed-book, likely multiple-choice final that tests key ideas rather
  than heavy calculation.

A homework set is made up of guided problems, some theory and some numerical.

## AI-use rules
- Any AI chat or coding tool, with the problem's guide loaded.
- Course materials, references, TA, instructor and classmates as in the course collaboration policy.
- No prior-year or found solutions.
- Help is limited by the guide's hint ladder, with at most one revealed step per problem, recorded.
- The written proof or specification is the student's: the assistant may order and typeset it in a
  file, but adds nothing.
- Lean and code may rely only on what the guide lists.
- Numerical problems: students may ask the assistant for intermediate values of quantities they
  define, at any stage. The complete procedure and checks run only after predictions are recorded.
- Students may sketch first and mark gaps to fill later. A submission is complete only when no gaps
  or `sorry` remain.

Check that the course's collaboration policy says the same thing, and that it mentions guides.

## What students submit
1. Written proof (theory) or step specification with predictions and checks (numerical).
2. The Lean file, or the code and its output, matching it.
3. Session log, including the student's name, the AI model used, and their reflection. This is a summary; transcripts are not collected.

## Grading (draft, not settled)
Homework is a small part of the grade and most students are expected to get full credit. The final
exam is the main check on understanding. Claude does a first pass and a person reviews its summary.

Each problem has a rubric in its instructor material (`authoring.md`, "Grading rubric"). Hints used,
including the revealed step (level 4 of the hint ladder), do not lower the score.

Suggested check, for each theory problem (for numerical problems, run the code, match it to the
specification, and compare the stated predictions with the output):
1. **Mechanical:** the Lean file compiles; no `sorry`, `admit`, new `axiom` or `native_decide`;
   `#print axioms` shows only `propext`, `Classical.choice`, `Quot.sound`; definitions and theorem
   statements are identical to those in the guide. Run this yourself; do not trust the log.
2. **Match:** each Lean block corresponds to a sentence of the written proof, and no step appears
   only in Lean. Only allowed results are used.
3. **Understanding:** the written work and reflection show the key ideas. Check answers are not
   graded; read them for common confusions to go over in class.
4. **Summary for the human grader:** how far they got, whether it is complete, hints used, which
   ideas they did or did not show, and anything that looks inconsistent.

## Limits to keep in mind
- The guide is instructions to a model, not an enforcement mechanism. A student can ignore it or ask
  another assistant, and the session log is self-reported and editable.
- Tools differ in how closely they follow the rules. Try each new guide in at least one chat tool
  and one coding tool before release, including by asking it directly for the answer.
- Students read the whole guide, so it must contain nothing you would not hand them.

## Open items
- [ ] Lean versions of lecture-note results (a course module students can import).
- [ ] Standard setup text, for the templates' setup field, for a Lean + Mathlib project and a coding
      agent.
- [ ] Try the numerical template (`kalman-decomposition`) in a student session and revise.
- [ ] Representative final-exam questions, on homework or as an in-class quiz of at most 15 minutes.
- [ ] Final grading scheme.
- [ ] Review the most recent CDS 110 final as a model (files were empty placeholders when this was written).
