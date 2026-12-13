"""Write a one-sentence product review of being human.

The review is a single fixed line: a disappointed customer's verdict on
the shipped human experience, closing with its star rating. Keeping it
as one constant makes every run byte-identical.
"""

import os

# Four escalating defects, each a specific everyday annoyance, then the
# support-desk rebrand as the punchline and the two-star verdict it earns.
REVIEW = (
    "No manual, knees expire at thirty, brain replays 2014 "
    "embarrassments at 3am, bladder books 5am meetings, and "
    "support calls that bug 'dreaming': ★★☆☆☆"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
