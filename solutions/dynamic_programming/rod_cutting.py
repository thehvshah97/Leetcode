"""Rod Cutting.

Topic: Dynamic Programming
Entries: RodCutting: dynamicProgrammingTabulation, dynamicProgrammingTabulationSpace
"""

from typing import List

class RodCutting:
    def dynamicProgrammingTabulation(self, prices: List[int], length: int) -> int:
        dp = [[0] * (length + 1) for _ in range(len(prices))]
        for i in range(length + 1):
            dp[0][i] = i * prices[0]

        for i in range(1, len(prices)):
            for j in range(length + 1):
                not_take = dp[i - 1][j]
                take = 0
                if i + 1 <= j:
                    take = dp[i][j - i - 1] + prices[i]
                dp[i][j] = max(take, not_take)
        return dp[-1][-1]

    def dynamicProgrammingTabulationSpace(self, prices: List[int], length: int) -> int:
        dp = [0] * (length + 1)
        for i in range(length + 1):
            dp[i] = i * prices[0]

        for i in range(1, len(prices)):
            for j in range(length + 1):
                not_take = dp[j]
                take = 0
                if i + 1 <= j:
                    take = dp[j - i - 1] + prices[i]
                dp[j] = max(take, not_take)
        return dp[-1]
