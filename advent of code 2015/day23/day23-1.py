import re
import time
from pathlib import Path


def parse_program(text: str) -> list[tuple[str, tuple[str, ...]]]:
    program = []
    for line in text.splitlines():
        match = re.fullmatch(r"(hlf|tpl|inc|jmp|jie|jio) ([a-z](?:, [+-]?\d+)?|[+-]?\d+)", line)
        if match is None:
            raise ValueError(f"Invalid instruction: {line!r}")
        operation, operands = match.groups()
        program.append((operation, tuple(part.strip() for part in operands.split(","))))
    return program


def run(program: list[tuple[str, tuple[str, ...]]], initial_a: int = 0) -> int:
    registers = {"a": initial_a, "b": 0}
    pointer = 0
    while 0 <= pointer < len(program):
        operation, operands = program[pointer]
        if operation == "hlf":
            registers[operands[0]] //= 2
        elif operation == "tpl":
            registers[operands[0]] *= 3
        elif operation == "inc":
            registers[operands[0]] += 1
        elif operation == "jmp":
            pointer += int(operands[0])
            continue
        elif operation == "jie" and registers[operands[0]] % 2 == 0:
            pointer += int(operands[1])
            continue
        elif operation == "jio" and registers[operands[0]] == 1:
            pointer += int(operands[1])
            continue
        pointer += 1
    return registers["b"]


def main() -> None:
    text = Path(__file__).with_name("day23.txt").read_text().rstrip("\r\n")
    program = parse_program(text)

    start = time.perf_counter()
    answer = run(program)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
