"""Unique Paths Triangle.

Topic: Dynamic Programming
Entries: UniquePathsTriangle: uniquePathsRecursion, uniquePathsRecursionCalling, uniquePathsMemoization, uniquePathsMemoizationCalling, uniquePathsTabulation
"""

import math
from typing import List


class UniquePathsTriangle:
    def uniquePathsRecursion(self, grid: List[List[int]], level: int, position: int) -> int:
        if level == len(grid) - 1:
            return grid[level][position]

        down = grid[level][position] + self.uniquePathsRecursion(grid, level + 1, position)
        diagonal = grid[level][position] + self.uniquePathsRecursion(grid, level + 1, position + 1)
        return min(down, diagonal)

    def uniquePathsRecursionCalling(self, grid: List[List[int]]) -> int:
        return self.uniquePathsRecursion(grid, 0, 0)

    def uniquePathsMemoization(self, grid: List[List[int]], level: int, position: int,
                               memoization: List[List[int]]) -> int:
        if level == len(grid) - 1:
            return grid[level][position]
        elif memoization[level][position] != 0:
            return memoization[level][position]
        down = grid[level][position] + self.uniquePathsMemoization(grid, level + 1, position, memoization)
        diagonal = grid[level][position] + self.uniquePathsMemoization(grid, level + 1, position + 1, memoization)
        memoization[level][position] = min(down, diagonal)
        return memoization[level][position]

    def uniquePathsMemoizationCalling(self, grid: List[List[int]]) -> int:
        memoization = [[0] * (len(grid[-1]) + 1) for _ in range(len(grid) + 1)]
        return self.uniquePathsMemoization(grid, 0, 0, memoization)

    def uniquePathsTabulation(self, grid: List[List[int]]) -> int:
        tabulation = [[0] * len(grid[-1]) for _ in range(len(grid))]
        for i in range(len(grid[len(grid) - 1])):
            tabulation[len(grid) - 1][i] = grid[len(grid) - 1][i]
        for i in range(len(grid) - 2, -1, -1):
            for j in range(i, -1, -1):
                down = grid[i][j] + tabulation[i + 1][j]
                diagonal = grid[i][j] + tabulation[i + 1][j + 1]
                tabulation[i][j] = min(down, diagonal)
        return tabulation[0][0]
