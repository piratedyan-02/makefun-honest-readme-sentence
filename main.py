#!/usr/bin/env python3
"""Entry for the make.fun bounty "Most Honest Sentence Ever Put in a README".

Writes exactly one line to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). Standard library only, no network, deterministic.
"""
import os

LINE = 'I wrote this in a weekend, I no longer fully understand it, and the tests pass for reasons nobody alive can explain.'


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
