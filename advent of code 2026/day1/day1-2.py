from collections import Counter
from math import prod
from pathlib import Path


def main():
    input_path = Path(__file__).with_name("day1.txt")
    ids = [int(line) for line in input_path.read_text().splitlines() if line.strip()]
    least_common_ids = sorted(Counter(ids).items(), key=lambda item: item[1])[:3]

    if len(least_common_ids) < 3:
        raise ValueError("Input must contain at least three distinct IDs")

    print(prod(identifier for identifier, _ in least_common_ids))


if __name__ == "__main__":
    main()