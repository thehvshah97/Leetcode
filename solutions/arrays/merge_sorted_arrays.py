"""Merge Sorted Arrays.

Topic: Arrays
Entries: MergeSortedArrays: merge
"""

from typing import List


# Merge Sorted Arrays without extra space
class MergeSortedArrays:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        n -= 1
        for i in range(m, len(nums1)):
            nums1[i] = nums2[n]
            n -= 1
        nums1.sort()
