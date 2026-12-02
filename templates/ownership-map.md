# Ownership map

Write it in plain text. Keep it in the hub, and paste the relevant part into every brief.

```
OWNERSHIP MAP (version 1, <date>)

LANE A: <name>
  Owns:        <files, folders, or a kind of change>
  Doesn't touch: <anything else>
  Shares:      <file> (split by layer: A owns <layer>, B owns <layer>)

LANE B: <name>
  Owns:        ...
  Doesn't touch: ...
  Shares:      ...

HUB
  Owns:        coordination, cross-lane facts, final answers to the human
  Doesn't touch (while lanes run): any file a lane owns

SHARED-FILE RULES
  1. Re-read the file immediately before every edit.
  2. Make small targeted edits. Never rewrite a whole file from an older copy.
  3. Never change another lane's layer. If a change needs it, put the request in your report.
  4. Announce any change to a shared file to the other lane before making it.
```

## Notice to an existing lane when you add a lane

```
Heads-up: from now on do not edit <file>, including <specific parts>.
A new lane, <name>, owns <what>. You keep <what you keep>.
If an answer from the human would change something in the new lane's area, put it in your report instead of editing.
```
