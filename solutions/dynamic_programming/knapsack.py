"""Knapsack.

Topic: Dynamic Programming
Entries: Knapsack: recursion, recursionCalling, dynamicProgramming, dynamicProgrammingCalling, dynamicProgrammingTabulation
"""

class Knapsack:
    def recursion(self, items: list, values: list, weight: int, index: int, value: int) -> int:
        if index == 0:
            if items[0] <= weight:
                value += values[0]
            return value

        not_take = self.recursion(items, values, weight, index - 1, value)
        take = 0
        if items[index] <= weight:
            take = self.recursion(items, values, weight - items[index], index - 1, value + values[index])
        return max(take, not_take)

    def recursionCalling(self, items: list, values: list, weight: int) -> int:
        return self.recursion(items, values, weight, len(items) - 1, 0)

    def dynamicProgramming(self, items: list, values: list, weight: int, index: int, value: int,
                           dp: list) -> int:
        if index == 0:
            if items[0] <= weight:
                value += values[0]
            return value
        if dp[index][weight] != 0:
            return dp[index][weight]
        not_take = self.dynamicProgramming(items, values, weight, index - 1, value, dp)
        take = 0
        if items[index] <= weight:
            take = self.dynamicProgramming(items, values, weight - items[index], index - 1, value + values[index], dp)
        dp[index][weight] = max(take, not_take)
        return dp[index][weight]

    def dynamicProgrammingCalling(self, items: list, values: list, weight: int) -> int:
        dp = [[0] * (weight + 1) for _ in range(len(items))]
        return self.dynamicProgramming(items, values, weight, len(items) - 1, 0, dp)

    def dynamicProgrammingTabulation(self, items: list, values: list, weight: int):
        dp = [[0] * (weight + 1) for _ in range(len(items))]
        for i in range(items[0], weight + 1):
            dp[0][i] = values[0]
        for i in range(1, len(items)):
            for j in range(weight + 1):
                not_take = dp[i - 1][j]
                take = 0
                if items[i] <= j:
                    take = dp[i - 1][j - items[i]] + values[i]
                dp[i][j] = max(take, not_take)
        return dp[-1][-1]
