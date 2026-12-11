from collections import deque
from math import prod
from pathlib import Path
import time


def parse_regions(text):
    regions = []
    for block in text.split("\n\n"):
        grid = {
            (r, c): tile
            for r, row in enumerate(block.splitlines())
            for c, tile in enumerate(row)
        }
        robots = [position for position, tile in grid.items() if tile == "@"]
        shelters = [position for position, tile in grid.items() if tile == "S"]
        regions.append((grid, robots, shelters))
    return regions


def minimum_instructions(region):
    grid, robots, shelters = region
    if len(robots) != len(shelters):
        raise ValueError("Each region must have the same number of robots and shelters")

    distances = []
    for start in robots:
        distance = {start: 0}
        queue = deque([start])
        while queue:
            r, c = queue.popleft()
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                position = nr, nc
                if grid.get(position) in (".", "@", "S") and position not in distance:
                    distance[position] = distance[r, c] + 1
                    queue.append(position)
        distances.append([distance.get(shelter) for shelter in shelters])

    costs = {0: 0}
    for robot_costs in distances:
        next_costs = {}
        for mask, cost in costs.items():
            for shelter, distance in enumerate(robot_costs):
                if distance is not None and not mask & (1 << shelter):
                    next_mask = mask | (1 << shelter)
                    next_costs[next_mask] = min(
                        next_costs.get(next_mask, float("inf")), cost + distance
                    )
        costs = next_costs

    full_mask = (1 << len(shelters)) - 1
    if full_mask not in costs:
        raise ValueError("Not every robot can be assigned to a separate shelter")
    return costs[full_mask]


input_text = Path(__file__).with_name("day10.txt").read_text().rstrip("\r\n")
regions = parse_regions(input_text)
t0 = time.perf_counter()
answer = prod(minimum_instructions(region) for region in regions)
print(f"{answer} ({(time.perf_counter() - t0) * 1000:.2f} ms)")
