from typing import Any

from automation.get_input import get_input

input: str = get_input(2026, 3)


grid = input.split("\n")


def main() -> Any:
    points = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"}

    square_count = 0
    for r1, c1 in points:
        for r2, c2 in points:
            if (r1, c1) == (r2, c2):
                continue
            dr, dc = r2 - r1, c2 - c1

            if (r1 - dc, c1 + dr) in points and (r2 - dc, c2 + dr) in points:
                square_count += 1

    return square_count // 4
