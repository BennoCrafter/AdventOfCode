from typing import Any

from automation.get_input import get_input

input: str = get_input(2026, 4)


def main() -> Any:
    return sum(solve_code(line) for line in input.splitlines())


def solve_code(code: str) -> int:
    n = len(code)
    for p_len in range(1, n + 1):
        pattern = ["?"] * p_len
        ok = True

        for start in range(0, n, p_len):
            chunk = code[start : start + p_len]
            for char_idx in range(len(chunk)):
                ch = chunk[char_idx]
                if ch == "?":
                    continue
                if pattern[char_idx] == "?":
                    pattern[char_idx] = ch
                elif pattern[char_idx] != ch:
                    ok = False
                    break
            if not ok:
                break

        if ok:
            print("Found match", "".join(pattern))
            return p_len
    return -1
