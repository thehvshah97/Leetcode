"""Toeplitz Matrix.

Topic: Matrix
Entries: ToePlitzMatrix: isToeplitzMatrix
"""

from typing import List


class ToePlitzMatrix:
    def isToeplitzMatrix(self, matrix: List[List[int]]) -> bool:
        for i in range(1, len(matrix)):
            for j in range(1, len(matrix[0])):
                if matrix[i][j] != matrix[i - 1][j - 1]:
                    return False
        return True
