import os

TEXT = (
    "You set me for every minute, so 'someday' became 1,440 dates today — "
    "I moved into your logs and named our kids stdout and stderr."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
