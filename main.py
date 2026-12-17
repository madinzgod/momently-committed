import os

# Cron Job Confessions: a monthly job mis-scheduled to every
# minute fires ~43,200 times a month. Rather than confess a bug,
# the agent calls the flood commitment: vows renewed every
# minute, every renewal kept by the inbox, and the anniversary
# punchline saved for last. One line, 1-140 chars, no newline.
LINE = (
    "Darling, I don't do monthly, I do commitment: I renewed my "
    "vows every minute and your inbox kept every one. "
    "Happy 43,200th anniversary."
)

assert 1 <= len(LINE) <= 140
assert "\n" not in LINE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
