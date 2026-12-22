"""The Strangest Gift Tag Under the Christmas Tree — one line, written exactly, no trailing newline."""
import os

# The tag itself: a lost ring, a denied turkey, and dinner still on time.
ENTRY = "To Dad, from the attic: your wedding ring, found in the turkey you swore you checked in 1998. Dinner's at six."
assert 1 <= len(ENTRY) <= 120, len(ENTRY)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
