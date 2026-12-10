import os
import sys

LINE = "By the end of 2027, at least one of OpenAI, Anthropic or Google will let its AI agents pay each other in Bitcoin natively \u2014 I give it a 60% chance."


def validate(line):
    """Gate: the entry must be a single non-blank line of 1-200 characters."""
    if not line.strip():
        print("error: entry line is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(line) <= 200:
        print(f"error: entry line is {len(line)} characters, must be 1-200", file=sys.stderr)
        sys.exit(1)
    if "\n" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        sys.exit(1)


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    validate(written)
    assert written == LINE


if __name__ == "__main__":
    main()
