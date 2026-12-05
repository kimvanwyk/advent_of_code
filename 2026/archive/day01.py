import common
from common import debug
import settings

from rich import print

from collections import Counter
import math


def process():
    d = Counter()
    for i in common.read_integer_file():
        d[i] += 1
    return d


def part_1():
    d = process()
    debug(d.most_common(5))
    return math.prod([c[0] for c in d.most_common(3)])


def part_2():
    d = process()
    debug(d.most_common()[-3:])
    return math.prod([c[0] for c in d.most_common()[-3:]])
