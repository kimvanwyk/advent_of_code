import common
from common import debug, Point
import settings

import copy

from attrs import define
from rich import print

CONNECTOR_MAP = {
    "left": ("-", "F", "L"),
    "right": ("-", "7", "J"),
    "above": ("|", "F", "7"),
    "below": ("|", "L", "J"),
}

# map edge and connector sets to the type the point must be
NEIGHBOUR_TYPES = {
    frozenset(("ae", "le")): "F",
    frozenset(("ae", "re")): "7",
    frozenset(("be", "le")): "L",
    frozenset(("be", "re")): "J",
    frozenset(("lc", "rc")): "-",
    frozenset(("ac", "bc")): "|",
    frozenset(("ac", "lc")): "J",
    frozenset(("ac", "rc")): "L",
    frozenset(("bc", "lc")): "7",
    frozenset(("bc", "rc")): "F",
    frozenset(("ac", "le", "re")): "|",
    frozenset(("bc", "le", "re")): "|",
    frozenset(("lc", "ae", "be")): "-",
    frozenset(("rc", "ae", "be")): "-",
    frozenset(("le", "re")): "|",
    frozenset(("ae", "be")): "-",
}


def process():
    grid = {}
    base_point = Point(0, 0)
    base_point.set_min_x(0)
    base_point.set_min_y(0)
    base_point.set_max_x(None)
    base_point.set_max_y(None)
    y = -1
    for l in common.read_string_file():
        if not l:
            base_point.set_max_y(y)
            yield grid
            y = -1
            grid = {}
            base_point.set_max_x(None)
            base_point.set_max_y(None)
        else:
            y += 1
            if base_point.max_x is None:
                base_point.set_max_x(len(l) - 1)
            for x, c in enumerate(l):
                grid[Point(x, y)] = c if c != "." else "x"


def parse_grid(grid: dict):
    if not settings.settings.debug:
        return
    updates = {}
    for pt, value in grid.items():
        if value != "x":
            continue
        neighbours = []
        # check if there are adjoining connectors
        for direction in ("left", "right", "above", "below"):
            first = direction[0]
            d = getattr(pt, direction)()
            # check edge
            # debug(d)
            if (
                not d.in_grid()
                or (grid[d] == "#")
                or (first == "l" and grid[d] in ("7", "J", "|"))
                or (first == "r" and grid[d] in ("F", "L", "|"))
                or (first == "a" and grid[d] in ("L", "J", "-"))
                or (first == "b" and grid[d] in ("F", "7", "-"))
            ):
                neighbours.append(f"{first}e")
            # check connector:

            if d.in_grid() and (grid[d] in CONNECTOR_MAP[direction]):
                neighbours.append(f"{first}c")

        neighbours.sort()
        neighbours = set(neighbours)
        debug(neighbours)
        for nk in NEIGHBOUR_TYPES:
            if neighbours >= nk:
                updates[pt] = NEIGHBOUR_TYPES[nk]
                break
    grid.update(updates)


def draw_grid(grid: dict):
    rows = [[]]
    current_y = None
    for pt, v in grid.items():
        if current_y is None:
            current_y = pt.y
        if pt.y != current_y:
            rows.append([])
            current_y = pt.y
        rows[-1].append(v)
    for row in rows:
        print("".join(row))


def part_1():
    for grid in process():
        # debug(Point(0, 0).grid_bounds())
        # draw_grid(grid)
        for n in range(100):
            g = copy.copy(grid)
            parse_grid(grid)
            if grid == g:
                debug(n)
                break
            # debug("")
            # draw_grid(grid)
        debug("")
        draw_grid(grid)
        # break


def part_2():
    return process()
