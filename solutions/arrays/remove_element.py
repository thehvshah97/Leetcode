"""Remove Element.

Topic: Arrays
Entries: RemoveElement: removeelement
"""

from typing import List


class RemoveElement:
    @staticmethod
    def removeelement(nums: List[int], val: int) -> int:
        last = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[last] = nums[i]
                last += 1
        return last
