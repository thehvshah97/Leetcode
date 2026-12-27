"""Longest Palindromic Substring.

Topic: Dynamic Programming / Strings
Approaches:
- ``longestPalindrome``: Expand around center (fixes broken String/LongestPalindromicSubstring.py).
  Time: O(n^2), Space: O(1).
- ``longestPalindromeLengthDP``: DP table checking all substrings. Time: O(n^2), Space: O(n^2).
"""


class LongestPalindromicSubstring:
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return ""
        start, end = 0, 0

        def expand(left: int, right: int) -> tuple[int, int]:
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return left + 1, right - 1

        for i in range(len(s)):
            l1, r1 = expand(i, i)
            if r1 - l1 > end - start:
                start, end = l1, r1
            l2, r2 = expand(i, i + 1)
            if r2 - l2 > end - start:
                start, end = l2, r2
        return s[start : end + 1]

    def longestPalindromeLengthDP(self, s: str) -> int:
        n = len(s)
        if n == 0:
            return 0
        dp = [[False] * n for _ in range(n)]
        max_len = 1
        for i in range(n):
            dp[i][i] = True
        for i in range(n - 1):
            if s[i] == s[i + 1]:
                dp[i][i + 1] = True
                max_len = 2
        for length in range(3, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                if s[i] == s[j] and dp[i + 1][j - 1]:
                    dp[i][j] = True
                    max_len = length
        return max_len
