import common
from common import debug
import settings

from rich import print

import itertools

COLOURS = "roygbv"


def find_min_string(pattern):
    for n in range(1, (len(pattern) // 2) + 2):
        # debug(
        #     pattern,
        #     n,
        #     pattern[:n] * ((len(pattern) // n) + 1),
        #     pattern in (pattern[:n] * ((len(pattern) // n) + 1)),
        # )
        if pattern in (pattern[:n] * ((len(pattern) // n) + 1)):
            return n
    return len(pattern)


def process():
    # prod check showed at most 7 ?

    for l in common.read_string_file():
        if l[0] != "#":
            yield l


def check_prod():
    for n in range(8):
        debug(n, len([c for c in itertools.product(COLOURS, repeat=n)]))
    max_q = 0
    for pattern in process():
        n = len([c for c in pattern if c == "?"])
        if n > max_q:
            if len(set([c for c in pattern])) >= 2:
                max_q = n
    debug(max_q)


def part_1():
    products = {}
    for n in range(1, 8):
        products[n] = [c for c in itertools.product(COLOURS, repeat=n)]
    debug([len(v) for v in products.values()])

    total = 0
    # debug([c for c in itertools.combinations_with_replacement(COLOURS, 4)])
    num_done = 0
    for pattern in process():
        debug(f"{pattern=}")
        # if all ?, set 1
        if "?" in pattern:
            unique = set([c for c in pattern])
            debug(unique)
            if len(unique) <= 2:
                minval = 1

            else:
                num_placeholders = len([c for c in pattern if c == "?"])
                debug(f"{num_placeholders=}")
                if num_placeholders:
                    minval = len(pattern)
                    for placeholders in products[num_placeholders]:
                        # if placeholders[0] == "b" and placeholders[1] == "v":
                        #     debug(placeholders)
                        chars = []
                        n = 0
                        for c in pattern:
                            if c == "?":
                                c = placeholders[n]
                                n += 1
                            chars.append(c)
                        # if "bvbg" in "".join(chars)[:4]:
                        #     debug(placeholders)
                        #     debug("".join(chars))
                        new = find_min_string("".join(chars))
                        if new < minval:
                            minval = new
        else:
            minval = find_min_string(pattern)
        debug(f"{minval=}")
        total += minval
        num_done += 1
        # if num_done > 1:
        #     break
    return total


def part_2():
    return process()
