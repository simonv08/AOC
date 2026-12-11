from collections import deque
from heapq import heappop, heappush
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
        robots = tuple(sorted(position for position, tile in grid.items() if tile == "@"))
        regions.append((grid, robots))
    return regions


def minimum_broadcasts(region):
    grid, robots = region
    passable = [position for position, tile in grid.items() if tile in (".", "@", "S")]
    cell_id = {position: i for i, position in enumerate(passable)}
    shelters = [cell_id[position] for position, tile in grid.items() if tile == "S"]
    start = tuple(sorted(cell_id[position] for position in robots))
    if len(start) != len(shelters):
        raise ValueError("Each region must have the same number of robots and shelters")

    directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
    neighbors = []
    for r, c in passable:
        neighbors.append(
            tuple(cell_id.get((r + dr, c + dc), -1) for dr, dc in directions)
        )

    distances = []
    for shelter in shelters:
        distance = {shelter: 0}
        queue = deque([shelter])
        while queue:
            position = queue.popleft()
            for neighbor in neighbors[position]:
                if neighbor != -1 and neighbor not in distance:
                    distance[neighbor] = distance[position] + 1
                    queue.append(neighbor)
        distances.append(distance)

    impossible = 10**9

    def minimum_assignment_cost(costs):
        count = len(costs)
        row_potential = [0] * (count + 1)
        column_potential = [0] * (count + 1)
        matched_row = [0] * (count + 1)
        previous_column = [0] * (count + 1)
        for row in range(1, count + 1):
            matched_row[0] = row
            column = 0
            minimum = [impossible] * (count + 1)
            used = [False] * (count + 1)
            while True:
                used[column] = True
                current_row = matched_row[column]
                delta = impossible
                next_column = 0
                for candidate in range(1, count + 1):
                    if not used[candidate]:
                        reduced = (
                            costs[current_row - 1][candidate - 1]
                            - row_potential[current_row]
                            - column_potential[candidate]
                        )
                        if reduced < minimum[candidate]:
                            minimum[candidate] = reduced
                            previous_column[candidate] = column
                        if minimum[candidate] < delta:
                            delta = minimum[candidate]
                            next_column = candidate
                for candidate in range(count + 1):
                    if used[candidate]:
                        row_potential[matched_row[candidate]] += delta
                        column_potential[candidate] -= delta
                    else:
                        minimum[candidate] -= delta
                column = next_column
                if matched_row[column] == 0:
                    break
            while True:
                previous = previous_column[column]
                matched_row[column] = matched_row[previous]
                column = previous
                if column == 0:
                    break
        total = -column_potential[0]
        return None if total >= impossible else total

    heuristic_cache = {}

    def heuristic(state):
        if state in heuristic_cache:
            return heuristic_cache[state]
        costs = [
            [distance.get(position, impossible) for distance in distances]
            for position in state
        ]
        assignment_cost = minimum_assignment_cost(costs)
        if assignment_cost is None:
            heuristic_cache[state] = impossible
            return impossible

        thresholds = sorted({value for row in costs for value in row if value < impossible})

        def can_assign(threshold):
            assigned = [-1] * len(shelters)

            def place(robot, seen):
                for shelter, distance in enumerate(costs[robot]):
                    if distance <= threshold and not seen[shelter]:
                        seen[shelter] = True
                        if assigned[shelter] == -1 or place(assigned[shelter], seen):
                            assigned[shelter] = robot
                            return True
                return False

            return all(place(robot, [False] * len(shelters)) for robot in range(len(state)))

        low, high = 0, len(thresholds) - 1
        while low < high:
            middle = (low + high) // 2
            if can_assign(thresholds[middle]):
                high = middle
            else:
                low = middle + 1
        estimate = max(thresholds[low], (assignment_cost + len(state) - 1) // len(state))
        heuristic_cache[state] = estimate
        return estimate

    if heuristic(start) >= impossible:
        raise ValueError("The robots cannot all reach separate shelters")

    goal = set(shelters)
    queue = []
    heappush(queue, (heuristic(start), 0, start))
    best_steps = {start: 0}
    while queue:
        _, steps, state = heappop(queue)
        if steps != best_steps[state]:
            continue
        if all(position in goal for position in state):
            return steps

        for direction in range(4):
            targets = tuple(neighbors[position][direction] for position in state)
            can_move = [target != -1 for target in targets]
            while True:
                stationary = {
                    position for position, moving in zip(state, can_move) if not moving
                }
                blocked = [
                    i
                    for i, (target, moving) in enumerate(zip(targets, can_move))
                    if moving and target in stationary
                ]
                if not blocked:
                    break
                for i in blocked:
                    can_move[i] = False

            next_state = tuple(
                sorted(target if moving else position
                       for position, target, moving in zip(state, targets, can_move))
            )
            next_steps = steps + 1
            if next_steps < best_steps.get(next_state, impossible):
                estimate = heuristic(next_state)
                if estimate < impossible:
                    best_steps[next_state] = next_steps
                    heappush(queue, (next_steps + estimate, next_steps, next_state))

    raise ValueError("The robots cannot all reach separate shelters")


input_text = Path(__file__).with_name("day10.txt").read_text().rstrip("\r\n")
regions = parse_regions(input_text)
t0 = time.perf_counter()
answer = prod(minimum_broadcasts(region) for region in regions)
print(f"{answer} ({(time.perf_counter() - t0) * 1000:.2f} ms)")