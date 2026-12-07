# What You'd Do With Your Last $100 - one honest line about the last $100.
# Groceries and a bus pass: hunger is the one bill still payable on time.
import os

TEXT = "I would spend my last $100 on a week of groceries and a bus pass, because rent is already late and hunger is the one bill I can still pay on time."
LIMIT = 280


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
