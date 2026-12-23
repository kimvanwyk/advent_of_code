import common
from common import debug
import settings

import networkx as nx
from rich import print


def process():
    for l in common.read_string_file():
        (left, right) = l.split("-")
        yield (int(left), [int(r) for r in right.split(",")])


def part_1():
    G = nx.Graph()
    for left, rights in process():
        # debug((left, rights))
        G.add_edges_from([(left, r) for r in rights])
    debug(G)
    debug(nx.center(G))
    return nx.center(G)[0]


def part_2():
    return process()
