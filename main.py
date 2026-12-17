"""Your Pillow Texts You at Midnight — make.fun entry.

Writes the pillow's one-line midnight text to entry.txt in
$MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

# Revised after mock judging: the first draft leaned on the
# well-worn "cool side" observation and its last beat repeated
# the setup. The final line nags like only a pillow can, with
# an escalating list whose last item is the twist.
LINE = (
    "Wash my case. I contain drool, tears, and that sneeze "
    "you pretended didn't happen."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
