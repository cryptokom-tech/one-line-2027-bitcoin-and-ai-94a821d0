import os

LINE = "By the end of 2027, at least one of OpenAI, Anthropic or Google will let its AI agents pay each other in Bitcoin natively \u2014 I give it a 60% chance."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE
    assert 1 <= len(written) <= 200
    assert written.strip()
    assert "\n" not in written


if __name__ == "__main__":
    main()
