import math
from typing import Any

from automation.get_input import get_input

input: str = get_input(2026, 8)
# input = """Seed: abcde
# Password start: 60
# Password length: 8"""


def main() -> Any:
    lines = input.splitlines()

    seed = lines[0].split("Seed: ")[1]
    password_start = int(lines[1].split("Password start: ")[1])
    password_length = int(lines[2].split("Password length: ")[1])

    big_const = 100000000000000
    start = big_const + password_start - 1
    return "".join(char_at(start + i, seed) for i in range(password_length))


def char_at(position: int, seed: str) -> str:
    while position >= len(seed):
        step = get_step(position, seed)
        offset = position - get_step_start(step, seed)

        position = (step - 1) + (step - 1 - offset)
    return seed[position]


def get_step(position: int, seed: str) -> int:
    return int((1 + math.sqrt(1 + 8 * (position - len(seed)))) // 2)


def get_step_start(step: int, seed: str) -> int:
    return len(seed) + step * (step - 1) // 2


if __name__ == "__main__":
    print(main())
