import os
import sys
from pathlib import Path


def read_input() -> tuple[bytes, str | None]:
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        return Path("/input", name).read_bytes(), name[:-3]
    return sys.stdin.buffer.read(), None


def solve(rows: list[bytes]) -> int:
    width = len(rows[0]) + 2
    border = b"#" * width
    grid = bytearray(border)
    for row in rows:
        grid += b"#"
        grid += row
        grid += b"#"
    grid += border
    start = grid.index(83)  # S
    goal = grid.index(69)  # E
    seen = bytearray(len(grid))
    seen[start] = 1
    frontier = [start]
    steps = 0
    while frontier:
        steps += 1
        nxt = []
        append = nxt.append
        for pos in frontier:
            for nb in (pos - 1, pos + 1, pos - width, pos + width):
                if not seen[nb] and grid[nb] != 35:  # not a wall
                    if nb == goal:
                        return steps
                    seen[nb] = 1
                    append(nb)
        frontier = nxt
    return -1


def main() -> None:
    data, case_id = read_input()
    answers: list[str] = []
    rows: list[bytes] = []
    for line in data.splitlines():
        if line:
            rows.append(line)
        elif rows:
            answers.append(str(solve(rows)))
            rows = []
    if rows:
        answers.append(str(solve(rows)))
    result = "\n".join(answers)
    if result:
        result += "\n"
    if case_id is None:
        sys.stdout.write(result)
    else:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / f"{case_id}.out").write_text(result, encoding="utf-8")


if __name__ == "__main__":
    main()
