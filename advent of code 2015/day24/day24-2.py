import math
import re
import time
from functools import cache
from itertools import combinations
from pathlib import Path


def best_quantum_entanglement(packages: list[int], group_count: int) -> int:
    total = sum(packages)
    if total % group_count:
        raise ValueError("Package weights cannot be divided evenly")
    target = total // group_count
    weights = tuple(sorted(packages, reverse=True))
    full_mask = (1 << len(weights)) - 1

    @cache
    def can_partition(mask: int, groups_left: int) -> bool:
        if groups_left == 1:
            return sum(weights[index] for index in range(len(weights)) if mask >> index & 1) == target
        first_bit = mask & -mask
        first = first_bit.bit_length() - 1
        remaining = target - weights[first]

        def find_group(start: int, amount: int, chosen: int) -> bool:
            if amount == 0:
                return can_partition(mask ^ chosen, groups_left - 1)
            for index in range(start, len(weights)):
                bit = 1 << index
                if mask & bit and not chosen & bit and weights[index] <= amount:
                    if find_group(index + 1, amount - weights[index], chosen | bit):
                        return True
            return False

        return find_group(first + 1, remaining, first_bit)

    for size in range(1, len(weights)):
        candidates = []
        for group in combinations(range(len(weights)), size):
            if sum(weights[index] for index in group) == target:
                mask = sum(1 << index for index in group)
                candidates.append((math.prod(weights[index] for index in group), mask))
        for quantum_entanglement, mask in sorted(candidates):
            if can_partition(full_mask ^ mask, group_count - 1):
                return quantum_entanglement
    raise ValueError("No valid package grouping exists")


def main() -> None:
    text = Path(__file__).with_name("day24.txt").read_text().rstrip("\r\n")
    packages = list(map(int, re.findall(r"\d+", text)))
    if not packages:
        raise ValueError("Input must contain package weights")

    start = time.perf_counter()
    answer = best_quantum_entanglement(packages, 4)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
