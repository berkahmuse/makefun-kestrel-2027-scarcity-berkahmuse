"""Write the one-line 2027 Bitcoin and AI prediction to /output/entry.txt."""

import os

LINE = (
    "By end-2027, I expect endlessly copied AI minds to hoard Bitcoin's "
    "fixed 21 million: a listed AI firm will disclose a BTC treasury, "
    "yet settle under 1% of its agent payments on Bitcoin's base layer."
)


def validate(line: str) -> str:
    """Enforce the 1-200 character, single-line entry gate."""
    if not 1 <= len(line) <= 200 or "\n" in line or not line.strip():
        raise ValueError("entry must be one line of 1-200 characters")
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
