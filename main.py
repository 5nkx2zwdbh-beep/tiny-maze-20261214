#!/usr/bin/env python3
"""Tiny maze shortest path: BFS over ASCII grids.

Reads T mazes (stdin, or /input/<id>.in files) and writes
the shortest 4-direction step count from S to E, or -1.
Standard library only, deterministic, no network.
"""

import os
import sys
from collections import deque
from pathlib import Path


def solve_one(rows):
    """Breadth-first search; first time we pop E is shortest."""
    start = goal = None
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch == "S":
                start = (r, c)
            elif ch == "E":
                goal = (r, c)
    if start is None or goal is None:
        return -1
    seen = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        d = seen[(r, c)]
        if (r, c) == goal:
            return d
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(rows) and 0 <= nc < len(rows[nr]):
                if rows[nr][nc] != "#" and (nr, nc) not in seen:
                    seen[(nr, nc)] = d + 1
                    queue.append((nr, nc))
    return -1


def solve_text(text):
    """Parse T, then R C and R rows per maze; one answer each."""
    lines = text.splitlines()
    if not lines:
        return []
    pos = 0
    total = int(lines[pos].strip())
    pos += 1
    answers = []
    for _ in range(total):
        while pos < len(lines) and not lines[pos].strip():
            pos += 1
        r_count, _c = (int(x) for x in lines[pos].split())
        pos += 1
        rows = lines[pos:pos + r_count]
        pos += r_count
        answers.append(str(solve_one(rows)))
    return answers


def main():
    in_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    sources = sorted(in_dir.glob("*.in")) if in_dir.is_dir() else []
    if sources:
        out_dir.mkdir(parents=True, exist_ok=True)
        for src in sources:
            answers = solve_text(src.read_text(encoding="utf-8"))
            (out_dir / (src.stem + ".out")).write_text(
                "\n".join(answers) + "\n", encoding="utf-8")
        return
    # No input files: fall back to stdin, but never block on it.
    import select
    if select.select([sys.stdin], [], [], 0)[0]:
        data = sys.stdin.read()
        if data.strip():
            print("\n".join(solve_text(data)))


if __name__ == "__main__":
    main()
