"""Maximum Energy.

Topic: Arrays
Entries: MaximumEnergy: maximize
"""

from typing import List


class MaximumEnergy:
    def maximize(self, m: list, th: int) -> int:
        m.sort(reverse=True)
        for i in range(0, m[0]):
            sum = 0
            for j in range(len(m)):
                temp = m[j] - i
                if temp > 0:
                    sum += temp
                else:
                    break
            if sum < th:
                return i
