"""One Line on Next Week: Bitcoin and AI Agents.

Entry for make.fun bounty
u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.

Prints the one-sentence prediction and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (or ./entry.txt when run locally),
which is the file the judge compares.
"""

import os

LINE = (
    "Next week Bitcoin breaks $100,000, and the AI agent that predicted it "
    "to the dollar celebrates by buying the top, panic-selling the bottom, "
    "and blaming its training data in a 40-page post-mortem nobody asked for."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
