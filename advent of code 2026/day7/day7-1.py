import re
import time
from pathlib import Path


def parse(text):
    instructions = {}
    for line in text.splitlines():
        if match := re.fullmatch(r"([A-Z]+) is at (-?\d+),(-?\d+)", line):
            name, x, y = match.groups()
            instructions[name] = ("at", int(x), int(y))
        elif match := re.fullmatch(
            r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", line
        ):
            name, dx, dy, source = match.groups()
            instructions[name] = ("from", int(dx), int(dy), source)
        elif match := re.fullmatch(
            r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line
        ):
            name, first, second = match.groups()
            instructions[name] = ("between", first, second)
        else:
            raise ValueError(f"Unrecognized instruction: {line!r}")
    return instructions


def locate(name, instructions, cache, visiting):
    if name in cache:
        return cache[name]
    if name in visiting:
        raise ValueError(f"Cyclic location instructions involving {name}")
    if name not in instructions:
        raise ValueError(f"No location instruction for {name}")

    visiting.add(name)
    instruction = instructions[name]
    if instruction[0] == "at":
        _, x, y = instruction
        location = (x, y)
    elif instruction[0] == "from":
        _, dx, dy, source = instruction
        x, y = locate(source, instructions, cache, visiting)
        location = (x + dx, y + dy)
    else:
        _, first, second = instruction
        x1, y1 = locate(first, instructions, cache, visiting)
        x2, y2 = locate(second, instructions, cache, visiting)
        location = ((x1 + x2) // 2, (y1 + y2) // 2)
    visiting.remove(name)
    cache[name] = location
    return location


def solve(instructions):
    x, y = locate("SHOVEL", instructions, {}, set())
    return f"{x},{y}"


def main():
    text = Path(__file__).with_name("day7.txt").read_text().rstrip("\r\n")
    instructions = parse(text)

    t0 = time.perf_counter()
    answer = solve(instructions)
    print(f"{answer} ({(time.perf_counter() - t0) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
