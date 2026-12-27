"""Palindrome Number.

Topic: Math
Entries: IsPalindrome: ispalindrome
"""

class IsPalindrome:
    @staticmethod
    def ispalindrome(x: int) -> bool:
        if x < 0:
            return False
        else:
            return str(x) == str(x)[::-1]
