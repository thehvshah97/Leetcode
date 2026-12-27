"""Reverse Integer.

Topic: Math
Entries: ReverseInteger: reverse
"""

import sys


class ReverseInteger:
    @staticmethod
    def reverse(x: int) -> int:
        if x >= 0:
            return int(str(x)[::-1]) if int(str(x)[::-1]) >= -2**31 and int(str(x)[::-1]) <= 2**31 - 1 else 0
        else:
            return int(str(x)[1:][::-1]) * -1 if int(str(x)[1:][::-1]) * -1 >= -2**31 and int(str(x)[1:][::-1]) * -1 <= 2**31 - 1 else 0
