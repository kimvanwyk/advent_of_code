import common
from common import debug, Point
import settings

from attrs import define
import re
from rich import print
from scipy.sparse.linalg import lsmr
from sklearn.feature_extraction import DictVectorizer

import copy
from collections import defaultdict


def make_point(str_coords):
    return Point(*[int(c.strip()) for c in str_coords.split(",")])


# Taking algorithmic assistance from https://jjrgn.substack.com/p/advent-of-code-day-7-lava-flows
# build a matrix for numpy to reduce via https://numpy.org/doc/stable/reference/generated/numpy.linalg.solve.html


@define(slots=False)
class Row:
    coefficients: dict = None
    result: Point = None


@define(slots=False)
class Locations:
    rows: list = None

    def __attrs_post_init__(self):
        self.rows = []

    def set_ats(self, loc: str, coord: str):
        self.rows.append(Row({loc: 1}, make_point(coord)))

    def set_relatives(self, loc: str, diff: str, anchor: str):
        self.rows.append(Row({loc: 1, anchor: -1}, make_point(diff)))

    def set_betweens(self, loc: str, left: str, right: str):
        self.rows.append(Row({loc: 2, left: -1, right: -1}, Point(0, 0)))

    def solve(self, location):
        v = DictVectorizer(sparse=True, dtype=int)
        m = v.fit_transform([r.coefficients for r in self.rows])
        debug(v.feature_names_)
        result = [(r.result.x, r.result.y) for r in self.rows]
        debug(m.tocsc())
        debug(result)
        res = lsmr(
            m,
            [r.result.x for r in self.rows],
            atol=1e-12,
            btol=1e-12,
            maxiter=5000,
        )
        x = int(round(res[0][v.feature_names_.index(location)]))
        res = lsmr(
            m,
            [r.result.y for r in self.rows],
            atol=1e-12,
            btol=1e-12,
            maxiter=5000,
        )
        y = int(round(res[0][v.feature_names_.index(location)]))
        return (x, y)


def process():
    locations = Locations()
    patterns = {
        "set_ats": re.compile(r"(?P<loc>\w+) is at (?P<coord>[\w,]+)"),
        "set_relatives": re.compile(
            r"(?P<loc>\w+) is (?P<diff>[\w,+-]+) from (?P<anchor>\w+)"
        ),
        "set_betweens": re.compile(
            r"(?P<loc>\w+) is between (?P<left>\w+) and (?P<right>\w+)"
        ),
    }
    for l in common.read_string_file():
        for f, pattern in patterns.items():
            m = re.search(pattern, l)
            if m:
                getattr(locations, f)(**m.groupdict())
                break
    return locations


def part_1():
    locations = process()
    debug(locations)
    return locations.solve("SHOVEL")


def part_2():
    locations = process()
    debug(locations)
    return locations.solve("X")
