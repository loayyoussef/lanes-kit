# edits.py: apply a list of exact-string edits, or none of them.
# Run in isolated mode so a stray file in the working directory can't shadow a module:
#   python3 -I edits.py
import sys

# (file, old, new, expected_count)
EDITS = [
    ("page-one.html", "old sentence one", "new sentence one", 1),
    ("page-two.html", "old sentence two", "new sentence two", 1),
]

def main():
    contents = {}
    for path, old, new, n in EDITS:
        text = contents.get(path)
        if text is None:
            with open(path, encoding="utf-8") as f:
                text = f.read()
            contents[path] = text
        found = text.count(old)
        if found != n:
            sys.exit(f"STOP: {path}: expected {n} match(es), found {found} for: {old[:60]!r}")

    # Every edit checked. Now apply.
    for path, old, new, n in EDITS:
        contents[path] = contents[path].replace(old, new)
    for path, text in contents.items():
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"Applied {len(EDITS)} edit(s) to {len(contents)} file(s).")

main()
