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

    def __attrs_post_init__(self):
        self.ats = {}
        self.relatives = defaultdict(list)
        self.betweens = {}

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

    def find_location(self, location: str, seen=[]):
        debug(f"Finding {location} ({seen})")
        seen.append(location)
        no_loop = False
        if location in self.relatives:
            for diff, anchor in self.relatives[location]:
                if anchor not in seen:
                    # del self.relatives[location]
                    no_loop = True
                    debug(f"Before Relatives: {location}: {anchor} {diff}")
                    self.ats[location] = self.find_location(anchor, seen) + diff
                    debug(f"After Relatives: {location} {self.ats[location]}")
        if (location in self.betweens) and not no_loop:
            (left, right) = self.betweens[location]
            del self.betweens[location]
            if left not in seen:
                l = self.find_location(left, seen)
            else:
                l = self.ats[left]
            if right not in seen:
                r = self.find_location(right, seen)
            else:
                r = self.ats[right]
            debug(f"Before Betweens: {location}: {left} {right}")
            self.ats[location] = l.midway(r)
            debug(f"After Betweens: {location} {self.ats[location]}")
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
    rev_count = 0
    for diff, anchor in locations.relatives.values():
        if anchor in locations.ats:
            rev_count += 1
    print(rev_count)
    # return f"{loc.x},{loc.y}"
