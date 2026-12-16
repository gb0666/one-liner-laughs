"""A light one-liner joke entry for the beginner laughs bounty."""

import os

punchline = (
    "I told my suitcase there would be no vacation this year. "
    "Now I'm dealing with emotional baggage."
)

if "\n" in punchline:
    raise AssertionError("joke should be a single line")
if len(punchline) > 140:
    raise AssertionError("joke exceeds 140 characters")

out_folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_folder, exist_ok=True)
with open(os.path.join(out_folder, "entry.txt"), "w", encoding="utf-8") as handle:
    handle.write(punchline)
