"""Merge K Sorted Arrays.

Topic: Heaps
Entries: MergeKSortedArray: mergeKSortedArrays
"""

from typing import List
import heapq

class MergeKSortedArray:
    def mergeKSortedArrays(self, nums: List[List[int]]) -> List[int]:
        heap = []
        heapq.heapify(heap)
        result = []
        for i in range(len(nums)):
            heapq.heappush(heap, (nums[i][0], i, 0))

        while heap:
            val, i, j = heapq.heappop(heap)
            result.append(val)
            if j < len(nums[i]) - 1:
                heapq.heappush(heap, (nums[i][j + 1], i, j + 1))
        return result
