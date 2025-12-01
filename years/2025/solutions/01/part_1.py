from typing import Any

from automation.get_input import get_input

input: str = get_input(2025, 1)


def main() -> Any:
    pos = 50
    points_to_zero: int = 0

    for line in input.splitlines():
        if line[0] == "R":
            pos = (pos + int(line[1:])) % 100
        elif line[0] == "L":
            pos = (pos - int(line[1:])) % 100

        if pos == 0:
            points_to_zero += 1

    return points_to_zero
