import common
from common import debug
import settings

from collections import Counter

from rich import print

INDICES = dict([(n, c) for (c, n) in enumerate("roygbv", 1)])
DISTANCES = {}
for n, c in enumerate("roygbvroygbv", 1):
    if n > 6:
        break
    d = {}
    for i in range(1, 7):
        d[i] = "roygbvroygbv"[(n - 1) + i]
    DISTANCES[c] = d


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
    debug(DISTANCES)
    for pattern in process():
        if pattern:
            cnt = Counter()
            for c in pattern:
                cnt[c] += 1
            debug(pattern, cnt)
            i = "r"
            total = 0
            while sum(cnt.values()):
                for dist in range(6, 0, -1):
                    if cnt[DISTANCES[i][dist]]:
                        cnt[DISTANCES[i][dist]] -= 1
                        total += dist
                        i = DISTANCES[i][dist]
                        debug(f"{total=} {dist=} {i=}")
                        break
    return total
