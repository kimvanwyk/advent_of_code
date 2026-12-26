import common
from common import debug
import settings

import numpy as np
import networkx as nx
from rich import print
from scipy.optimize import least_squares


def anchored_positions(G, anchors, weight="length"):
    nodes = list(G)
    free = [n for n in nodes if n not in anchors]
    idx = {n: i for i, n in enumerate(free)}
    dist = dict(nx.all_pairs_dijkstra_path_length(G, weight=weight))
    pairs = [(u, v, d) for u in nodes for v, d in dist[u].items() if u < v]

    def coords(x, n):
        return (
            np.asarray(anchors[n]) if n in anchors else x[2 * idx[n] : 2 * idx[n] + 2]
        )

    def residuals(x):
        return [np.linalg.norm(coords(x, u) - coords(x, v)) - d for u, v, d in pairs]

    x0 = np.random.default_rng(0).normal(
        scale=np.mean([d for *_, d in pairs]), size=2 * len(free)
    )
    x = least_squares(residuals, x0).x
    return {n: tuple(coords(x, n)) for n in nodes}


def process():
    for l in common.read_string_file():
        (left, right) = l.split("-")
        yield (int(left), [int(r) for r in right.split(",")])


def make_graph():
    G = nx.Graph()
    for left, rights in process():
        # debug((left, rights))
        G.add_edges_from([(left, r) for r in rights], length=1)
    debug(G)
    return G


def part_1():
    G = make_graph()
    debug(nx.center(G))
    return nx.center(G)[0]


def part_2():
    G = make_graph()
    anchors = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
    # pos = nx.spring_layout(
    #     G,
    #     pos=anchors,
    #     fixed=anchors.keys(),
    #     seed=1,
    #     weight="length",
    #     scale=None,
    #     dim=2,
    #     method="energy",
    # )
    debug(anchored_positions(G, anchors))
    # debug(pos)
