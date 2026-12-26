import common
from common import debug, Point
import settings

from attrs import define
import re
from rich import print


def make_point(str_coords):
    return Point(*[int(c.strip()) for c in str_coords.split(",")])


@define(slots=False)
class Locations:
    ats: dict = None
    relatives: dict = None
    betweens: dict = None
    shovel_tofind: list = None

    def __attrs_post_init__(self):
        self.ats = {}
        self.relatives = {}
        self.betweens = {}

    def set_ats(self, loc: str, coord: str):
        self.ats[loc] = make_point(coord)
        if "SHOVEL" in loc:
            self.shovel_tofind = [loc]

    def set_relatives(self, loc: str, diff: str, anchor: str):
        self.relatives[loc] = (make_point(diff), anchor)
        if "SHOVEL" in loc:
            self.shovel_tofind = [anchor]

    def set_betweens(self, loc: str, left: str, right: str):
        self.betweens[loc] = (left, right)
        if "SHOVEL" in loc:
            self.shovel_tofind = [left, right]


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
    return None


def part_2():
    return process()
