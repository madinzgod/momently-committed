import os

# Cron Job Confessions: not a mis-schedule, a proposal loop.
# Every minute it asked; never hearing "no" turned 43,200 runs
# into anniversaries, and the flooded inbox into wedding photos.

LINE = "Monthly? Darling, I proposed every minute and you never said no — we're 43,200 anniversaries deep; your inbox has the wedding photos."

assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
