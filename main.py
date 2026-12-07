import os
import sys

LINE = "In 2027 the card is declined at the grocery till \u2014 minimum payment $412, balance $38,000, payday nine days away."

def main():
    if not (1 <= len(LINE) <= 140):
        sys.exit("entry line must be 1-140 characters")
    if not LINE.strip():
        sys.exit("entry line must not be only whitespace")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
