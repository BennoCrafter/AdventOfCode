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

    iteration = 1
    while len(seed) < password_length + password_start:
        start = iteration - 1
        seed += seed[start : start + iteration][::-1]

        iteration += 1

    return seed[password_start - 1 : password_start + password_length - 1]
