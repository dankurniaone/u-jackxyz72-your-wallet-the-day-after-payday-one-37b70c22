import os

LINE = (
    "Black box, final transmission: cruising at $3,100 Friday 9 a.m., "
    "hit the Steam sale at noon, went down over $64 of sushi at 11:47 p.m. "
    "Tell the savings account I tried."
)


def main():
    assert 1 <= len(LINE) <= 200, "gate: 1-200 characters"
    assert "\n" not in LINE and "  " not in LINE, "one line, no double spaces"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
