import os

# One original line, kept under the 200-character gate.
ENTRY = "I bought a book on procrastination in 2023; it's still in the shrink wrap, which honestly feels like a perfect review."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(ENTRY+"\n")
