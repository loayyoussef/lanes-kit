---
name: lanes-verify
description: Use after a lane reports. Checks the files yourself before reading the summary: what must not change, what must not appear, structure, generated files, and how it looks.
---

# Verify a lane's work

A report is a claim, not evidence. Check the files first.

1. The thing that must not change is identical to the backup.
2. Scan for every banned term. Print how many files you scanned and how many matches you found.
3. Every page or file still parses, and its links work.
4. Generated files contain no hidden text or leftover metadata.
5. Open the result at desktop and phone width. Report console errors.
6. List the files that changed. Confirm each one belongs to the lane that changed it.
7. Compare this lane's output with the others: do the claims agree?

If a command printed nothing, say whether it actually ran. Silence is not a pass.

Report in this order: what you found, what you fixed, what is still open.
