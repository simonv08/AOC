from collections import deque
from math import isqrt
from pathlib import Path
from time import perf_counter


def parse(s):
    graph = {}
    for line in s.splitlines():
        light, neighbors = line.split("-", 1)
        light = int(light)
        graph.setdefault(light, set())
        for neighbor in map(int, neighbors.split(",")):
            graph.setdefault(neighbor, set())
            graph[light].add(neighbor)
            graph[neighbor].add(light)
    return graph


def distances_from(graph, start):
    distances = {start: 0}
    queue = deque([start])
    while queue:
        light = queue.popleft()
        for neighbor in graph[light]:
            if neighbor not in distances:
                distances[neighbor] = distances[light] + 1
                queue.append(neighbor)
    if len(distances) != len(graph):
        raise ValueError("The light grid is disconnected")
    return distances


def solve(graph, anchors=None, target=2026):
    if anchors is None:
        anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    side = isqrt(len(graph))
    if side * side != len(graph):
        raise ValueError("The light grid does not have a square number of lights")

    corners = [light for light, neighbors in graph.items() if len(neighbors) == 2]
    if len(corners) != 4:
        raise ValueError("Expected four corner lights")

    from_first = distances_from(graph, corners[0])
    second_corner = next(
        (corner for corner in corners[1:] if from_first[corner] == side - 1),
        None,
    )
    if second_corner is None:
        raise ValueError("Could not find adjacent grid corners")
    from_second = distances_from(graph, second_corner)

    local = {}
    for light in graph:
        numerator = from_first[light] - from_second[light] + side - 1
        if numerator % 2:
            raise ValueError("The light graph is not a square grid")
        row = numerator // 2
        col = from_first[light] - row
        if not (0 <= row < side and 0 <= col < side):
            raise ValueError("The light graph is not a square grid")
        local[light] = row, col

    if len(set(local.values())) != len(graph):
        raise ValueError("The light graph does not map to a square grid")

    if any(anchor not in local for anchor in (*anchors, target)):
        raise ValueError("The grid is missing a required light ID")

    first_row, first_col = local[1]
    first_x, first_y = anchors[1]
    orientations = []
    for swap_axes in (False, True):
        for x_sign in (-1, 1):
            for y_sign in (-1, 1):
                def orient(light):
                    row, col = local[light]
                    dx, dy = (
                        (col - first_col, row - first_row)
                        if swap_axes
                        else (row - first_row, col - first_col)
                    )
                    return first_x + x_sign * dx, first_y + y_sign * dy

                if all(orient(light) == coord for light, coord in anchors.items()):
                    orientations.append(orient(target))

    if len(orientations) != 1:
        raise ValueError(f"Expected one grid orientation, found {len(orientations)}")
    return orientations[0]


if __name__ == "__main__":
    data = Path(__file__).with_name("day6.txt").read_text().rstrip("\r\n")
    graph = parse(data)
    t0 = perf_counter()
    x, y = solve(graph)
    print(f"{x},{y} ({(perf_counter() - t0) * 1000:.2f} ms)")
