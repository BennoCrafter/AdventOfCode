from typing import Any

from automation.get_input import get_input

input: str = get_input(2026, 6)

# input = """7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3"""


def main() -> Any:
    grid_map: dict[int, set[int]] = {}
    adjacency_matrix = []

    for line in input.splitlines():
        base, neighbors = line.split("-")
        base = int(base)
        for neighbor in neighbors.split(","):
            neighbor = int(neighbor)
            grid_map.setdefault(base, set()).add(neighbor)
            grid_map.setdefault(neighbor, set()).add(base)

    max_node = max(
        max(grid_map.keys(), default=0), max((n for neighbors in grid_map.values() for n in neighbors), default=0)
    )

    size = max_node + 1
    adjacency_matrix = [[0] * size for _ in range(size)]

    for node, neighbors in grid_map.items():
        for neighbor in neighbors:
            adjacency_matrix[node][neighbor] = 1
            adjacency_matrix[neighbor][node] = 1

    for line in adjacency_matrix:
        print(line)

    one_left = False

    while not one_left:
        edge_lamps = [key for key, value in grid_map.items() if len(value) < 4]

        for edl in edge_lamps:
            for neighbor in grid_map.pop(edl):
                grid_map[neighbor].discard(edl)

        if len(grid_map.keys()) == 1:
            one_left = True

    return list(grid_map.keys())[0]
