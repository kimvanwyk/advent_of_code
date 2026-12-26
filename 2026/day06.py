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


def part_1():
    graph = make_graph()
    debug(graph)
    while len(graph) > 1:
        graph = remove_boundary(graph)
        debug(graph)
    return list(graph.keys())[0]


def part_2():
    return None
