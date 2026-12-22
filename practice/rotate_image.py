# Problem: https://leetcode.com/problems/rotate-image/


class Solution:
    # Time: O(n^2); extra space: O(1).
    def rotate(self, matrix: list[list[int]]) -> None:
        left, right = 0, len(matrix) - 1

        while left < right:
            for offset in range(right - left):
                top_value = matrix[left][left + offset]

                matrix[left][left + offset] = matrix[right - offset][left]
                matrix[right - offset][left] = matrix[right][right - offset]
                matrix[right][right - offset] = matrix[left + offset][right]
                matrix[left + offset][right] = top_value

            left += 1
            right -= 1


if __name__ == "__main__":
    examples = (
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[7, 4, 1], [8, 5, 2], [9, 6, 3]]),
        ([[1, 2], [3, 4]], [[3, 1], [4, 2]]),
    )
    for matrix, expected in examples:
        print(f"matrix={matrix}: expected={expected}")
        Solution().rotate(matrix)
        print(f"actual={matrix}")
