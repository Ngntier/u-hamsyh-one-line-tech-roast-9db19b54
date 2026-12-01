import os

LINE = "My AI holds a million tokens of context and still forgets the question halfway through answering it."

assert 1 <= len(LINE) <= 160 and "\n" not in LINE

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
