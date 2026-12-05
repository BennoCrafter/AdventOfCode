from typing import Any

from automation.get_input import get_input

input: str = get_input(2026, 2)


def distance(order: str, position: str, target: str) -> int:
    d = (order.index(target) - order.index(position)) % 6
    return d if d != 0 else 6


def main() -> Any:
    order = "roygbv"
    distance_traveled = 0

    position = "r"
    for marking in input[1:]:
        distance_traveled += distance(order, position, marking)

        position = marking

    return distance_traveled
