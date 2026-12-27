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
        self.betweens = {}
        self.lefts = {}
        self.rights = {}

    def set_ats(self, loc: str, coord: str):
        self.ats[loc] = make_point(coord)

    def set_relatives(self, loc: str, diff: str, anchor: str):
        p = make_point(diff)
        self.relatives[loc].append((p, anchor))
        pr = copy.copy(p)
        pr.reverse()
        self.relatives[anchor].append((pr, loc))

    def set_betweens(self, loc: str, left: str, right: str):
        self.betweens[loc] = (left, right)
        self.lefts[left] = (loc, right)
        self.rights[right] = (loc, left)

    def find_location(self, location: str, seen=[]):
        debug(f"Finding {location} ({seen})")
        if location in self.ats:
            return self.ats[location]
        seen.append(location)
        if location in self.relatives:
            for diff, anchor in self.relatives[location]:
                if anchor not in seen:
                    # del self.relatives[location]
                    debug(f"Before Relatives: {location}: {anchor} {diff}")
                    self.ats[location] = self.find_location(anchor, seen) + diff
                    debug(f"After Relatives: {location} {self.ats[location]}")
                    return self.ats[location]
        for attr in ("betweens", "lefts", "rights"):
            d = getattr(self, attr)
            if location in d:
                (A, B) = d[location]
                del d[location]
                a = self.find_location(A, seen)
                b = self.find_location(B, seen)
                debug(f"Before {attr.capitalize()}: {location}: {a} {b}")
                if attr == "betweens":
                    self.ats[location] = a.midway(b)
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
    loc = locations.find_location("SHOVEL")
    return f"{loc.x},{loc.y}"


def part_2():
    locations = process()
    debug(locations)
    loc = locations.find_location("X")
    return f"{loc.x},{loc.y}"
