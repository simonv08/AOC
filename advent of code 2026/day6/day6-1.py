from collections import deque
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


def solve(graph):
    eccentricities = {}
    for start in graph:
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
        eccentricities[start] = max(distances.values())

    smallest = min(eccentricities.values())
    centers = [light for light, distance in eccentricities.items() if distance == smallest]
    if len(centers) != 1:
        raise ValueError(f"Expected one center light, found {len(centers)}")
    return centers[0]


if __name__ == "__main__":
    data = Path(__file__).with_name("day6.txt").read_text().rstrip("\r\n")
    graph = parse(data)
    t0 = perf_counter()
    ans = solve(graph)
    print(f"{ans} ({(perf_counter() - t0) * 1000:.2f} ms)")
