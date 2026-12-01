from collections import Counter
from math import prod
from pathlib import Path


def main():
    input_path = Path(__file__).with_name("day1.txt")
    ids = [int(line) for line in input_path.read_text().splitlines() if line.strip()]
    most_common_ids = Counter(ids).most_common(3)

    if len(most_common_ids) < 3:
        raise ValueError("Input must contain at least three distinct IDs")

    print(prod(identifier for identifier, _ in most_common_ids))


if __name__ == "__main__":
    main()