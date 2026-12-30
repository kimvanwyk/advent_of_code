import common
from common import debug
import settings

from attrs import define
from rich import print


@define(slots=False)
class Params:
    seed: list = None
    start: int = None
    length: int = None
    password: list = None

    def __attrs_post_init__(self):
        self.password = []

    def extend(self):
        self.password.extend(self.seed)
        step = 1
        while len(self.password) <= (self.start + self.length):
            extra = self.password[step - 1 : (2 * step) - 1]
            extra.reverse()
            self.password.extend(extra)
            debug((step, extra, len(self.password)))
            step += 1
        debug((self.start, self.length, len(self.password)))
        # debug(self.password)

    def snippet(self):
        return "".join(self.password[self.start - 1 : self.start - 1 + self.length])


def process():
    params = Params()
    for l in common.read_string_file():
        (attr, val) = l.split(": ")
        if "Seed" in attr:
            params.seed = list(val)
        elif "start" in attr:
            params.start = int(val)
        elif "length" in attr:
            params.length = int(val)
    return params


def part_1():
    params = process()
    debug(params)
    params.extend()
    return params.snippet()


def part_2():
    params = process()
    debug(params)
    params.start += 100000000000000
    params.extend()
    return process()
