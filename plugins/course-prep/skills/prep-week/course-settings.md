# What a course's instructions need to say

The skill holds no facts about any particular course. It reads them from the course's `AGENTS.md` (or
similar). Not every course needs every item. Ask for what is missing when you need it, and add it to
the course's instructions only if the instructor agrees.

| Item | What to find out |
|---|---|
| Materials | Where the syllabus, web page (local copy and live address), lecture plan, lecture materials, homework sets and shared problem sources, and notes live |
| Builds | How to build the sets and notes, and which versions there are |
| Posting | How files and the web page are released, how to do a dry run, and what must never be posted |
| Lectures | Class length, how much material to plan, teaching style, and format of plans and notes |
| Students | The default background, and how it relates to the stated prerequisites |
| Reading | Textbooks and editions, where students get them, and any reading levels of the course's own |
| Policy | Collaboration and AI use, what students submit, and how check questions and logs are treated |
| Writing | Conventions for course materials |
| Week records | Where they go; by default `prep/weekN.md` in the folder for the term |

## Example section

```markdown
## Weekly prep

- Syllabus: `<term>/syllabus.md`. Web page: local copy `<term>/course-page.wiki`, pasted into the
  wiki by hand.
- Lecture plan: `<term>/lectures/plan.md`. Notes: `notes/`.
- Homework: `<term>/homework/`, `make hwN`. Dry run of posting: `make -n post`.
- Default background: <course or topics students are assumed to know>.
- AI use: <what is allowed, required, and submitted>.
- Week records: `<term>/prep/weekN.md`, not posted.
```
