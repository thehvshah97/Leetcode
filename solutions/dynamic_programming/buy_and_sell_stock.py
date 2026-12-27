"""Buy And Sell Stock.

Topic: Dynamic Programming
Entries: BuyAndSellStocks: buyAndSellStocks
"""

from typing import List


class BuyAndSellStocks:
    def buyAndSellStocks(self, prices: List[int]) -> int:
        maxProfit = 0
        minVal = prices[0]
        for i in range(1, len(prices)):
            minVal = min(minVal, prices[i])
            maxProfit = max(maxProfit, prices[i] - minVal)
        return maxProfit
