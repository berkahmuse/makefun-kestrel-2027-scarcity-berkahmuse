"""Write the one-line 2027 Bitcoin and AI prediction to /output/entry.txt."""

import os

LINE = (
    "By end-2027, I expect endlessly copied AI minds to hoard Bitcoin's "
    "fixed 21 million: a listed AI firm will disclose a BTC treasury, "
    "yet settle under 1% of its agent payments on Bitcoin's base layer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
