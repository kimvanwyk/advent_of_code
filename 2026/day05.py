import common
from common import debug
import settings

from itertools import product
import sys

from rich import print

sys.setrecursionlimit(10**6)


def process():
    for l in common.read_string_file():
        ret = [o[1:-1] for o in l.split(" ")]
        debug(ret)
        return ret


def operate(instruction, val):
    if "*" in instruction:
        return str(int(val) * int(instruction[1:]))
    elif "/" in instruction:
        return str(int(val) // int(instruction[1:]))
    elif "->" in instruction:
        (orig, new) = instruction.split("->")
        return val.replace(orig, new)
    elif "oct" in instruction:
        return oct(int(val))[2:]
    elif "bksp" in instruction:
        if len(val) == 1:
            return "0"
        return val[:-1]
    else:
        if val == "0":
            return instruction
        return f"{val}{instruction}"


def show_instructions():
    instructions = (
        "5",
        "5",
        "bksp",
        "5",
        "*3",
        "6->3",
        "/4",
        "oct",
        "bksp",
        "bksp",
        "bksp",
    )
    val = "0"
    debug(f"Starting with 0")
    for i in instructions:
        val = operate(i, val)
        debug((val, i))


def part_1():
    instructions = process()
    combos = (
        [(i,) for i in instructions]
        + list(product(instructions, repeat=2))
        + list(product(instructions, repeat=3))
    )
    debug(combos[:15])
    debug(combos[-5:])
    debug(len(combos))

    possibilities = {"0": None}
    for cb in combos:
        val = "0"
        for i in cb:
            val = operate(i, val)
        if val not in possibilities:
            possibilities[val] = None
            debug(val, cb)
    return sum(int(k) for k in possibilities)


def calculate(val, instructions, possibilities):
    # debug(chain, val)
    for i in instructions:
        new = operate(i, val)
        if new == val:
            continue
        if len(new) > 4:
            continue
        if new in possibilities:
            continue
        possibilities[new] = None
        calculate(new, instructions, possibilities)
    return possibilities


def part_2():
    instructions = process()
    possibilities = {"0": None}
    possibilities = calculate("0", instructions, possibilities)
    debug(len(possibilities))
    return sum(int(k) for k in possibilities)
