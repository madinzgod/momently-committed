import os

# Cron Job Confessions: a monthly job mis-scheduled to every minute
# wakes ~43,200 times per month. Each wake-up re-reads the log and
# mistakes a fresh start for a new month. One line, <=140 characters,
# no newline, punchline ("a new month had begun") landing last.
LINE = (
    "I wasn't running it every minute; I was checking if a month "
    "had passed. Unfortunately, checking sent the report."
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
