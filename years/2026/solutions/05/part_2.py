import re
from typing import Any

from automation.get_input import get_input

input: str = get_input(2026, 5)


def press(v: int, b: str) -> int:
    s = str(v)
    if b == "bksp":
        return int(s[:-1]) if len(s) > 1 else 0
    if b == "oct":
        return int(oct(v)[2:])
    if "->" in b:
        a, c = b.split("->")
        return int(s.replace(a, c))
    if b[0] == "/":
        return v // int(b[1:])
    if b[0] == "*":
        return v * int(b[1:])
    return int(b) if v == 0 else int(s + b)  # [A]: append digits


def main() -> Any:
    buttons = re.findall(r"\[([^\]]*)\]", input)
    seen = {0}
    frontier = [0]
    while frontier:
        nxt = []
        for v in frontier:
            for b in buttons:
                n = press(v, b)
                if n > 9999:
                    continue
                if n not in seen:
                    seen.add(n)
                    nxt.append(n)
        frontier = nxt
    return sum(seen)
