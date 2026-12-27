"""Search Insert Position.

Topic: Binary Search
Entries: SearchInsertPosition: searchinsert
"""

from typing import List


class SearchInsertPosition:
    @staticmethod
    def searchinsert(nums: List[int], target: int) -> int:
        if target in nums:
            return nums.index(target)
        else:
            for i in range(len(nums)):
                if target < nums[i]:
                    return i
        return len(nums)
