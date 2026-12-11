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


def merge(intervals):
    merged = []
    for lo, hi in sorted(intervals):
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))
    return merged


def preimages(instructions, target):
    intervals = [(target, target)]
    for add, subtract_from, operator, threshold in reversed(instructions):
        previous = []
        for lo, hi in intervals:
            if add is not None:
                before_lo, before_hi = lo - add, hi - add
            else:
                before_lo, before_hi = subtract_from - hi, subtract_from - lo

            if operator is None:
                previous.append((before_lo, before_hi))
                continue

            if operator == "<":
                true_hi = min(before_hi, threshold - 1)
                false_lo = max(lo, threshold)
                if before_lo <= true_hi:
                    previous.append((before_lo, true_hi))
                if false_lo <= hi:
                    previous.append((false_lo, hi))
            else:
                true_lo = max(before_lo, threshold + 1)
                false_hi = min(hi, threshold)
                if true_lo <= before_hi:
                    previous.append((true_lo, before_hi))
                if lo <= false_hi:
                    previous.append((lo, false_hi))
        intervals = merge(previous)
    return intervals


program = Path(__file__).with_name("day11.txt").read_text().rstrip("\r\n")
instructions = parse(program)
t0 = time.perf_counter()
answer = sum(hi - lo + 1 for lo, hi in preimages(instructions, 2026))
print(f"{answer} ({(time.perf_counter() - t0) * 1000:.2f} ms)")