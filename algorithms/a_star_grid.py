"""A* heuristic pathfinding on a 2D grid.

Uses Manhattan distance (admissible for 4-directional movement with unit or
higher positive step cost) to guide best-first search toward the goal.

Time complexity: O(E log V) worst case
Space complexity: O(V)
"""

from __future__ import annotations

import heapq
import math
from typing import Dict, List, Optional, Sequence, Tuple

Coord = Tuple[int, int]


def a_star_grid(
    grid: Sequence[Sequence[int]],
    start: Coord,
    goal: Coord,
) -> Optional[List[Coord]]:
    """Find a shortest 4-connected path on a 2D grid (0 = free, 1 = obstacle).

    Args:
        grid: Rectangular grid of integers where non-zero cells are blocked.
        start: Starting ``(row, col)`` coordinate.
        goal: Goal ``(row, col)`` coordinate.

    Returns:
        List of ``(row, col)`` coordinates from ``start`` to ``goal``, or ``None``.
    """
    rows = len(grid)
    cols = len(grid[0]) if rows else 0

    def heuristic(a: Coord, b: Coord) -> int:
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    if not (0 <= start[0] < rows and 0 <= start[1] < cols):
        return None
    if not (0 <= goal[0] < rows and 0 <= goal[1] < cols):
        return None
    if grid[start[0]][start[1]] != 0 or grid[goal[0]][goal[1]] != 0:
        return None

    open_heap: List[Tuple[int, int, Coord]] = [(heuristic(start, goal), 0, start)]
    g_score: Dict[Coord, float] = {start: 0.0}
    came_from: Dict[Coord, Coord] = {}

    directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
    while open_heap:
        _, g, current = heapq.heappop(open_heap)
        if current == goal:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            path.reverse()
            return path
        if g > g_score.get(current, math.inf):
            continue
        for dr, dc in directions:
            nr, nc = current[0] + dr, current[1] + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0:
                neighbor = (nr, nc)
                tentative_g = g + 1
                if tentative_g < g_score.get(neighbor, math.inf):
                    came_from[neighbor] = current
                    g_score[neighbor] = float(tentative_g)
                    f = tentative_g + heuristic(neighbor, goal)
                    heapq.heappush(open_heap, (f, tentative_g, neighbor))

    return None


if __name__ == "__main__":
    maze = [
        [0, 0, 0, 0, 0],
        [1, 1, 1, 1, 0],
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 1],
        [0, 0, 0, 0, 0],
    ]
    path = a_star_grid(maze, (0, 0), (4, 4))
    assert path is not None
    assert path[0] == (0, 0) and path[-1] == (4, 4)
    assert len(path) == 17
    for r, c in path:
        assert maze[r][c] == 0

    blocked = [[0, 1], [1, 0]]
    assert a_star_grid(blocked, (0, 0), (1, 1)) is None
