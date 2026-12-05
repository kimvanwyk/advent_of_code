import common
from common import debug
import settings

from attrs import define
from collections import defaultdict
from rich import print


@define(slots=False)
class Points:
    points: dict = None
    row_idxs: defaultdict = None
    column_idxs: defaultdict = None
    row_max: int = None
    column_max: int = None

    def __attrs_post_init__(self):
        self.points = {}
        self.row_idxs = defaultdict(list)
        self.column_idxs = defaultdict(list)


def process():
    ridx = 0
    pt = Points()
    for row in common.read_string_file():
        if not row:
            pt.row_max = ridx
            pt.column_max = cidx
            ridx = 0
            yield pt
            pt = Points()
        else:
            ridx += 1
            cidx = 0
            for column in row:
                cidx += 1
                if column == "#":
                    pt.points[(ridx, cidx)] = 1
                    pt.row_idxs[ridx].append(cidx)
                    pt.column_idxs[cidx].append(ridx)
    pt.row_max = ridx
    pt.column_max = cidx
    ridx = 0
    yield pt


def part_1():
    for pt in process():
        # debug(pt)
        total = 0
        for ridx, cidx in pt.points.keys():
            for distance in [(idx - cidx) for idx in pt.row_idxs[ridx] if idx > cidx]:
                if all(
                    (
                        pt.points.get((ridx + distance, cidx)),
                        pt.points.get((ridx, cidx + distance)),
                        pt.points.get((ridx + distance, cidx + distance)),
                    )
                ):
                    total += 1
        debug(total)
    return total


def part_2():
    return process()
