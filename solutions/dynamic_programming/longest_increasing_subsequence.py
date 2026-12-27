"""Longest Increasing Subsequence.

Topic: Dynamic Programming
Approaches:
- ``recursion`` / ``recursionCalling``: Exponential take/not-take. Time: O(2^n), Space: O(n).
- ``memoizationCalling``: Top-down DP. Time: O(n^2), Space: O(n^2).
- ``tabulation``: Bottom-up DP. Time: O(n^2), Space: O(n).
- ``patienceSorting``: Binary search on tails. Time: O(n log n), Space: O(n).
"""

from bisect import bisect_left
from typing import List


class LongestIncreasingSubsequence:
    def recursion(self, nums: List[int], index: int, prev_index: int) -> int:
        if index == len(nums):
            return 0
        not_take = self.recursion(nums, index + 1, prev_index)
        take = 0
        if prev_index == -1 or nums[index] > nums[prev_index]:
            take = 1 + self.recursion(nums, index + 1, index)
        return max(take, not_take)

    def recursionCalling(self, nums: List[int]) -> int:
        return self.recursion(nums, 0, -1)

    def memoizationCalling(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[-1] * (n + 1) for _ in range(n)]

        def solve(index: int, prev_index: int) -> int:
            if index == n:
                return 0
            if dp[index][prev_index + 1] != -1:
                return dp[index][prev_index + 1]
            not_take = solve(index + 1, prev_index)
            take = 0
            if prev_index == -1 or nums[index] > nums[prev_index]:
                take = 1 + solve(index + 1, index)
            dp[index][prev_index + 1] = max(take, not_take)
            return dp[index][prev_index + 1]

        return solve(0, -1)

    def tabulation(self, nums: List[int]) -> int:
        if not nums:
            return 0
        dp = [1] * len(nums)
        for i in range(len(nums)):
            for j in range(i):
                if nums[i] > nums[j]:
                    dp[i] = max(dp[i], dp[j] + 1)
        return max(dp)

    def patienceSorting(self, nums: List[int]) -> int:
        tails: List[int] = []
        for num in nums:
            pos = bisect_left(tails, num)
            if pos == len(tails):
                tails.append(num)
            else:
                tails[pos] = num
        return len(tails)
