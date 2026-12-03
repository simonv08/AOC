import re
import time
from pathlib import Path


def code_at(row: int, column: int) -> int:
    if row < 1 or column < 1:
        raise ValueError("Row and column must be positive")
    diagonal = row + column - 1
    index = diagonal * (diagonal - 1) // 2 + column
    return 20151125 * pow(252533, index - 1, 33554393) % 33554393


def main() -> None:
    text = Path(__file__).with_name("day25.txt").read_text().rstrip("\r\n")
    match = re.search(r"row (\d+), column (\d+)", text)
    if match is None:
        raise ValueError("Input must specify a row and column")
    row, column = map(int, match.groups())

    start = time.perf_counter()
    answer = code_at(row, column)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
