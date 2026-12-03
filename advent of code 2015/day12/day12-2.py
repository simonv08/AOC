import json
import time
from pathlib import Path


def sum_numbers(value: object) -> int:
    if isinstance(value, bool):
        return 0
    if isinstance(value, int):
        return value
    if isinstance(value, list):
        return sum(sum_numbers(item) for item in value)
    if isinstance(value, dict):
        if "red" in value.values():
            return 0
        return sum(sum_numbers(item) for item in value.values())
    return 0


def main() -> None:
    text = Path(__file__).with_name("day12.txt").read_text().rstrip("\r\n")
    data = json.loads(text)

    start = time.perf_counter()
    answer = sum_numbers(data)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
