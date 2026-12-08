import os

ENTRY = (
    "I renamed every variable to data2: the diff is 400 lines of honesty, "
    "no logic changed, and now nothing in here can lie to me about what it holds."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
