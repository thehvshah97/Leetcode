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


if __name__ == '__main__':
    nums = [[1, 2, 3], [3, 4], [5, 6], [7, 8]]
    print(MergeKSortedArray().mergeKSortedArrays(nums))