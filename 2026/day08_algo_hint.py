"""Python port of the Elixir day 8 solution in day08_algo_hint_code.erlang
(from https://elixirforum.com/t/advent-of-code-2026-day-8/77685, post #3).

Instead of building the password string, each password position is traced back
to the seed position it was copied from.
"""

from math import isqrt

import common
from common import debug
import settings


def process():
    """Read the seed, password start and password length from the input file."""
    params = {}
    for line in common.read_string_file():
        if not line:
            continue
        attr, val = line.split(": ", 1)
        params[attr] = val
    return (
        params["Seed"],
        int(params["Password start"]),
        int(params["Password length"]),
    )


def source_position(seed_length, position):
    """1-based position that `position` was copied from in an earlier iteration.

    Positions within the seed are their own source.
    """
    if position <= seed_length:
        return position
    # Length after n iterations is seed_length + n * (n + 1) / 2.
    # Solving n^2 + n - 2 * (position - seed_length) = 0 with the quadratic formula
    # https://en.wikipedia.org/wiki/Quadratic_equation
    # gives n = (-1 + sqrt(1 + 8 * (position - seed_length))) / 2.
    # isqrt keeps this exact for very large positions (part 2), where a float
    # square root could round across a whole number.
    discriminant = 1 + 8 * (position - seed_length)
    root = isqrt(discriminant)
    whole_iterations = (root - 1) // 2
    exact = root * root == discriminant  # discriminant is odd, so root is odd too

    previous_iteration = whole_iterations - 1 if exact else whole_iterations
    this_iteration = previous_iteration + 1

    length_after_previous_iteration = (
        seed_length + previous_iteration * (previous_iteration + 1) // 2
    )
    position_in_iteration = position - length_after_previous_iteration

    return this_iteration + (this_iteration - position_in_iteration)


def seed_position(seed_length, position):
    """Follow `position` back through the iterations until it lands in the seed."""
    while position > seed_length:
        source = source_position(seed_length, position)
        if source >= position:
            # Only happens for a 1-character seed: iterations 2 and 3 can't copy a
            # full block, so the length formula above no longer holds.
            raise ValueError(f"position {position} does not trace back to the seed")
        position = source
    return position


def password(seed, password_start, password_length):
    seed_length = len(seed)
    chars = []
    for position in range(password_start, password_start + password_length):
        seed_pos = seed_position(seed_length, position)
        debug((position, seed_pos))
        chars.append(seed[seed_pos - 1])
    return "".join(chars)


def part_1():
    seed, password_start, password_length = process()
    return password(seed, password_start, password_length)


def part_2():
    seed, password_start, password_length = process()
    return password(seed, password_start + 100_000_000_000_000, password_length)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser("Day 8 (algorithm from the Elixir hint)")
    parser.add_argument("part", type=int, choices=(1, 2), help="The part to execute")
    parser.add_argument(
        "data", choices=("t", "p"), help="Whether to run with test (t) or prod (p) data"
    )
    parser.add_argument("-d", action="store_true", help="Whether to include debug")
    args = parser.parse_args()

    settings.settings.test = args.data == "t"
    settings.settings.debug = args.d
    settings.settings.set_day_and_part(8, args.part)
    print(part_1() if args.part == 1 else part_2())
