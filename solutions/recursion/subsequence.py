"""Subsequence.

Topic: Recursion
Entries: Subsequence: recursion
"""

class Subsequence:
    def recursion(self, index: int, inputArr: list, subSequence: list, result: list, n: int):
        if index >= n:
            res = subSequence.copy()
            result.append(res)
            return
        subSequence.append(inputArr[index])
        self.recursion(index + 1, inputArr, subSequence, result, n)
        subSequence.remove(inputArr[index])
        self.recursion(index + 1, inputArr, subSequence, result, n)
