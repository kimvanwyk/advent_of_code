import common
from common import debug
import settings

from collections import defaultdict

# Algorithmic guidance taken from https://jjrgn.substack.com/p/advent-of-code-2026-day-6-obscured


def process():
    for l in common.read_string_file():
        (left, right) = l.split("-")
        yield (int(left), [int(r) for r in right.split(",")])


def make_graph():
    graph = defaultdict(list)
    for left, rights in process():
        graph[left].extend(rights)
        for right in rights:
            graph[right].append(left)
    return graph


def remove_boundary(graph: dict):
    # Remove all nodes with fewer than 4 edges
    # These must be on the boundary
    to_delete = []
    for k, v in graph.items():
        if len(v) < 4:
            to_delete.append(k)
    for k in to_delete:
        del graph[k]
    # Remove all edges to removed nodes
    for k, v in graph.items():
        graph[k] = [edge for edge in v if edge in graph]
    return graph


def distances_from_node(graph, start_node):
    distances = {start_node: 0}
    queue = [start_node]
    for node in queue:
        for edge in graph[node]:
            if edge not in distances:
                distances[edge] = distances[node] + 1
                queue.append(edge)
    return distances


def find_corners(graph):
    corners = [k for k, v in graph.items() if len(v) == 2]
    # pick first corner arbitrarily
    a = corners[0]
    dist_a = distances_from_node(graph, a)
    # find adjacent corner
    b = corners[1]
    for c in corners[1:]:
        if dist_a[c] < dist_a[b]:
            b = c
    dist_b = distances_from_node(graph, b)
    side_len = dist_a[b]
    return ((a, b), dist_a, dist_b, side_len)


def part_1():
    graph = make_graph()
    debug(distances_from_node(graph, 4))
    (corners, dist_a, dist_b, side_len) = find_corners(graph)
    # Find the point with the same distance from both corners
    centre = 0
    for node, dist in dist_a.items():
        if dist == side_len and dist_b[node] == side_len:
            centre = node
    return centre


def part_2():
    return None
