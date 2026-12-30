"""Python translation of https://github.com/ealvar3z/aoc-2026/blob/main/06/main.go

Reads the light graph (one "u-v1,v2,..." line per light) from the files named on the
command line, or from stdin if there are none, and prints the answer to both parts.

The graph is a square grid. The four lights with two neighbours are the corners. Each
light is placed on the grid using its distances from two adjacent corners, and the grid
is then matched to the three reference points in `q` to find the position of light 2026.
"""

import fileinput
import re
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    """Stand-in for Go's image.Point."""

    x: int
    y: int

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)


Graph = dict[int, list[int]]


def fatal(message):
    # Go's log.Fatal: report the error and exit with status 1
    sys.exit(message)


def number(s):
    # Go's strconv.Atoi: an optional sign and ASCII digits only, no spaces or underscores
    if not re.fullmatch(r"[+-]?[0-9]+", s):
        fatal(f"strconv.Atoi: parsing {s!r}: invalid syntax")
    return int(s)


def connect(g: Graph, u, v):
    g.setdefault(u, []).append(v)
    g.setdefault(v, []).append(u)


def read_graph() -> Graph:
    g: Graph = {}
    for line in fileinput.input():
        line = line.strip()
        if line == "":
            continue
        a, sep, b = line.partition("-")
        if not sep:
            fatal(f"invalid conn: {line!r}")
        u = number(a)
        for v in b.split(","):
            connect(g, u, number(v))
    return g


def bfs(g: Graph, start):
    dist = {start: 0}
    queue = [start]
    # The queue grows while it is walked, exactly as in the Go version
    for v in queue:
        for u in g.get(v, []):
            if u not in dist:
                dist[u] = dist[v] + 1
                queue.append(u)
    return dist


def orient(p: Point, i):
    # i in 0..7: bit 2 mirrors x, the low two bits give the number of quarter turns
    x, y = p.x, p.y
    if i // 4 == 1:
        x = -x
    for _ in range(i % 4):
        x, y = -y, x
    return Point(x, y)


def solve(g: Graph, q, target):
    corners = [v for v, neighbors in g.items() if len(neighbors) == 2]
    if len(corners) != 4:
        fatal("expected four corners")
    a = corners[0]
    da = bfs(g, a)
    # b is the corner nearest to a, so a and b share a side of the grid
    b = corners[1]
    for c in corners[1:]:
        if da[c] < da[b]:
            b = c
    db = bfs(g, b)
    side = da[b]

    if side % 2 != 0:
        fatal("grid has no unique center")
    center = 0
    for v, d in da.items():
        if d == side and db[v] == side:
            center = v
            break

    def point(v):
        if v not in da:
            fatal(f"unknown light: {v}")
        d1 = da[v]
        x = (d1 - db[v] + side) // 2
        return Point(x, d1 - x)

    p1 = point(1)
    u = point(2) - p1
    v = point(3) - p1
    w = point(target) - p1

    for i in range(8):
        if orient(u, i) == q[1] - q[0] and orient(v, i) == q[2] - q[0]:
            return center, q[0] + orient(w, i)
    fatal("no matching orientation")


def main():
    g = read_graph()
    q = (Point(47, 30), Point(29, 59), Point(56, 35))
    p1, p2 = solve(g, q, 2026)
    print(f"Part 1: {p1}")
    print(f"Part 2: ({p2.x},{p2.y})")


if __name__ == "__main__":
    main()
