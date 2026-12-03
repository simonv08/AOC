import re
import time
from pathlib import Path


def count_combinations(containers: list[int], target: int = 150) -> int:
    ways = [0] * (target + 1)
    ways[0] = 1
    for capacity in containers:
        for volume in range(target, capacity - 1, -1):
            ways[volume] += ways[volume - capacity]
    return ways[target]


def main() -> None:
    text = Path(__file__).with_name("day17.txt").read_text().rstrip("\r\n")
    containers = list(map(int, re.findall(r"\d+", text)))
    if not containers:
        raise ValueError("Input must contain at least one container")

    start = time.perf_counter()
    answer = count_combinations(containers)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
