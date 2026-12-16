"""One-Liner Laughs - a beginner's joke, one sentence."""

import os

# The suitcase took the news badly, and honestly, who can blame it.
ENTRY = "I told my suitcase there would be no vacation this year. Now I'm dealing with emotional baggage."


def write_entry():
    # One line only, and it must fit the bounty's limit.
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 140
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    write_entry()
