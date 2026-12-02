---
name: lanes-triage
description: Use when several lanes have reported and left open questions. Sorts the questions into facts, taste and chores, proposes a reversible default for each, and asks the user one short question.
---

# Triage the questions

Do not forward the questions one by one.

1. Sort every question into one of three kinds.
   - **Fact:** only the user knows it. Default: rewrite the sentence so it no longer depends on the fact. Invent nothing. Keep the question on the open list.
   - **Taste:** a choice between acceptable options. Default: keep what is there, or choose the option that is easiest to undo.
   - **Chore:** something that should be done anyway. Do it.
2. Write one short message. The first line says what is blocking the user, if anything. Then the facts, the taste defaults and the chores, each in one line.
3. End with one question the user can answer in a word.
4. After the answer, apply the defaults, log them in the changelog, and keep a short list of what is still open.
