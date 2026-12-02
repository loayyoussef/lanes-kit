# Brief (six parts)

Role and goal, ownership, hard constraints, how to work, what done looks like, and what to do when information is missing.

```
You are the <name> lane.

GOAL
<What this lane is for, and for whom.>

OWNERSHIP
You own: <files / areas / kind of change>.
Do not touch: <files / areas>. <Other lane> owns <what>.
Shared file: <file>. You own <layer>. Re-read it right before every edit. Never rewrite it from an older copy.

HARD CONSTRAINTS
- <What must never change.>
- <What must never appear.>
- <What must stay true.>
- Do not invent facts, numbers, quotes or results. Every claim must already be in the existing material.

HOW TO WORK
- Before your first edit, copy <what you own> to <before-phase>/ so the human can diff and roll back. Back up only what you own.
- Make small checked edits (section 5 in Part 2). Assert that each old string matches before writing.
- Log every edit in <before-phase>/CHANGELOG.md: file, old, new, why.
- After each batch, <sync / build / test command>, then check <pages / outputs> at <sizes>. Check the console or test output for errors.

DONE LOOKS LIKE
- <The outcome, in checkable terms.>
- Checks run and their results.
- A short report with: what changed and why; open questions for the human; decisions that belong to the human.
- Nothing committed or published unless told to.

WHEN INFORMATION IS MISSING
Leave the text as it is and list the gap as a question in your report. Do not guess.
```
