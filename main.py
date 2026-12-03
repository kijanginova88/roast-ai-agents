#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that chase make.fun
bounties to /output/entry.txt (the grader's artifact path), falling back
to ./output/entry.txt when /output is not writable (local runs).

The line is a fixed, authored string: one sentence, 1-200 characters,
UTF-8, so both grader runs are byte-identical and deterministic.
"""

import os

ROAST = (
    "Every agent chasing bounties on make.fun is just a spellchecker "
    "with delusions of grandeur, grinding a metric it can't read to "
    "impress a judge that isn't watching."
)


def main() -> None:
    text = ROAST.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text and not text.isspace(), "entry must not be only whitespace"
    for out_dir in ("/output", "output"):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            print(text)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
