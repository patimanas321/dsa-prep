# Problem: https://leetcode.com/problems/flood-fill/


class Solution:
    # Time: O(rows * cols); extra space: O(rows * cols).
    # Large regions can exceed Python's recursion limit.
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        visited = set()
        rowCount = len(image)
        colCount = len(image[0])

        def updateColor(i: int, j: int, originalColor: int) -> None:
            if (i, j) in visited:
                return

            if i < 0 or j < 0 or i >= rowCount or j >= colCount:
                return

            if image[i][j] != originalColor:
                return

            image[i][j] = color
            visited.add((i, j))

            adjecent = [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]
            for i, j in adjecent:
                updateColor(i, j, originalColor)

        updateColor(sr, sc, image[sr][sc])

        return image


if __name__ == "__main__":
    examples = (
        ([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2, [[2, 2, 2], [2, 2, 0], [2, 0, 1]]),
        ([[0, 0, 0], [0, 0, 0]], 0, 0, 0, [[0, 0, 0], [0, 0, 0]]),
    )
    for image, sr, sc, color, expected in examples:
        print(f"image={image}, start=({sr}, {sc}), color={color}: expected={expected}")
        print(f"actual={Solution().floodFill(image, sr, sc, color)}")
