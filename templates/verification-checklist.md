# Verification checklist

Run these yourself after each lane reports. Do not read the summary first.

## Core checks

- [ ] **Must not change.** Compare against the original.
- [ ] **Must not appear.** Scan for every banned term. Use a script you can read, and print the number of files scanned.
- [ ] **Still well-formed.** Every page or file parses. Links and scripts intact.
- [ ] **Generated assets are clean.** No hidden text, titles, descriptions or metadata you did not put there.
- [ ] **Looks right.** Open the output at desktop and phone width. Check the console or test output for errors.
- [ ] **Diff scope.** The only files that changed are the ones this lane owns.

## Cross-lane checks (only the hub can do these)

- [ ] Claims in one lane's output match another's.
- [ ] Two lanes did not edit the same layer.
- [ ] Facts that appear in several places agree.

## Check the check

- [ ] Did the command actually run? A search that errors out prints nothing, and nothing looks like a pass.
- [ ] Did the scan cover the files it should? Print the count.
- [ ] Is the preview serving the latest files, or a stale copy?
