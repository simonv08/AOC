import re
import time
from functools import cache
from pathlib import Path


def parse_distances(text: str) -> dict[tuple[str, str], int]:
    distances = {}
    for line in text.splitlines():
        if not line:
            continue

        match = re.fullmatch(r"(\w+) to (\w+) = (\d+)", line)
        if match is None:
            raise ValueError(f"Invalid distance line: {line!r}")

        start, end, distance = match.groups()
        distances[(start, end)] = int(distance)
        distances[(end, start)] = int(distance)

    return distances


def shortest_route(distances: dict[tuple[str, str], int]) -> int:
    cities = sorted({city for route in distances for city in route})
    if not cities:
        raise ValueError("Input must contain at least one route")

    full_route = (1 << len(cities)) - 1

    @cache
    def shortest_from(city_index: int, visited: int) -> int | None:
        if visited == full_route:
            return 0

        candidates = []
        city = cities[city_index]
        for next_index, next_city in enumerate(cities):
            bit = 1 << next_index
            if visited & bit:
                continue

            distance = distances.get((city, next_city))
            if distance is None:
                continue

            remaining_distance = shortest_from(next_index, visited | bit)
            if remaining_distance is not None:
                candidates.append(distance + remaining_distance)

        return min(candidates) if candidates else None

    routes = [
        route_distance
        for index in range(len(cities))
        if (route_distance := shortest_from(index, 1 << index)) is not None
    ]
    if not routes:
        raise ValueError("No route visits every city exactly once")

    return min(routes)


def main() -> None:
    input_path = Path(__file__).with_name("day9.txt")
    distances = parse_distances(input_path.read_text().rstrip("\r\n"))

    start = time.perf_counter()
    answer = shortest_route(distances)
    print(f"{answer} ({(time.perf_counter() - start) * 1000:.2f} ms)")


if __name__ == "__main__":
    main()
