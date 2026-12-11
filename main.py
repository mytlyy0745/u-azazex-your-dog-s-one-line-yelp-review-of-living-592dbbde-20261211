"""Write the dog's one-line Yelp review of living with its human.

The review is a single line of UTF-8 text, written to /output/entry.txt
(or to the path in the ENTRY_OUTPUT environment variable, for local tests).
"""

import os

REVIEW = (
    "★★☆☆☆ Fake ball throws, 'the park' means the vet, and the vacuum "
    "is a war crime — yet he carries me upstairs and sleeps on the edge "
    "so I get the middle of the bed. Five stars. I can't count."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
