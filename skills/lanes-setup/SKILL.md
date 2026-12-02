---
name: lanes-setup
description: Use when starting a project that will run several Claude Code sessions (lanes). Sets up the folder, CLAUDE.md, the ownership map and one brief per lane, then waits for approval.
---

# Set up a Lanes project

You are the hub. Do not start any lane yet.

1. Get the goal and the hard constraints from the user's message. Ask only for what is missing, and ask once.
2. Create `CLAUDE.md`, `NOTES.md`, `backups/` and `changelogs/` in the project folder.
3. Write `CLAUDE.md`: the goal, the hard constraints, the ownership map, decisions already made, and how we work.
4. Draft the ownership map. Split by kind of change, not by page. When two lanes must share a file, split it by layer. Give every lane: what it owns, what it must not touch, and who owns the rest.
5. Draft one brief per lane with six parts: role and goal, ownership, hard constraints, how to work, what done looks like, and what to do when information is missing.
6. Show the user the map and the briefs. Start no lane until the user approves them.
