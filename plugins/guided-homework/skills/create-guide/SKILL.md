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
2. Find out which problem, course and term. Ask about anything `authoring.md` says to ask that the
   problem source does not settle.
3. Follow `authoring.md`, starting from the template that fits:
   - proofs: [guide-template.md](guide-template.md)
   - computations: [guide-template-numerical.md](guide-template-numerical.md)
4. Test the guide and run the leak check as `authoring.md` describes. Report what you could not test.

Students read the guide: never put solutions, reference proofs, expected results or TA notes in it,
and keep your reference solutions out of any folder that students can reach.

To change how the tutor behaves, edit the template and then regenerate the guides built from it, not
one guide alone.
