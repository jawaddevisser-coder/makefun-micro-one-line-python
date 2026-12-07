"""Write the winning one line of Python to entry.txt.

The one-liner reads words from stdin and prints a top-10 word-frequency
bar chart. It is stdlib-only and writes to $MAKEFUN_OUTPUT_DIR first,
then /output/entry.txt, then the script directory as a last resort.
Each target is attempted inside its own try/except OSError block, and
this program never removes, recreates or chmods /output itself.
"""

import os

LINE = "import collections,sys;print('\\n'.join(f'{w:>12} {\"█\"*c}' for w,c in collections.Counter(sys.stdin.read().lower().split()).most_common(10)))"


def _write(path):
    text = LINE.rstrip("\n")
    if not text.strip():
        raise ValueError("one-liner is empty")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass  # best effort: the file content is already written


def main():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    )
    for target in targets:
        try:
            _write(target)
            return
        except (OSError, UnicodeError):
            continue


if __name__ == "__main__":
    main()
