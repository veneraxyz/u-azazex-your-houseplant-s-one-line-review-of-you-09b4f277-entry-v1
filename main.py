"""Your Houseplant's One-Line Review of You.

Writes a single line -- a houseplant's one-line review of its owner as
caretaker, in the plant's own voice -- to /output/entry.txt.
"""
import os

LINE = (
    "He rotates me every Monday for 'even growth', but I still lean toward "
    "the Wi-Fi router \u2014 the only light in this flat that never goes off, "
    "even when he falls asleep on the sofa."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
