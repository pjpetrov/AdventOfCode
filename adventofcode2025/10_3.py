import re
import sys
from functools import lru_cache

sys.setrecursionlimit(1_000_000)

LINE_RE = re.compile(r"""
    ^\[(?P<diag>[.#]+)\]\s+
    (?P<buttons>(\([0-9,]+\)\s+)*)   # one or more (...) blocks (with spaces)
    \{(?P<jolt>[0-9,]+)\}\s*$
""", re.VERBOSE)

BTN_RE = re.compile(r"\(([0-9,]+)\)")

def parse_machine_line(line: str):
    """
    Returns: (buttons, targets)
      buttons: list[tuple[int]]  wires each button affects
      targets: tuple[int]        joltage targets per wire
    """
    m = LINE_RE.match(line.strip())
    if not m:
        raise ValueError(f"Bad line format: {line!r}")

    buttons_part = m.group("buttons")
    jolt_part = m.group("jolt")

    buttons = []
    for b in BTN_RE.findall(buttons_part):
        if b.strip() == "":
            continue
        buttons.append(tuple(int(x) for x in b.split(",")))

    targets = tuple(int(x) for x in jolt_part.split(","))
    return buttons, targets


def min_presses_dfs(buttons, targets) -> int:
    """
    DFS over remaining joltage vector.
    State = remaining (tuple[int]).
    Transition = press one button once: remaining[w] -= 1 for w in button
    Valid only if remaining[w] >= 1 for all w in button (no negative).
    Goal = all zeros.
    """

    m = len(targets)
    buttons = [tuple(b) for b in buttons]

    # Precompute which buttons touch which wire (for fast branching)
    buttons_by_wire = [[] for _ in range(m)]
    for bi, b in enumerate(buttons):
        for w in b:
            buttons_by_wire[w].append(bi)

    goal = (0,) * m

    @lru_cache(maxsize=None)
    def dp(rem):
        if rem == goal:
            return 0

        # Choose a "pivot" wire that still needs work.
        # Good heuristic: pick the wire with the largest remaining requirement.
        pivot = max(range(m), key=lambda i: rem[i])

        if rem[pivot] == 0:
            # If the max is 0, we're at goal (but we already handled goal),
            # so this shouldn't happen.
            return 0

        best = 10**18

        # We must press buttons that include pivot at least rem[pivot] times in total,
        # so only try buttons that affect pivot.
        for bi in buttons_by_wire[pivot]:
            b = buttons[bi]

            # Check if pressing this button is valid (no wire goes negative)
            # i.e. all affected wires must have remaining >= 1
            ok = True
            for w in b:
                if rem[w] == 0:
                    ok = False
                    break
            if not ok:
                continue

            # Apply one press
            new_rem = list(rem)
            for w in b:
                new_rem[w] -= 1
            new_rem = tuple(new_rem)

            cand = 1 + dp(new_rem)
            if cand < best:
                best = cand

        return best

    ans = dp(targets)
    if ans >= 10**18:
        raise ValueError("No solution found (shouldn't happen for valid input).")
    return ans


def solve_all(input_text: str) -> int:
    total = 0
    for line in input_text.splitlines():
        line = line.strip()
        if not line:
            continue
        buttons, targets = parse_machine_line(line)
        total += min_presses_dfs(buttons, targets)
    return total


if __name__ == "__main__":
    # Read from stdin
    data = sys.stdin.read()
    print(solve_all(data))

