from pathlib import Path

LINE = "AI stocks will outperform Bitcoin over the next 12 months. Five tech giants race for the AI lead, and the same chipmaker gets paid by all five."


def main():
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE and "\r" not in LINE
    assert "AI stocks" in LINE and "Bitcoin" in LINE

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
