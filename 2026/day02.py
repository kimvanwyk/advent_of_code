import common
from common import debug
import settings

from rich import print

INDICES = dict([(n, c) for (c, n) in enumerate("roygbv", 1)])


def process():
    return common.read_string_file()


def part_1():
    debug(INDICES)
    for pattern in process():
        if pattern:
            i = 1
            total = 0
            for p in pattern:
                if INDICES[p] > i:
                    total += INDICES[p] - i
                else:
                    total += (6 - i) + INDICES[p]
                i = INDICES[p]
            debug(pattern)
            debug(total)
    return total


def part_2():
    return process()
