import re
import time
from collections import Counter
from fractions import Fraction
from pathlib import Path


def parse(text):
    instructions = []
    for line in text.splitlines():
        if match := re.fullmatch(r"([A-Z]+) is at (-?\d+),(-?\d+)", line):
            name, x, y = match.groups()
            instructions.append((name, ("at", int(x), int(y))))
        elif match := re.fullmatch(
            r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", line
        ):
            name, dx, dy, source = match.groups()
            instructions.append((name, ("from", int(dx), int(dy), source)))
        elif match := re.fullmatch(
            r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line
        ):
            name, first, second = match.groups()
            instructions.append((name, ("between", first, second)))
        else:
            raise ValueError(f"Unrecognized instruction: {line!r}")
    return instructions


def solve(instructions):
    equations = []
    names = {name for name, _ in instructions}
    for name, instruction in instructions:
        if instruction[0] == "at":
            _, x, y = instruction
            terms = {name: 1}
            rhs_x, rhs_y = Fraction(x), Fraction(y)
        elif instruction[0] == "from":
            _, dx, dy, source = instruction
            names.add(source)
            terms = {name: 1}
            terms[source] = terms.get(source, 0) - 1
            rhs_x, rhs_y = Fraction(dx), Fraction(dy)
        else:
            _, first, second = instruction
            names.update((first, second))
            terms = {name: 2}
            terms[first] = terms.get(first, 0) - 1
            terms[second] = terms.get(second, 0) - 1
            terms = {
                location: coefficient
                for location, coefficient in terms.items()
                if coefficient
            }
            rhs_x = rhs_y = Fraction(0)
        equations.append((terms, rhs_x, rhs_y))

    if "X" not in names:
        raise ValueError("No location instruction for X")

    variables = ["X", *sorted(names - {"X"})]
    indexes = {name: index for index, name in enumerate(variables)}
    rows = [
        [
            {indexes[name]: Fraction(coefficient) for name, coefficient in terms.items()},
            rhs_x,
            rhs_y,
        ]
        for terms, rhs_x, rhs_y in equations
    ]

    degree = Counter(index for row, _, _ in rows for index in row)
    column_order = [indexes["X"]]
    column_order.extend(
        sorted(
            (index for index in range(len(variables)) if index != indexes["X"]),
            key=lambda index: degree[index],
        )
    )

    pivots = []
    rank = 0
    for column in column_order:
        candidates = [
            index
            for index in range(rank, len(rows))
            if rows[index][0].get(column)
        ]
        if not candidates:
            continue

        pivot = min(candidates, key=lambda index: len(rows[index][0]))
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        pivot_terms, rhs_x, rhs_y = rows[rank]
        divisor = pivot_terms[column]
        pivot_terms = {
            index: coefficient / divisor
            for index, coefficient in pivot_terms.items()
        }
        rhs_x /= divisor
        rhs_y /= divisor
        rows[rank] = [pivot_terms, rhs_x, rhs_y]

        for index in range(rank + 1, len(rows)):
            terms, value_x, value_y = rows[index]
            factor = terms.pop(column, Fraction(0))
            if not factor:
                continue
            for other, coefficient in pivot_terms.items():
                if other == column:
                    continue
                updated = terms.get(other, Fraction(0)) - factor * coefficient
                if updated:
                    terms[other] = updated
                else:
                    terms.pop(other, None)
            rows[index] = [
                terms,
                value_x - factor * rhs_x,
                value_y - factor * rhs_y,
            ]

        pivots.append((column, rank))
        rank += 1
        if rank == len(rows):
            break

    if any(not terms and (rhs_x or rhs_y) for terms, rhs_x, rhs_y in rows):
        raise ValueError("Inconsistent location instructions")

    expressions = {}
    for column, row_index in reversed(pivots):
        terms, value_x, value_y = rows[row_index]
        coordinate_x, coordinate_y = value_x, value_y
        free_terms = {}
        for other, coefficient in terms.items():
            if other == column:
                continue
            if other in expressions:
                x, y, free = expressions[other]
                coordinate_x -= coefficient * x
                coordinate_y -= coefficient * y
                for free_index, free_coefficient in free.items():
                    updated = free_terms.get(free_index, Fraction(0))
                    updated -= coefficient * free_coefficient
                    if updated:
                        free_terms[free_index] = updated
                    else:
                        free_terms.pop(free_index, None)
            else:
                updated = free_terms.get(other, Fraction(0)) - coefficient
                if updated:
                    free_terms[other] = updated
                else:
                    free_terms.pop(other, None)
        expressions[column] = (coordinate_x, coordinate_y, free_terms)

    x, y, free_terms = expressions.get(indexes["X"], (None, None, {0: 1}))
    if free_terms:
        raise ValueError("The X location is underdetermined")
    if x.denominator != 1 or y.denominator != 1:
        raise ValueError("The X coordinates are not integers")
    return f"{x.numerator},{y.numerator}"


def main():
    text = Path(__file__).with_name("day7.txt").read_text().rstrip("\r\n")
    instructions = parse(text)

    t0 = time.perf_counter()
    answer = solve(instructions)
    print(f"{answer} ({(time.perf_counter() - t0) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
