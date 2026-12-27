"""Frog Jump.

Topic: Dynamic Programming
Entries: FrogJump: recursion, dynamicProgramming, dynamicProgrammingOptimized
"""

class FrogJump:
    def recursion(self, val: list, index: int) -> int:
        if index == 0:
            return 0
        left = self.recursion(val, index - 1) + abs(val[index]-val[index - 1])
        if index > 1:
            right = self.recursion(val, index - 2) + abs(val[index]-val[index - 2])
            return min(left, right)
        else:
            return left

    def dynamicProgramming(self, val: list, index: int) -> int:
        energy = [-1] * len(val)
        for i in range(0, len(val)):
            if i == 0:
                energy[i] = 0
            else:
                left = energy[i-1] + abs(val[i] - val[i-1])
                if i > 1:
                    right = energy[i-2] + abs(val[i] - val[i-2])
                    energy[i] = min(left, right)
                else:
                    energy[i] = left
        return energy[len(val) - 1]

    def dynamicProgrammingOptimized(self, val: list, index: int) -> int:
        prev = 0
        prev2 = 0
        for i in range(1, len(val)):
            left = prev + abs(val[i] - val[i-1])
            if i > 1:
                right = prev2 + abs(val[i] - val[i-2])
                prev2 = prev
                prev = min(left, right)
            else:
                prev2 = prev
                prev = left
        return prev
