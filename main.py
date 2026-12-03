import os

ENTRY = "Screened Out (3-0-0)"


def main():
    text = ENTRY.strip()
    # Gate mirror: UTF-8 text, 1-140 characters, not only white space.
    assert text, "entry must not be only white space"
    assert len(text) <= 140, "entry must be at most 140 characters"
    text.encode("utf-8").decode("utf-8")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
