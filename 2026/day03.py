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


def process(include_idx):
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
                    if include_idx:
                        pt.row_idxs[ridx].append(cidx)
                        pt.column_idxs[cidx].append(ridx)
    pt.row_max = ridx
    pt.column_max = cidx
    ridx = 0
    yield pt


def part_1():
    for pt in process(include_idx=True):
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
    for pt in process(include_idx=False):
        # debug(points_tuple)
        totals = 0
        seen = []
        for base_point in pt.points.keys():
            # loop over each row and righter column
            for row_idx in range(1, base_point[1] + 1):
                for column_idx in range(base_point[0], pt.column_max + 1):
                    # debug(base_point, row_idx, column_idx, len(seen))
                    if ((column_idx, row_idx) != base_point) and (
                        (column_idx, row_idx) in pt.points
                    ):
                        # attempt to build the rest of the square
                        (dx, dy) = (column_idx - base_point[0], row_idx - base_point[1])
                        third = (column_idx + abs(dy), row_idx + abs(dx))
                        fourth = (third[0] - dx, third[1] - dy)
                        if third in pt.points and fourth in pt.points:
                            square = [base_point, (column_idx, row_idx), third, fourth]
                            square.sort()
                            if square not in seen:
                                seen.append(square)
        # debug(seen)
        debug(len(seen))
        # break
    return len(seen)


# 1,3
# 5,1   4,-2
# 7,5   2,4
# 3,7   -4,2
