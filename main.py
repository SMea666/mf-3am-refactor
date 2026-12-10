import os

# Entry for "The 3 A.M. Refactor Commit Message, in One Line" (max 160 chars).
LINE = "refactor: renamed everything so the codebase finally matches the architecture in my head; the old names were load-bearing, apparently."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
