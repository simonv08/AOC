from collections import Counter
from pathlib import Path


WAYPOINTS = "roygbv"


def travel_distance(program: str) -> int:
    remaining = Counter(program)
    invalid = remaining.keys() - set(WAYPOINTS)
    if invalid:
        raise ValueError(f"Invalid waypoint instructions: {sorted(invalid)}")

    position = 0
    distance = 0

    for _ in range(len(program)):
        for steps in range(len(WAYPOINTS), 0, -1):
            target = (position + steps) % len(WAYPOINTS)
            instruction = WAYPOINTS[target]
            if remaining[instruction]:
                remaining[instruction] -= 1
                distance += steps
                position = target
                break

    return distance


def main():
    program = Path(__file__).with_name("day2.txt").read_text().strip()
    print(travel_distance(program))


if __name__ == "__main__":
    main()