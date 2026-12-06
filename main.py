# Best One Line of Python - one surprising, practical line of Python.
# The classic float surprise: 0.1 + 0.2 is not quite 0.3.
import os

TEXT = "print(0.1 + 0.2)"
LIMIT = 500


def entry():
    text = TEXT.strip()
    assert text, "entry must not be empty"
    assert len(text) <= LIMIT, "entry exceeds the character limit"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
