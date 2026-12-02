from pathlib import Path


WAYPOINTS = "roygbv"


def travel_distance(program: str) -> int:
    position = 0
    distance = 0

    for instruction in program:
        target = WAYPOINTS.find(instruction)
        if target == -1:
            raise ValueError(f"Invalid waypoint instruction: {instruction!r}")

        steps = (target - position) % len(WAYPOINTS) or len(WAYPOINTS)
        distance += steps
        position = target

    return distance


def main():
    program = Path(__file__).with_name("day2.txt").read_text().strip()
    print(travel_distance(program))


if __name__ == "__main__":
    main()