import re
import time
from pathlib import Path


def parse_reindeer(text: str) -> list[tuple[str, int, int, int]]:
    racers = []
    for line in text.splitlines():
        match = re.fullmatch(
            r"(\w+) can fly (\d+) km/s for (\d+) seconds, but then must rest for (\d+) seconds\.",
            line,
        )
        if match is None:
            raise ValueError(f"Invalid reindeer line: {line!r}")
        name, speed, fly_time, rest_time = match.groups()
        racers.append((name, int(speed), int(fly_time), int(rest_time)))
    if not racers:
        raise ValueError("Input must contain at least one reindeer")
    return racers


def distance(racer: tuple[str, int, int, int], seconds: int) -> int:
    _, speed, fly_time, rest_time = racer
    cycle = fly_time + rest_time
    full_cycles, remainder = divmod(seconds, cycle)
    return speed * (full_cycles * fly_time + min(remainder, fly_time))


def maximum_points(racers: list[tuple[str, int, int, int]], seconds: int) -> int:
    points = [0] * len(racers)
    for elapsed in range(1, seconds + 1):
        distances = [distance(racer, elapsed) for racer in racers]
        lead = max(distances)
        for index, traveled in enumerate(distances):
            if traveled == lead:
                points[index] += 1
    return max(points)


def main() -> None:
    text = Path(__file__).with_name("day14.txt").read_text().rstrip("\r\n")
    racers = parse_reindeer(text)

    start = time.perf_counter()
    answer = maximum_points(racers, 2503)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
