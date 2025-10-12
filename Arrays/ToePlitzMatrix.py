from typing import List


class ToePlitzMatrix:
    def isToeplitzMatrix(self, matrix: List[List[int]]) -> bool:
        for i in range(1, len(matrix)):
            for j in range(1, len(matrix[0])):
                if matrix[i][j] != matrix[i - 1][j - 1]:
                    return False
        return True

if __name__ == "__main__":
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
    ]
    print(ToePlitzMatrix().isToeplitzMatrix(matrix))