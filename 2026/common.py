from attrs import define
from rich import print

import settings

from copy import copy
from itertools import product


def read_integer_file(fn=None):
    for line in read_string_file(fn):
        yield (int(line))


def read_string_file(fn=None):
    if fn is None:
        fn = settings.settings.input_file
    with open(fn, "r") as fh:
        for line in fh:
            yield line.strip()


def debug(*m):
    if settings.settings.debug:
        print(*m)


def idempotent(object):
    return object


@define(order=True)
class Point:
    x: int
    y: int

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)

    def __hash__(self):
        return hash((self.x, self.y))

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def set_min_x(self, x):
        self.__class__.min_x = x

    def set_min_y(self, y):
        self.__class__.min_y = y

    def set_max_x(self, x):
        self.__class__.max_x = x

    def set_max_y(self, y):
        self.__class__.max_y = y

    def reverse(self):
        self.x *= -1
        self.y *= -1

    def midway(self, other):
        dx = self.x + ((other.x - self.x) // 2)
        dy = self.y + ((other.y - self.y) // 2)
        return Point(dx, dy)

    def grid_bounds(self):
        return (
            Point(self.min_x, self.min_y),
            Point(self.max_x, self.min_y),
            Point(self.min_x, self.max_y),
            Point(self.max_x, self.max_y),
        )

    def in_bounds(self, min_point, max_point):
        return (min_point.x <= self.x <= max_point.x) and (
            min_point.y <= self.y <= max_point.y
        )

    def in_grid(self):
        return (self.min_x <= self.x <= self.max_x) and (
            self.min_y <= self.y <= self.max_y
        )

    def get_neighbour_points(self):
        return [
            self + Point(ix, iy)
            for ix, iy in product(range(-1, 2), range(-1, 2))
            if self + Point(ix, iy) != self
        ]

    def above(self):
        p = copy(self)
        p.y -= 1
        return p

    def below(self):
        p = copy(self)
        p.y += 1
        return p

    def left(self):
        p = copy(self)
        p.x -= 1
        return p

    def right(self):
        p = copy(self)
        p.x += 1
        return p


if __name__ == "__main__":
    for x, y in ((1, 1), (0, 0), (5, 5)):
        p = Point(x, y)
        p.set_min_x(0)
        p.set_min_y(0)
        p.set_max_x(5)
        p.set_max_y(5)
        print(p)
        for direction in ("above", "below", "left", "right"):
            new = getattr(p, direction)()
            print(f"{direction}: {new}. In grid: {new.in_grid()}")

    d = {}
    d[Point(0, 0)] = 123
    print(d)
    print(Point(0, 0) in d)
