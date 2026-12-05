import common
from common import debug
import settings

from rich import print

import itertools
import json
import os.path
import re

COLOURS = "roygbv"
MAX_LEN = 8
MIN_LEN = 3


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


def check_prod_len():
    max_q = 0
    min_q = 8
    for pattern in process():
        if "?" in pattern:
            s = set([c for c in pattern])
            if len(s) >= 2:
                n = len(pattern)
                if n > max_q:
                    max_q = n
                if n < min_q:
                    min_q = n
    debug(max_q, min_q)


def load_patterns():
    if os.path.exists("pattern_mins.json"):
        with open("pattern_mins.json", "r") as fh:
            return json.load(fh)
    products = {}
    for n in range(MIN_LEN, MAX_LEN + 1):
        products[n] = {}
        for chars in itertools.product(COLOURS, repeat=n):
            products[n]["".join(chars)] = find_min_string("".join(chars))
    with open("pattern_mins.json", "w") as fh:
        json.dump(products, fh)
    return products


def part_1():
    # check_prod_len()
    products = load_patterns()
    debug(products.keys())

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
                # find all precomputed patterns that match
                minval = len(pattern)
                regex_pattern = pattern.replace("?", ".")
                l = f"{len(pattern)}"
                for k in products[l]:
                    m = re.match(regex_pattern, k)
                    if m:
                        if products[l][k] < minval:
                            minval = products[l][k]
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
