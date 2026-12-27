"""Rotate Matrix.

Topic: Matrix
Entries: RotateMatrix: rotateMatrix
"""

from typing import List

class RotateMatrix:
    def rotateMatrix(self, matrix: List[List[int]]) -> None:
        matrix.reverse()
        for i in range(len(matrix)):
            for j in range(i+1):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
