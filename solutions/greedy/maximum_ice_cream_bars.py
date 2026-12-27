"""Maximum Ice Cream Bars.

Topic: Greedy
Entries: MaxIceCreamBars: maxIceCream
"""

from typing import List


class MaxIceCreamBars:
    def maxIceCream(self, costs: List[int], coins: int) -> int:
        costs.sort()
        number = 0
        for c in costs:
            if c <= coins:
                coins -= c
                number += 1
            else:
                break
        return number
