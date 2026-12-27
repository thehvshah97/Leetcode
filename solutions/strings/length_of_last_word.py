"""Length Of Last Word.

Topic: Strings
Entries: LengthOfLastWord: lengthOfLastWord
"""

from typing import List


class LengthOfLastWord:
    @staticmethod
    def lengthOfLastWord( s: str) -> int:
        return len(s.rstrip(" ").split(" ")[-1])
