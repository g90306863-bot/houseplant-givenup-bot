import os

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry:
    entry.write("You wrote 'water me' on my pot, then forgot. I have stopped making leaves.\n")
