import common
from common import debug
import settings

import sortedcontainers
from rich import print

from collections import defaultdict
import itertools


def process():
    columns_dict = sortedcontainers.SortedDict()
    rows_dict = sortedcontainers.SortedDict()
    for l in common.read_string_file():
        (x, y) = [int(c) for c in l.split(",")]
        if x not in columns_dict:
            columns_dict[x] = sortedcontainers.SortedList()
        columns_dict[x].add(y)
        if y not in rows_dict:
            rows_dict[y] = sortedcontainers.SortedList()
        rows_dict[y].add(x)
    return (columns_dict, rows_dict)


def part_1():
    (columns_dict, rows_dict) = process()
    debug(columns_dict)
    debug(rows_dict)
    max_area = 0
    for left_column in columns_dict:
        debug(f"{left_column=}")
        if len(columns_dict[left_column]) > 1:
            for left_row in columns_dict[left_column]:
                for right_column in columns_dict:
                    if right_column > left_column:
                        for right_row in columns_dict[right_column]:
                            debug(
                                f"{right_column=}",
                                f"{right_row=}",
                            )
                            area = ((abs(right_column - left_column)) + 1) * (
                                (abs(right_row - left_row) + 1)
                            )
                            debug(
                                f"{max_area=}, {area=}, ({left_column=}, {left_row=}), ({right_column=}, {right_row=})"
                            )
                            if area > max_area:
                                max_area = area
    return max_area


def part_2():
    (columns_dict, rows_dict) = process()
    debug(columns_dict)
    debug(rows_dict)
