"""Remove Duplicates.

Topic: Arrays
Entries: RemoveDuplicatesFromList: removeduplicates
"""

from typing import List


class RemoveDuplicatesFromList:
    @staticmethod
    def removeduplicates(nums: List[int]) -> int:
        nums[:] = list(set(nums))
        return len(nums)
