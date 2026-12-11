"""Write the dog's one-line Yelp review of living with its human.

The review is a single line of UTF-8 text, written to /output/entry.txt
(or to the path in the ENTRY_OUTPUT environment variable, for local tests).
"""

import os

# The review is built from three beats: the star rating, the grievances,
# and the verdict that contradicts them. Joined with single spaces.
RATING = "★★☆☆☆"
GRIEVANCES = (
    "Fake ball throws, 'the park' means the vet, and the vacuum "
    "is a war crime — yet he carries me upstairs and sleeps on the edge "
    "so I get the middle of the bed."
)
VERDICT = "Five stars. I can't count."

REVIEW = " ".join((RATING, GRIEVANCES, VERDICT))

# The competition caps the line at 199 characters; fail loudly in local
# testing rather than submitting an over-long entry.
assert len(REVIEW) <= 199, f"review is {len(REVIEW)} chars, cap is 199"


def output_path() -> str:
    """Where the entry goes: ENTRY_OUTPUT if set (local tests), else the
    grader's fixed /output/entry.txt."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    out_path = output_path()
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Write the exact line as UTF-8 bytes — no trailing newline, so the
    # file content is byte-for-byte the review and nothing else.
    with open(out_path, "wb") as fh:
        fh.write(REVIEW.encode("utf-8"))


if __name__ == "__main__":
    main()
