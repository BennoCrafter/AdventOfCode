from collections import Counter
from typing import Any

from automation.get_input import get_input

program: str = get_input(2026, 2)

ORDER = "roygbv"


def distance(position: str, target: str) -> int:
    d = (ORDER.index(target) - ORDER.index(position)) % 6
    return d if d != 0 else 6


def main() -> Any:
    remaining = Counter(program)
    distance_traveled = 0
    position = "r"

    for _ in range(len(program)):
        best = max(
            (c for c in ORDER if remaining[c] > 0),
            key=lambda c: distance(position, c),
        )
        distance_traveled += distance(position, best)
        remaining[best] -= 1
        position = best

    return distance_traveled
