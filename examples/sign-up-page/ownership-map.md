# Sign-up page: ownership map

Three lanes share one file, split by layer.

```
OWNERSHIP MAP (version 1)

COPY LANE
  Owns:           the visible text in signup.html (labels, hints, error messages, button, confirmation)
  Doesn't touch:  styles.css, signup.js, and any id, name, type, required or autocomplete attribute

DESIGN LANE
  Owns:           styles.css, and the class attributes in signup.html
  Doesn't touch:  any visible text, signup.js, any other attribute

LOGIC LANE
  Owns:           signup.js, and the id, name, type, required and autocomplete attributes in signup.html
  Doesn't touch:  any visible text, styles.css, class attributes

SHARED FILE: signup.html, split by layer (text / classes / behavior attributes)
  Re-read it right before every edit. Small edits only. Never rewrite it from an older copy.

PASSWORD RULES: decided in the hub, written in CLAUDE.md. All three lanes use them.
```
