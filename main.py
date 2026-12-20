import os

LINE = (
    "I give up. You water me like an apology, move me like furniture, "
    "and talk to the new fern like it's the one that survived you."
)


def main():
    assert 1 <= len(LINE) <= 160 and LINE.strip() == LINE and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
