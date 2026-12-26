import common
from common import debug, Point
import settings

from collections import defaultdict

from attrs import define

# Algorithmic guidance taken from https://jjrgn.substack.com/p/advent-of-code-2026-day-6-obscured


def process():
    for l in common.read_string_file():
        (left, right) = l.split("-")
        yield (int(left), [int(r) for r in right.split(",")])


@define(slots=False)
class Graph:
    graph: dict = None
    dist_a: dict = None
    dist_b: dict = None
    side_len: int = None
    centre: int = None

    def __attrs_post_init__(self):
        self.graph = defaultdict(list)
        for left, rights in process():
            self.graph[left].extend(rights)
            for right in rights:
                self.graph[right].append(left)

    def distances_from_node(self, start_node):
        distances = {start_node: 0}
        queue = [start_node]
        for node in queue:
            for edge in self.graph[node]:
                if edge not in distances:
                    distances[edge] = distances[node] + 1
                    queue.append(edge)
        return distances

    def find_corners(self):
        corners = [k for k, v in self.graph.items() if len(v) == 2]
        # pick first corner arbitrarily
        a = corners[0]
        self.dist_a = self.distances_from_node(a)
        # find adjacent corner
        b = corners[1]
        for c in corners[1:]:
            if self.dist_a[c] < self.dist_a[b]:
                b = c
        self.dist_b = self.distances_from_node(b)
        self.side_len = self.dist_a[b]

    def find_centre(self):
        # Find the point with the same distance from both corners
        self.centre = 0
        for node, dist in self.dist_a.items():
            if dist == self.side_len and self.dist_b[node] == self.side_len:
                self.centre = node


# def orient(p: Point, i):
#     # i in 0..7: bit 2 mirrors x, the low two bits give the number of quarter turns
#     x, y = p.x, p.y
#     if i // 4 == 1:
#         x = -x
#     for _ in range(i % 4):
#         x, y = -y, x
#     return Point(x, y)


def part_1():
    graph = Graph()
    graph.find_corners()
    graph.find_centre()
    debug(graph)
    return graph.centre


def part_2():
    return None
