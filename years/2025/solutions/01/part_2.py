from typing import Any

from automation.get_input import get_input

input: str = get_input(2025, 1)


def main() -> Any:
    pos = 50
    was_at_zero = 0
    for line in input.splitlines():
        for step in range(int(line[1:])):
            if line[0] == "R":
                pos = (pos + 1) % 100
            elif line[0] == "L":
                pos = (pos - 1) % 100

            if pos == 0:
                was_at_zero += 1

    return was_at_zero
