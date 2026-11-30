import os

# One-line entry: the defense of fries in a milkshake, argued on flavor logic.
LINE = "Fries dipped in a milkshake aren't weird \u2014 hot salt plus cold sweet is the same deal as salted caramel, except the fries bring crunch and the shake brings the spoon you don't have to wash."

def main():
    text = LINE.strip()
    if not text or len(text) > 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
