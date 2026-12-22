# Problem: https://leetcode.com/problems/search-a-2d-matrix/
from typing import List


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        length = rows * cols

        start = 0
        end = length - 1

        while start <= end:
            mid = (start + end) // 2
            i, j = self.getRowColFromIndex(mid, cols)

            num = matrix[i][j]
            if num > target:
                end = mid - 1
            elif num < target:
                start = mid + 1
            else:
                return True

        return False

    def getRowColFromIndex(self, index, cols):
        # Equivalent to divmod(index, cols).
        i = index // cols
        j = index % cols

        return i, j


if __name__ == "__main__":
    matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    for target, expected in ((3, True), (13, False)):
        print(f"matrix={matrix}, target={target}: expected={expected}")
        print(f"actual={Solution().searchMatrix(matrix, target)}")
