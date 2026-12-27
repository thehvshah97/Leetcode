"""Add Binary.

Topic: Bit Manipulation
Entries: AddBinary: addBinary
"""

class AddBinary:
    @staticmethod
    def addBinary(a: str, b: str) -> str:
        return str(bin(int(a, 2) + int(b, 2)))[2:]
