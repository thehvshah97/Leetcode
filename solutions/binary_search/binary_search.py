"""Binary Search.

Topic: Binary Search
Entries: BinarySearch: search
"""

from typing import List

class BinarySearch:
    @staticmethod
    def search(nums: List[int], target: int) -> int:
        high = len(nums) - 1
        low = 0
        while high >= low:
            mid = int((high+low)/2)
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                low = mid + 1
            elif nums[mid] > target:
                high = mid - 1
        return -1
