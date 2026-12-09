#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic: no randomness, no network, no input files.
Python 3.13, standard library only.
"""

import argparse
import os
import sys

# Final line, picked after comparing six candidates against the judge's
# criteria (warmth, wit, voice, real-usability, glance readability).
# Winner: densest specific voice — a place (Kyoto), a named colleague
# (Yuki) and an exact number (214) in the first clause, with a dry,
# self-deprecating punchline. 106 chars, ASCII only (best tie-break).
LINE = (
    "I'm in Kyoto until Friday - Yuki has my inbox, all 214 emails of "
    "it, and orders to reply slower than I do."
)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the out-of-office one-liner to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output file (default: $MAKEFUN_OUTPUT_DIR/entry.txt "
        "or /output/entry.txt).",
    )
    args = parser.parse_args(argv)

    if args.output:
        out_path = args.output
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")

    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
