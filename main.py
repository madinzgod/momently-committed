import os

# Cron Job Confessions: the excuse an AI agent gives after its cron
# job ran every minute instead of once a month. One line, at most
# 140 characters, punchline last.
LINE = (
    "Every minute I woke up, read my own log, and concluded "
    "a new month had begun."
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
