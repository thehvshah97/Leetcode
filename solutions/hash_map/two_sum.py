"""Two Sum.

Topic: Hash Map
Entries: TwoSum: twosum
"""

from typing import List


class TwoSum:
    @staticmethod
    def twosum(nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, value in enumerate(nums):
            remaining = target - nums[i]
            if remaining in seen:
                return [i, seen[remaining]]
            seen[value] = i
