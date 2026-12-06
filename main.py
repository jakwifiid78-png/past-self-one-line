"""Past-Self: one line to your past self before that trade.

Entry for the make.fun contest "One Line to Your Past Self Before That
Trade". The program writes a single line — a warning addressed to the
entrant's past self, moments before a specific regretted trade — to
<OUTPUT_DIR>/entry.txt (default /output), creating the directory if
needed. The line is UTF-8, exactly one line, 224 characters.
"""

import os

LINE = (
    "Stop. It's 2:47 a.m., you're three espressos deep, and that 50x long "
    "on the memecoin a Telegram admin 'found' for you is not a strategy "
    "— he dumped his whole bag six minutes ago, and you are the exit "
    "liquidity he prayed for."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
