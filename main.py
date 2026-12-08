import os

# One packet, one genius upgrade: toast the dry noodle block before brewing.
# Single sentence, 1-180 chars, written to $MAKEFUN_OUTPUT_DIR/entry.txt.
ENTRY = (
    "Toast the dry noodle block in sesame oil until the edges blister and "
    "crackle, then brew it in the packet broth so every strand carries a "
    "smoky crunch against the silky soup."
)

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
print(f"chars: {len(ENTRY)}")
