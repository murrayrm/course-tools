---
name: create-guide
description: Turn a homework problem into an AI-tutored guided-homework file, either a theory problem checked with Lean or a numerical problem in Python or MATLAB. Use when creating, editing or testing a guided homework problem or its tutoring templates.
license: CC-BY-4.0
---

# Create a guided homework problem

A guide is one Markdown file that a student loads into an AI tool. The assistant leads them through
the problem without giving away the solution. You are helping the instructor write it.

1. Read [README.md](README.md) (goals, AI-use rules, submission, grading) and
   [authoring.md](authoring.md) (procedure). Read both before writing anything.
2. Find out which problem, course and term. The problem can come from any source. Read the
   project's instructions for where files go and what the problem is paired with. Ask about anything
   `authoring.md` says to ask that neither settles.
3. Follow `authoring.md`, starting from the template that fits:
   - proofs: [guide-template.md](guide-template.md)
   - computations: [guide-template-numerical.md](guide-template-numerical.md)
4. Write the instructor material (reference solution, check-question answers, checking notes, grading
   rubric) where the project keeps it, outside anything students can reach.
5. Test the guide and run the leak check as `authoring.md` describes. Report what you could not test.
6. After editing a guide or its paired problem source (such as `<name>.tex`), compare the two and
   report any mismatch, as `authoring.md` describes under "Keeping the guide and problem source in
   step".

Students read the guide: never put solutions, reference proofs, expected results or TA notes in it,
and keep your reference solutions out of any folder that students can reach.

To change how the tutor behaves, edit the template and then regenerate the guides built from it, not
one guide alone.
