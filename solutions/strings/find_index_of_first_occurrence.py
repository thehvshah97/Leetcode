"""Find Index Of First Occurrence.

Topic: Strings
Entries: StrStr: strStr
"""

class StrStr:
    @staticmethod
    def strStr(haystack: str, needle: str) -> int:
        if needle not in haystack:
            return -1
        else:
            return haystack.find(needle)
