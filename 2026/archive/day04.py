"""Hint from https://elixirforum.com/t/advent-of-code-2026-day-4/77637
"""

import common
from common import debug
import settings

from rich import print

import itertools
import re


def process():
    for l in common.read_string_file():
        if l[0] != "#":
            yield l


def find_min_string(pattern):
    # special case all ?
    if all([c == "?" for c in pattern]):
        debug("All ?, return 1")
        return 1
    debug(f"Pattern: {pattern}")
    for n in range(1, len(pattern) + 1):
        matched = True
        batched = ["".join(list(t)) for t in itertools.batched(pattern, n)]
        # debug(batched)
        first = batched[0]
        debug(f"Trying {first}")
        for chars in batched[1:]:
            # replace any ? in first if the current batch has a real var in that place
            if "?" in first:
                new = []
                for f, c in itertools.zip_longest(first, chars, fillvalue="?"):
                    if f == "?":
                        f = c
                    new.append(f)
                first = "".join(new)
                debug(f"Replaced ?: {first}")
            debug(f"{first} comp to {chars}")
            for f, c in zip(first, chars):
                if (c != "?") and (f != c):
                    matched = False
                    break
        if matched:
            debug(f"Match: {first} ({len(first)})")
            return len(first)
    return 0


def part_1():
    total = 0
    for pattern in process():
        total += find_min_string(pattern)
        debug("")
    return total


def part_2():
    pattern = "".join([p for p in process()])
    total = find_min_string(pattern)
    return total
