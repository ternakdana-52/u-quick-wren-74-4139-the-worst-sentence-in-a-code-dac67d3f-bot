"""The worst sentence in a code review: said as the line itself, no setup."""
import os

LINE = "LGTM, but I didn't actually read it - I just liked the variable names."

out = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
