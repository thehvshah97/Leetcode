"""Max Subarray.

Topic: Arrays
Entries: MaxSubArray: maxSubArray
"""

class MaxSubArray:
    def maxSubArray(self, nums: list) -> int:
        maxSum = nums[0]
        localSum = 0
        for i in nums:
            localSum += i
            if maxSum < localSum:
                maxSum = localSum
            if localSum <= 0:
                localSum = 0
        return maxSum
