"""Cherry Pickup II.

Topic: Dynamic Programming
Entries: CherryPickup2: cherryPickupRecursion, cherryPickupMemoization, cherryPickupRecursionCalling, cherryPickupMemoizationCalling
"""

from typing import List


class CherryPickup2:
    dp = 0

    def cherryPickupRecursion(self, grid: List[List[int]], level: int, robot1: int, robot2: int) -> int:
        # Base Case - Last level
        if robot1 < 0 or robot1 >= len(grid[0]) or robot2 < 0 or robot2 >= len(grid[0]):
            return 0
        if level == len(grid) - 1:
            if robot1 == robot2:
                return grid[level][robot1]
            else:
                return grid[level][robot1] + grid[level][robot2]
        max_value = 0
        counter = 0
        for i in range(-1, 2):
            for j in range(-1, 2):
                if robot1 == robot2:
                    max_value = max(max_value,
                                    self.cherryPickupRecursion(grid, level + 1, robot1 + i, robot2 + j) + grid[level][
                                        robot1])
                else:
                    max_value = max(max_value,
                                    self.cherryPickupRecursion(grid, level + 1, robot1 + i, robot2 + j) + grid[level][
                                        robot1] + grid[level][robot2])
        return max_value

    def cherryPickupMemoization(self, grid: List[List[int]], level: int, robot1: int, robot2: int) -> int:
        if robot1 < 0 or robot1 >= len(grid[0]) or robot2 < 0 or robot2 >= len(grid[0]):
            return 0
        if level == len(grid) - 1:
            if robot1 == robot2:
                return grid[level][robot1]
            else:
                return grid[level][robot1] + grid[level][robot2]
        if self.dp[level][robot1][robot2] != 0:
            return self.dp[level][robot1][robot2]
        for i in range(-1, 2):
            for j in range(-1, 2):
                if robot1 == robot2:
                    self.dp[level][robot1][robot2] = max(self.dp[level][robot1][robot2],
                                                         self.cherryPickupMemoization(grid, level + 1, robot1 + i,
                                                                                      robot2 + j) + grid[level][robot1])
                else:
                    self.dp[level][robot1][robot2] = max(self.dp[level][robot1][robot2],
                                                         self.cherryPickupMemoization(grid, level + 1, robot1 + i,
                                                                                      robot2 + j) + grid[level][robot1] +
                                                         grid[level][robot2])
        return self.dp[level][robot1][robot2]

    def cherryPickupRecursionCalling(self, grid: List[List[int]]) -> int:
        return self.cherryPickupRecursion(grid, 0, 0, len(grid[0]) - 1)

    def cherryPickupMemoizationCalling(self, grid: List[List[int]]) -> int:
        self.dp = [[[0 for k in range(len(grid))] for j in range(len(grid[0]))] for i in range(len(grid[0]))]
        return self.cherryPickupMemoization(grid, 0, 0, len(grid[0]) - 1)
