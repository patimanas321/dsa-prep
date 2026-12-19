# Problem: https://leetcode.com/problems/spiral-matrix/


from typing import List


class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        if not matrix or not matrix[0]:
            return []

        rows = len(matrix)
        cols = len(matrix[0])

        left = 0
        right = cols - 1
        top = 0
        bottom = rows - 1

        res = []

        def traverse(matrix, left, right, top, bottom):
            nonlocal res
            # left -> right
            for column in range(left, right + 1):
                res.append(matrix[top][column])

            # top -> bottom
            for row in range(top + 1, bottom + 1):
                res.append(matrix[row][right])

            # right -> left
            # Skip this pass if the top row was also the bottom row.
            if top < bottom:
                # The right pass already visited bottom-right; include bottom-left.
                for column in range(right - 1, left - 1, -1):
                    res.append(matrix[bottom][column])

            # bottom -> top
            # Skip this pass if the left column was also the right column.
            if left < right:
                # The top and bottom passes visited both corners of this edge.
                for row in range(bottom - 1, top, -1):
                    res.append(matrix[row][left])


        while left <= right and top <= bottom:
            traverse(matrix, left, right, top, bottom)
            left = left + 1
            right = right - 1
            top = top + 1
            bottom = bottom - 1

        return res


if __name__ == "__main__":
    print(f"{Solution().spiralOrder([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])} (expected {[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]})")
