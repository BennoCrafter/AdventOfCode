from typing import Any

from automation.get_input import get_input

input: str = get_input(2025, 3)


def main() -> Any:
    joltage_sum = 0
    for line_str in input.splitlines():
        digits = [int(x) for x in line_str]
        best = 0
        for i in range(len(digits)):
            for j in range(i + 1, len(digits)):
                num = digits[i] * 10 + digits[j]
                if num > best:
                    best = num
        joltage_sum += best
    return joltage_sum
