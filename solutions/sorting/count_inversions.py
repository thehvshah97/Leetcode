"""Count Inversions.

Topic: Sorting / Divide & Conquer
Approaches:
- ``bruteForce``: Compare every pair. Time: O(n^2), Space: O(1).
- ``mergeSort``: In-place index-based merge sort. Time: O(n log n), Space: O(n).
- ``countInversion``: Recursive slice-based merge sort (merged from Recursion/CountInversions.py).
  Time: O(n log n), Space: O(n).
"""

import math
from typing import List


class CountInversions:
    def bruteForce(self, nums: List[int]) -> int:
        inversions = 0
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] > nums[j]:
                    inversions += 1
        return inversions

    def merge(self, nums: List[int], left: int, mid: int, right: int) -> int:
        low, high = left, mid + 1
        temp = []
        cnt = 0
        while low <= mid and high <= right:
            if nums[low] <= nums[high]:
                temp.append(nums[low])
                low += 1
            else:
                temp.append(nums[high])
                cnt += mid - low + 1
                high += 1
        while low <= mid:
            temp.append(nums[low])
            low += 1
        while high <= right:
            temp.append(nums[high])
            high += 1
        for i in range(left, right + 1):
            nums[i] = temp[i - left]
        return cnt

    def mergeSort(self, nums: List[int], left: int, right: int) -> int:
        cnt = 0
        if left >= right:
            return cnt
        mid = math.floor((left + right) / 2)
        cnt += self.mergeSort(nums, left, mid)
        cnt += self.mergeSort(nums, mid + 1, right)
        cnt += self.merge(nums, left, mid, right)
        return cnt

    def countInversion(self, nums: List[int]) -> int:
        inversions = 0
        if len(nums) > 1:
            mid = len(nums) // 2
            left = nums[:mid]
            right = nums[mid:]
            inversions += self.countInversion(left)
            inversions += self.countInversion(right)

            i = j = k = 0
            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    nums[k] = left[i]
                    i += 1
                else:
                    nums[k] = right[j]
                    j += 1
                    inversions += mid - i
                k += 1

            while i < len(left):
                nums[k] = left[i]
                i += 1
                k += 1

            while j < len(right):
                nums[k] = right[j]
                j += 1
                k += 1
        return inversions
