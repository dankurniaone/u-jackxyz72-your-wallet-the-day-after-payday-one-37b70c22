import os

LINE = (
    "Payday you fed me $3,100. By 9 a.m. rent evicted $1,550, "
    "your ex's birthday dinner took $180, and now I'm subletting "
    "my card slot to a bus pass."
)


def main():
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "line outside the 1-200 gate"
    assert "\n" not in LINE and "  " not in LINE, "one line, single spaces"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
