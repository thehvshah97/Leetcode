"""Next Permutation.

Topic: Arrays / Recursion
Approaches:
- ``nextPermutation``: Optimal in-place pivot-swap-reverse. Time: O(n), Space: O(1).
- ``findPermutations``: Generate all permutations recursively (merged from Recursion/NextPermutation.py).
  Time: O(n * n!), Space: O(n * n!).
"""

from typing import List


class NextPermutation:
    def nextPermutation(self, nums: List[int]) -> None:
        break_point = -1
        for i in range(len(nums) - 2, -1, -1):
            if nums[i] < nums[i + 1]:
                break_point = i
                break
        if break_point < 0:
            nums.reverse()
        else:
            for i in range(len(nums) - 1, break_point, -1):
                if nums[i] > nums[break_point]:
                    nums[i], nums[break_point] = nums[break_point], nums[i]
                    break
            nums[break_point + 1 :] = nums[break_point + 1 :][::-1]

    def findPermutations(self, index: int, inputArr: List[int], result: List[List[int]]) -> None:
        if index == len(inputArr):
            result.append(inputArr.copy())
            return

        for i in range(index, len(inputArr)):
            self.swap(i, index, inputArr)
            self.findPermutations(index + 1, inputArr, result)
            self.swap(i, index, inputArr)

    @staticmethod
    def swap(i: int, j: int, inputArr: List[int]) -> None:
        inputArr[i], inputArr[j] = inputArr[j], inputArr[i]
