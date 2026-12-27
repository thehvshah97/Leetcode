"""Print Subsequence Sum K.

Topic: Recursion
Entries: SubSequenceSumK: recursion; OnlyOneSubsequence: recursion
"""

class SubSequenceSumK:
    def recursion(self, index: int, inputArr: list, subSequence: list,  s: int):
        if index == len(inputArr):
            if sum(subSequence) == s:
                print(subSequence)
            return
        subSequence.append(inputArr[index])
        self.recursion(index + 1, inputArr, subSequence, s)
        subSequence.remove(inputArr[index])
        self.recursion(index + 1, inputArr, subSequence, s)


class OnlyOneSubsequence:
    def recursion(self, index: int, inputArr: list, subSequence: list,  s: int) -> bool:
        if index == len(inputArr):
            if sum(subSequence) == s:
                print(subSequence)
                return True
            else:
                return False
        subSequence.append(inputArr[index])
        if self.recursion(index + 1, inputArr, subSequence, s):
            return True
        subSequence.remove(inputArr[index])
        self.recursion(index + 1, inputArr, subSequence, s)
        return False
