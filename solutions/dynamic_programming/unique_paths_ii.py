"""Unique Paths II.

Topic: Dynamic Programming
Entries: UniquePaths2: uniquePathsRecursion, uniquePathsMemoization, uniquePathsTabulation
"""

from typing import List


class UniquePaths2:
    def uniquePathsRecursion(self, m: int, n: int, obstacleGrid: List[List[int]]) -> int:
        if m == 0 or n == 0:
            return 1

        if obstacleGrid[m][n] == 1:
            return 0

        paths = 0
        for i in range(1, m):
            for j in range(1, n):
                paths += self.uniquePathsRecursion(i - 1, j, obstacleGrid) + self.uniquePathsRecursion(i, j - 1,
                                                                                                       obstacleGrid)
        return paths

    def uniquePathsMemoization(self, m: int, n: int, memoization: List[List[int]],
                               obstacleGrid: List[List[int]]) -> int:
        if m == 0 or n == 0:
            memoization[m][n] = 1
            return 1

        if obstacleGrid[m][n] == 1:
            memoization[m][n] = 0
            return 0

        if memoization[m][n] != -1:
            return memoization[m][n]

        paths = 0
        for i in range(1, m):
            for j in range(1, n):
                paths += self.uniquePathsRecursion(i - 1, j, obstacleGrid) + self.uniquePathsRecursion(i, j - 1,
                                                                                                       obstacleGrid)
        memoization[m][n] = paths
        return memoization[m][n]

    def uniquePathsTabulation(self, m: int, n: int, obstacleGrid: List[List[int]]) -> int:
        tabulation = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if obstacleGrid[i][j] == 1:
                    tabulation[i][j] = 0
                elif i == 0 and j == 0:
                    tabulation[i][j] = 1
                elif i == 0:
                    tabulation[i][j] = tabulation[i][j - 1]
                elif j == 0:
                    tabulation[i][j] = tabulation[i - 1][j]
                else:
                    tabulation[i][j] = tabulation[i - 1][j] + tabulation[i][j - 1]
        return tabulation[-1][-1]
