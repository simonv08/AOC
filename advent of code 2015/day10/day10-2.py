import re
import time
from pathlib import Path


def look_and_say(sequence: str, repetitions: int) -> int:
    for _ in range(repetitions):
        sequence = "".join(
            f"{len(match.group())}{match.group()[0]}"
            for match in re.finditer(r"(\d)\1*", sequence)
        )
    return len(sequence)


def main() -> None:
    sequence = Path(__file__).with_name("day10.txt").read_text().rstrip("\r\n")
    if not sequence or not sequence.isdigit():
        raise ValueError("Input must be a non-empty sequence of digits")

    start = time.perf_counter()
    answer = look_and_say(sequence, 50)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
