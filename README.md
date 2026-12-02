# Lanes kit

Templates, prompts and skills for running several Claude Code sessions on one project: one hub you talk to, and a lane for each job.

Read the article: https://louxd.substack.com/p/lanes-how-i-orchestrate-ai-agents

## What is in it

- `templates/`: the project instructions, the ownership map, the brief, the lane setup card, the changelog, the hand-off note, the message to the human and the verification checklist.
- `prompts/`: copy-paste prompts for the hub: set up, check the work, triage the questions, resolve a conflict, add a lane, hand off, and three loops.
- `scripts/edits.py`: an edit script that checks every edit before it writes any.
- `examples/`: a sign-up page and a landing page, with the briefs for each lane.
- `skills/`: four hub skills (set up, triage, verify, hand off) and two role skills (build lane, design lane).
- `agents/check-lane.md`: a read-only reviewer.

## Use it in five steps

1. Create an empty folder. In Claude Code, create a project and link the folder to it.
2. Copy `templates/CLAUDE.template.md` into the folder as `CLAUDE.md`. Fill in the goal and the constraints.
3. Open the first chat in that project. This is the hub. Paste `prompts/01-first-message-to-the-hub.md`, edited for your project.
4. Read the ownership map and the briefs the hub drafts. Approve them, then start one lane per area.
5. When the lanes report, use `prompts/02-check-the-work.md`, then `prompts/03-triage-the-questions.md`.

## Using the skills and the agent

Copy a folder from `skills/` into `.claude/skills/` in your project, or into your user skills folder. Copy `agents/check-lane.md` into `.claude/agents/`.

**Status:** the templates and prompts come straight from the workflow. The skill and agent files follow the documented formats, but I have not tested them end to end. Treat them as starting points.

## License

MIT. See `LICENSE`.
