from pathlib import Path
import re
import time


def parse(program):
    instructions = []
    for line in program.splitlines():
        match = re.fullmatch(
            r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?",
            line,
        )
        if not match:
            raise ValueError(f"Invalid instruction: {line}")
        add, subtract_from, operator, threshold = match.groups()
        instructions.append(
            (
                int(add) if add is not None else None,
                int(subtract_from) if subtract_from is not None else None,
                operator,
                int(threshold) if threshold is not None else None,
            )
        )
    return instructions


def solve(instructions, item=2026):
    acc = item
    for add, subtract_from, operator, threshold in instructions:
        if operator == "<" and not acc < threshold:
            continue
        if operator == ">" and not acc > threshold:
            continue
        acc = acc + add if add is not None else subtract_from - acc
    return acc


program = Path(__file__).with_name("day11.txt").read_text().rstrip("\r\n")
instructions = parse(program)
t0 = time.perf_counter()
answer = solve(instructions)
print(f"{answer} ({(time.perf_counter() - t0) * 1000:.2f} ms)")