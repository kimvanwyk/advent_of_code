import common
from common import debug, Point
import settings

from attrs import define
import re
from rich import print

import copy
from collections import defaultdict


def make_point(str_coords):
    return Point(*[int(c.strip()) for c in str_coords.split(",")])


@define(slots=False)
class Locations:
    ats: dict = None
    relatives: dict = None
    betweens: dict = None
    lefts: dict = None
    rights: dict = None

    def __attrs_post_init__(self):
        self.ats = {}
        self.relatives = defaultdict(list)
        self.betweens = defaultdict(list)
        self.lefts = defaultdict(list)
        self.rights = defaultdict(list)

    def set_ats(self, loc: str, coord: str):
        self.ats[loc] = make_point(coord)

    def set_relatives(self, loc: str, diff: str, anchor: str):
        p = make_point(diff)
        self.relatives[loc].append((p, anchor))
        pr = copy.copy(p)
        pr.reverse()
        self.relatives[anchor].append((pr, loc))

    def set_betweens(self, loc: str, left: str, right: str):
        self.betweens[loc].append((left, right))
        self.lefts[left].append((loc, right))
        self.rights[right].append((loc, left))

    def reduce(self):
        # Loop over all non-ats setting to at if possible until all set
        n = 0
        nothing_loops = 0
        while True:
            n += 1
            print(f"Reduce loop {n:03}")
            print(f"Num of ats: {len(self.ats)}")
            print(f"Num of relatives: {len(self.relatives)}")
            print(f"Num of betweens: {len(self.betweens)}")
            print(f"Num of lefts: {len(self.lefts)}")
            print(f"Num of rights: {len(self.rights)}")
            done_any = False
            to_del = []
            for location, vals in self.relatives.items():
                if location in self.ats:
                    to_del.append(location)
                else:
                    for diff, anchor in vals:
                        debug(
                            f"relatives: {location} {anchor} {diff} {anchor in self.ats}"
                        )
                        if anchor in self.ats:
                            to_del.append(location)
                            done_any = True
                            self.ats[location] = self.ats[anchor] + diff
            for loc in to_del:
                del self.relatives[loc]
            for attr in ("betweens", "lefts", "rights"):
                to_del = []
                d = getattr(self, attr)
                for location, vals in d.items():
                    if location in self.ats:
                        to_del.append(location)
                    else:
                        for A, B in vals:
                            debug(
                                f"{attr}: {location} {A} {B} {A in self.ats} {B in self.ats}"
                            )
                            if A in self.ats and B in self.ats:
                                a = self.ats[A]
                                b = self.ats[B]
                                to_del.append(location)
                                done_any = True
                                if attr == "betweens":
                                    self.ats[location] = a.midway(b)
                                elif attr in ("lefts", "rights"):
                                    dx = (2 * a.x) - b.x
                                    dy = (2 * a.y) - b.y
                                    self.ats[location] = Point(dx, dy)
                for loc in to_del:
                    del d[loc]

            if not done_any:
                nothing_loops += 1
            if nothing_loops > 3:
                break
        print(f"Reduce loops: {n:03}")
        print(f"Num of ats: {len(self.ats)}")

    def find_location(self, location: str, seen=[]):
        debug(f"Finding {location} ({seen})")
        if location in self.ats:
            return self.ats[location]
        seen.append(location)
        if location in self.relatives:
            for diff, anchor in self.relatives[location]:
                debug(f"Before Relatives: {location}: {anchor} {diff} {anchor in seen}")
                if anchor not in seen:
                    # del self.relatives[location]
                    self.ats[location] = self.find_location(anchor, seen) + diff
                    debug(f"After Relatives: {location} {self.ats[location]}")
                    return self.ats[location]
        for attr in ("betweens", "lefts", "rights"):
            d = getattr(self, attr)
            if location in d:
                for A, B in d[location]:
                    debug(
                        f"Before {attr.capitalize()}: {location}: {A} {B} {A in seen} {B in seen}"
                    )
                    # del d[location]
                    if A not in seen:
                        a = self.find_location(A, seen)
                    else:
                        a = self.ats[A]
                    if B not in seen:
                        b = self.find_location(B, seen)
                    else:
                        b = self.ats[B]
                    if attr == "betweens":
                        self.ats[location] = a.midway(b)
                    elif attr in ("lefts", "rights"):
                        dx = (2 * a.x) - b.x
                        dy = (2 * a.y) - b.y
                        self.ats[location] = Point(dx, dy)
                    debug(f"After {attr.capitalize()}: {location} {self.ats[location]}")
                    return self.ats[location]
        debug(f"Returning {location} {self.ats[location]} ({seen})")
        return self.ats[location]


def process():
    locations = Locations()
    patterns = {
        "set_ats": re.compile(r"(?P<loc>\w+) is at (?P<coord>[\w,]+)"),
        "set_relatives": re.compile(
            r"(?P<loc>\w+) is (?P<diff>[\w,+-]+) from (?P<anchor>\w+)"
        ),
        "set_betweens": re.compile(
            r"(?P<loc>\w+) is between (?P<left>\w+) and (?P<right>\w+)"
        ),
    }
    for l in common.read_string_file():
        for f, pattern in patterns.items():
            m = re.search(pattern, l)
            if m:
                getattr(locations, f)(**m.groupdict())
                break
    return locations


def part_1():
    locations = process()
    debug(locations)
    locations.reduce()
    debug(locations)
    loc = locations.ats["SHOVEL"]
    return f"{loc.x},{loc.y}"


def part_2():
    locations = process()
    debug(locations)
    locations.reduce()
    debug(locations)
    for k in ("X", "BJHC", "DHM", "PT", "PTTCSG"):
        for attr in ("ats", "relatives", "betweens", "lefts", "rights"):
            print(f"{k} in {attr}: {k in getattr(locations,attr)}")
            if k in getattr(locations, attr):
                print(getattr(locations, attr)[k])
    # loc = locations.ats["X"]
    # return f"{loc.x},{loc.y}"
