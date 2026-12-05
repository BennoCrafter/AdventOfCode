import math
from typing import Any

from automation.get_input import get_input

input: str = get_input(2026, 1)


def main() -> Any:
    ids = [int(line) for line in input.split("\n")]
    count_dict = {}

    for id in ids:
        if count_dict.get(id) == None:
            count_dict[id] = 1
        else:
            count_dict[id] += 1

    ids_sorted = sorted(count_dict.items(), key=lambda item: item[1], reverse=True)

    return math.prod(x[0] for x in ids_sorted[0:3])
