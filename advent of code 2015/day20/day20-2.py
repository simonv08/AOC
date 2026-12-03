import re
import time
from array import array
from pathlib import Path


def lowest_house(target: int, multiplier: int = 11, visit_limit: int = 50) -> int:
    if target <= 0:
        return 1
    limit = (target + multiplier - 1) // multiplier + 1
    presents = array("Q", [0]) * limit
    for elf in range(1, limit):
        for house in range(elf, min(limit, (elf * visit_limit) + 1), elf):
            presents[house] += elf * multiplier
    return next(house for house, total in enumerate(presents) if total >= target)


def main() -> None:
    text = Path(__file__).with_name("day20.txt").read_text().rstrip("\r\n")
    match = re.search(r"\d+", text)
    if match is None:
        raise ValueError("Input must contain the target number of presents")
    target = int(match.group())

    start = time.perf_counter()
    answer = lowest_house(target)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
