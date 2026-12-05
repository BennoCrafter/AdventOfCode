from typing import Any

from automation.get_input import get_input

input: str = get_input(2026, 3)


grid = input.split("\n")


def check_square(x, y, length) -> bool:
    if grid[x][y] != "#":
        return False

    if x + length >= len(grid[0]) or y + length >= len(grid):
        return False
    return grid[x + length][y] == "#" and grid[x][y + length] == "#" and grid[x + length][y + length] == "#"


def main() -> Any:
    grid = input.split("\n")
    height, width = len(grid), len(grid[0])

    count = 0
    for row_idx in range(height):
        for col_idx in range(width):
            for length in range(1, width - col_idx):
                if check_square(row_idx, col_idx, length):
                    count += 1
    return count
